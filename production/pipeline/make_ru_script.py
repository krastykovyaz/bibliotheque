#!/usr/bin/env python3
"""Russian voice script for a book that has an English one: cuts the Russian source (source_clean.json) between the narrator and the characters.
    make_ru_script.py <slug>        (run from production/; writes <slug>/<Prefix>_voice_script_ru.json and, when missing, voices_gemini.json)
Who speaks comes from the English voice script (same parts and paragraphs; the pipeline maps scenes by part + paragraph). The Russian text is never changed:
the pieces put back together equal each source paragraph (asserted). Paragraphs the automatic cut cannot place are listed; put the words at which each new
piece starts into <slug>/ru_cuts.json as {"PART|n": ["words", ...]} and run again."""
import json, math, os, re, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ru_split
ru_split.ATTR = re.compile(ru_split.ATTR.pattern[:-1] + r"|произнес|кричал|вскричал|прошептал|пропищал|настаивал|толкал|прозвучал|лепетал|пропел|простонал|шептал|пискнул|пробормотал|вопил|ворчал|твердил|прервал|продолжала|отвечала|спросила|сказала|заметила|вскрикнула|воскликнула|крикнула|прибавила|шепнула|ответила|вздохнула|промолвила|подумала|помолчав|усмехнувшись)", re.I)
slug = sys.argv[1]
D = os.path.join(HERE, "..", slug)
book = json.load(open(os.path.join(D, "book.json"), encoding="utf-8")); P = book["prefix"]
source = json.load(open(os.path.join(D, "source_clean.json"), encoding="utf-8"))
en = json.load(open(os.path.join(D, f"{P}_voice_script.json"), encoding="utf-8"))
cf = os.path.join(D, "ru_cuts.json")
_cf = json.load(open(cf, encoding="utf-8")) if os.path.exists(cf) else {}
# a value is a list of words (the pieces start there) or {"cuts": [...], "speakers": [...]} when the English paragraphs do not line up with the Russian ones
CUTS = {tuple([k.split("|")[0], int(k.split("|")[1])]): (v["cuts"] if isinstance(v, dict) else v) for k, v in _cf.items()}
by, enw = {}, {}
for r in en:
    by.setdefault((r["part"], r["paragraph"]), []).append(r["speaker"])
    enw.setdefault((r["part"], r["paragraph"]), []).append(len(r["text"]))
for k, v in _cf.items():
    if isinstance(v, dict):
        by[(k.split("|")[0], int(k.split("|")[1]))] = v["speakers"]
norm = ru_split.norm


def long_cut(t, lim=1500):
    if len(t) <= lim:
        return [t]
    sents = re.split(r"(?<=[.!?…»])\s+(?=[А-ЯЁ«—])", t)
    out, cur = [], ""
    for x in sents:
        if cur and len(cur) + 1 + len(x) > lim:
            out.append(cur); cur = x
        else:
            cur = (cur + " " + x) if cur else x
    if cur:
        out.append(cur)
    return out



SAY = re.compile(ru_split.ATTR.pattern.replace("(говор", "(говор"), re.I)


def _cands(text, wide=False):
    """Places where a new piece may start: dashes, guillemets, the line after a closing guillemet, a comma + speaking verb ('— Да, сказал он'), line starts."""
    c = set()
    for m in re.finditer(r"—|«", text):
        if m.start() > 0:
            c.add(m.start())
    for m in re.finditer(r"»[.,!?…;:]*\s*", text):
        if m.end() < len(text):
            c.add(m.end())
    for m in re.finditer(r"[.,!?…:]\s+(?=(?:[а-яё]+\s+){0,2}[а-яё]*(?:%s))" % SAY.pattern[1:-1], text, re.I):
        c.add(m.end())
    for m in re.finditer(r"\n", text):
        if m.end() < len(text):
            c.add(m.end())
    if wide:     # also every ': ' and every sentence start (speech and the author's words run into each other without a dash)
        for m in re.finditer(r"[:.!?…]+\s+(?=[А-ЯЁA-Z«\"])", text):
            c.add(m.end())
        for m in re.finditer(r",\s+(?=[а-яё])", text):          # a comma before a lowercase word: 'Да, сказал он'
            c.add(m.end())
        for m in re.finditer(r"\s-(?=[а-яё])", text):             # a hyphen used as a dash
            c.add(m.start() + 1)
    return sorted(c)


def _score(piece, kind):
    b = piece.strip()
    body = b.lstrip("—«» ")
    words = " ".join(body.split()[:7])
    attr = bool(SAY.search(words)) and body[:1].islower()
    if kind == "N":
        return (3.0 if attr else 0.0) + (0.5 if b.startswith("—") and body[:1].islower() else 0.0) - (2.0 if b.startswith("«") else 0.0) - (1.5 if not attr and b.startswith("—") and body[:1].isupper() else 0.0)
    return (-3.0 if attr else 0.0) + (1.0 if b.startswith(("«", "—")) and not attr else 0.0)


