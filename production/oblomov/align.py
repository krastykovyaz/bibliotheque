#!/usr/bin/env python3
"""Sentence-level alignment of Hogarth's English (raw/en_paras.json, one stream per Part: his chapters do not match Goncharov's, and he cuts heavily) to the Russian paragraphs (source_clean.json).
For every Part: the English is cut into sentences; a dynamic program gives every Russian paragraph (in order) a run of consecutive English sentences (possibly none). Cost = length (log-ratio around the local
expected ratio, very tolerant), paragraph-boundary agreement, dialogue cue, and a bonus for proper names / numbers found on both sides (Russian names are matched to English by a vowel-less transliteration key).
Writes alignment_machine.json {chapter: {"en_units": [...], "spans": [...]}} where for the chapters of a Part the sentence ids run through the whole Part ('base' = first id of the Part is 0)."""
import json, math, re, sys
import numpy as np
ru = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
en = json.load(open("raw/en_paras.json", encoding="utf-8"))
from oblib import ABBR, sentences
TR = {"щ": "sh", "ш": "sh", "ч": "c", "ц": "c", "х": "h", "ж": "z", "й": "", "ю": "u", "я": "a", "ё": "e", "э": "e", "ы": "i", "ь": "", "ъ": "", "в": "v", "ф": "f"}
def key_ru(w):
    w = w.lower(); s = "".join(TR.get(c, c) for c in w)
    s = "".join({"а": "a", "б": "b", "г": "g", "д": "d", "е": "e", "з": "z", "и": "i", "к": "k", "л": "l", "м": "m", "н": "n", "о": "o", "п": "p", "р": "r", "с": "s", "т": "t", "у": "u"}.get(c, c) for c in s)
    return skel(s)
def skel(s):
    s = s.lower().replace("sch", "sh").replace("tz", "c").replace("ts", "c").replace("kh", "h").replace("ch", "c").replace("zh", "z").replace("ph", "f").replace("w", "v").replace("k", "k")
    s = re.sub(r"[aeiouyj]", "", s); s = re.sub(r"(.)\1+", r"\1", s)
    return s
def names_ru(text):
    out = set()
    for m in re.finditer(r"(?<![.!?…—«\"“]\s)(?<!^)(?<=[\w,;:»)] )([А-ЯЁ][а-яё]{2,})", text):
        k = key_ru(m.group(1))
        if len(k) >= 2: out.add(k)
    out |= set(re.findall(r"\d{2,}", text))
    return out
def names_en(text):
    out = set()
    for m in re.finditer(r"(?<=[\w,;:”’)] )([A-Z][a-z]{2,})", text):
        k = skel(m.group(1))
        if len(k) >= 2: out.add(k)
    out |= set(re.findall(r"\d{2,}", text))
    return out
STOPEN = {skel(w) for w in "The And But When What Then There This That They She His Her Its Our Your You Well Yes Now And Where How Why Who Which With From Have Has Not For Are Was Were Will Would Could Should Let Come Here Just After Before Even Only Some Such Than Though While Since Still Once Also Perhaps Indeed Master Sir God Lord".split()}
C0 = 2.6
ANCH = {}
for p in "1234":
    ANCH.update(json.load(open(f"review/anchor/anchors_{p}.json", encoding="utf-8"))["chapters"])
def windows(part, keys, m):
    """English window [lo, hi) of every chapter of the Part from the anchor readers' starts: up to the next non-empty start."""
    st = [(k, ANCH[k]["start"]) for k in keys]
    out = {}
    for n, (k, s0) in enumerate(st):
        if s0 is None: out[k] = (0, 0); continue
        nxt = next((s for _, s in st[n + 1:] if s is not None), m)
        out[k] = (s0, nxt)
    return out
def dp(R, NR, units, NE, w, pref, lo, hi):
    n, m = len(R), hi - lo
    if m <= 0: return [[] for _ in R], 0.0
    U = units[lo:hi]
    cum = np.zeros(m + 1)
    for j, u in enumerate(U): cum[j + 1] = cum[j] + len(u[0]) + 1
    ratio = cum[-1] / (sum(len(r) + 1 for r in R))
    KMAX = min(70, m)
    ks = np.arange(0, KMAX + 1)
    INF = 1e12
    D = np.full(m + 1, INF); D[0] = 0
    BP = np.zeros((n + 1, m + 1), dtype=np.int16)
    isstart = np.array([u[3] for u in U] + [True]); isq = np.array([u[0][:1] in "“‘\"'" for u in U] + [False])
    J = np.arange(m + 1)[:, None]; A = J - ks[None, :]; valid = A >= 0; Ac = np.where(valid, A, 0)
    Elen = cum[J] - cum[Ac]; startp = isstart[Ac]; endp = isstart[np.minimum(J, m)]; qs = isq[Ac]
    has = ks[None, :] > 0
    for i in range(1, n + 1):
        L = len(R[i - 1]); isdia = R[i - 1].startswith("—")
        exp = max(L * ratio, 12.0)
        lr = np.log((Elen + 25.0) / (exp + 25.0)); c = (lr ** 2) / (2 * 0.8 ** 2)
        c = np.where(ks[None, :] == 0, C0 + (0.0 if L < 60 else 0.9 if L < 400 else 1.6), c)
        c = c + has * (np.where(startp, 0, 0.9) + np.where(endp, 0, 0.9))
        c = c + has * (np.where(isdia & np.logical_not(qs), 0.8, 0) + np.where(np.logical_not(isdia) & qs, 0.3, 0))
        bonus = np.zeros((m + 1, KMAX + 1))
        for key in NR[i - 1]:
            if key in pref:
                pa = pref[key][lo:hi + 1] - pref[key][lo]
                bonus += w[key] * ((pa[J] - pa[Ac]) > 0)
        c = c - 2.0 * np.minimum(bonus, 2.5) * has
        tot = np.where(valid, D[Ac] + c, INF)
        BP[i] = np.argmin(tot, axis=1); D = tot[np.arange(m + 1), BP[i]]
    out, j = [], m
    for i in range(n, 0, -1):
        k = int(BP[i][j]); out.append([lo + x for x in range(j - k, j)]); j -= k
    return out[::-1], D[m]
res = {}
for part in sys.argv[1:] or ["1", "2", "3", "4"]:
    keys = [k for k in ru if k.startswith(part + ".")]
    units = []
    for pi, p in enumerate(en[part]):
        for si, s in enumerate(sentences(p)): units.append((s, pi, si, si == 0))
    NE = [names_en(u[0]) - STOPEN for u in units]
    df = {}
    for s in NE:
        for k in s: df[k] = df.get(k, 0) + 1
    w = {k: min(1.0, max(0.12, 1.4 / math.sqrt(df[k]))) for k in df}
    pref = {}
    for k in df:
        a_ = np.zeros(len(units) + 1)
        for j in range(len(units)): a_[j + 1] = a_[j] + (1 if k in NE[j] else 0)
        pref[k] = a_
    win = windows(part, keys, len(units))
    sp = {}
    for k in keys:
        R = [r[2:] if r.startswith("§ ") else r for r in ru[k]]
        NR = [names_ru(r) for r in R]
        sp[k], cst = dp(R, NR, units, NE, w, pref, *win[k])
    res[part] = {"en_units": [[u[0], u[1], u[2]] for u in units], "spans": sp, "windows": win}
    print("Part", part, len(units), "sentences", flush=True)
json.dump(res, open("alignment_machine.json", "w", encoding="utf-8"), ensure_ascii=False)
for part in res:
    for k, sp in res[part]["spans"].items():
        n0 = sum(1 for s in sp if not s)
        print(k, len(sp), "paras; window", res[part]["windows"][k], "empty", n0)