def dp_cut(text, kinds, weights=None, wide=False):
    """Best way to cut text into len(kinds) pieces of the given kinds (N author's words, Q speech) at the candidate places; None when impossible."""
    n = len(kinds)
    C = [0] + _cands(text, wide) + [len(text)]
    C = sorted(set(C))
    m = len(C)
    if n > m - 1:
        return None
    NEG = -1e9
    best = [[NEG] * m for _ in range(n + 1)]
    back = [[-1] * m for _ in range(n + 1)]
    best[0][0] = 0.0
    for i in range(n):
        for a in range(m):
            if best[i][a] <= NEG / 2:
                continue
            for b in range(a + 1, m):
                if i == n - 1 and b != m - 1:
                    continue
                if i < n - 1 and b == m - 1:
                    continue
                piece = text[C[a]:C[b]]
                if not any(ch.isalnum() for ch in piece):
                    continue
                sc = best[i][a] + _score(piece, kinds[i]) - 0.01 * (len(piece) < 4)
                if weights:      # the pieces should be about as long (in proportion) as the English rows
                    sc -= 6.0 * abs(math.log(max(len(piece), 1) / len(text) / max(weights[i] / sum(weights), 1e-3)))
                if sc > best[i + 1][b]:
                    best[i + 1][b] = sc
                    back[i + 1][b] = a
    if best[n][m - 1] <= NEG / 2:
        return None
    cuts, b = [], m - 1
    for i in range(n, 0, -1):
        cuts.append(b); b = back[i][b]
    cuts = [0] + [C[x] for x in reversed(cuts)]
    return [text[a:b2] for a, b2 in zip(cuts, cuts[1:])]


rows, bad, guessed, unmatched = [], [], [], []
for p in source:
    for n, text in enumerate(p["paragraphs"], 1):
        key = (p["part"], n)
        if key not in by:       # the English has fewer paragraphs here: the whole paragraph is read by the last speaker of the paragraph before it
            prev = [by[k] for k in by if k[0] == p["part"] and k[1] < n]
            by[key] = [prev[-1][-1]] if prev else ["NARRATOR"]
            unmatched.append((key, by[key][0]))
        spk, wts = [], []
        for s_, w_ in zip(by[key], enw.get(key, [])):
            if spk and spk[-1] == s_ == "NARRATOR":
                wts[-1] += w_
            else:
                spk.append(s_); wts.append(w_)
        if len(wts) != len(spk):
            wts = None
        if len(spk) == 1:
            pieces = [text]
        elif key in CUTS:
            assert all(text.count(w) == 1 for w in CUTS[key]), (key, "a cut word is not unique")
            at = [0] + [text.index(w) for w in CUTS[key]]
            assert at == sorted(at), key
            pieces = [text[a:b] for a, b in zip(at, at[1:] + [len(text)])]
        else:
            m = []
            for k, t in ru_split.cut(text):
                if m and not any(c.isalnum() for c in t):
                    m[-1] = (m[-1][0], m[-1][1] + t)
                else:
                    m.append((k, t))
            want = ["N" if s == "NARRATOR" else "Q" for s in spk]
            if len(m) == len(spk):
                pieces = [t for _, t in m]
            else:
                mm = []
                for k, t in m:
                    if mm and mm[-1][0] == k and k == "N":
                        mm[-1] = (k, mm[-1][1] + t)
                    else:
                        mm.append((k, t))
                if [k for k, _ in mm] != want:
                    g = dp_cut(text, want, wts) or dp_cut(text, want, wts, True)
                    if g is not None:
                        pieces = g; guessed.append((key, [x.strip()[:34] for x in g]))
                    else:
                        bad.append((key, f"want {''.join(want)} got {''.join(k for k, _ in m)}", [t[:28] for _, t in m], text[:90])); continue
                else:
                    pieces = [t for _, t in mm]
        if len(pieces) != len(spk) or norm("".join(pieces)) != norm(text):
            bad.append((key, "pieces do not match", [x[:30] for x in pieces])); continue
        for s, t in zip(spk, pieces):
            for u in (long_cut(t) if s == "NARRATOR" else [t]):
                rows.append({"id": len(rows) + 1, "part": p["part"], "paragraph": n, "speaker": s, "text": u.strip()})
if unmatched:
    print("NO ENGLISH PARAGRAPH (read by the previous speaker):", len(unmatched), unmatched[:6])
if guessed:
    print("CUT BY THE BEST FIT (check):", len(guessed))
    if os.environ.get("SHOW_GUESSED"):
        for g in guessed:
            print("  ", g)
if bad:
    for b in bad:
        print("ADD CUTS", b)
    raise SystemExit(f"{len(bad)} paragraphs need cuts in {slug}/ru_cuts.json")
assert norm("".join(r["text"] for r in rows)) == norm("".join(x for p in source for x in p["paragraphs"]))
assert all(any(c.isalnum() for c in r["text"]) for r in rows)
out = os.path.join(D, f"{P}_voice_script_ru.json")
json.dump(rows, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(slug, len(rows), "rows,", sum(len(r["text"]) for r in rows), "characters;", dict(collections.Counter(r["speaker"] for r in rows)))
vg, ve = os.path.join(D, "voices_gemini.json"), os.path.join(D, "voices_gemini_en.json")
if not os.path.exists(vg) and os.path.exists(ve):
    open(vg, "w", encoding="utf-8").write(open(ve, encoding="utf-8").read()); print("voices_gemini.json made from the English table")
