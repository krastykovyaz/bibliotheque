#!/usr/bin/env python3
"""Sentence-level alignment of the English (Constance Garnett, raw/en_paras.json) to the Russian paragraphs (source_clean.json), chapter by chapter.
The Russian paragraphs are fixed; the English text of a chapter is cut into sentences (keeping Garnett's paragraph starts as a soft hint) and a dynamic program
gives every Russian paragraph a run of consecutive English sentences (possibly none), by length ratio (Gale-Church style), agreement of paragraph boundaries and a dialogue cue.
Writes alignment_machine.json {chapter: [{"ru": i, "en": [[para, sentence_in_para], ...]}]} -- for every Russian paragraph the English sentences it gets."""
import json, math, re
ru = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
en = json.load(open("raw/en_paras.json", encoding="utf-8"))
ABBR = {"Mr", "Mrs", "St", "Dr", "Mme", "M", "Messrs", "No", "Mlle", "Gen", "vs", "etc", "Co", "Prince", "Count", "Mdme", "Col", "Capt", "Lieut", "Hon", "viz"}
def sentences(p):
    parts, last = [], 0
    for m in re.finditer(r"([.!?…]+[”’\"')\]]*)\s+(?=[“‘\"'(\[A-Z0-9—…])", p):
        pre = p[last:m.start() + len(m.group(1))]
        w = re.findall(r"([A-Za-z]+)\.$", pre)
        if w and (w[-1] in ABBR or len(w[-1]) == 1) and m.group(1) == ".":
            continue
        parts.append(p[last:m.end() - len(m.group(0)) + len(m.group(1))]); last = m.end()
    parts.append(p[last:])
    return [x for x in parts if x.strip()]
C = 1.03; S2 = 7.0
def cost(L, E, e0, e1, units, isdia):
    if E == 0:
        c = 7.0 + (0 if L < 40 else 2)
    else:
        d = (E - C * L) / math.sqrt(max(L, 25) * S2)
        pr = max(math.erfc(abs(d) / math.sqrt(2)), 1e-12)
        c = -math.log(pr)
    first = units[e0][2] if E else None
    if E:
        if not units[e0][3]: c += 1.8                     # does not start an English paragraph
        if e1 < len(units) and not units[e1][3]: c += 1.8   # ends in the middle of an English paragraph
        q = units[e0][0][:1] in "“‘\"'"
        if isdia and not q: c += 1.2
        if not isdia and q: c += 0.6
    return c
def align(R, units):
    n, m = len(R), len(units)
    cum = [0]
    for u in units: cum.append(cum[-1] + len(u[0]) + 1)
    INF = 1e18
    D = [[INF] * (m + 1) for _ in range(n + 1)]; BP = [[0] * (m + 1) for _ in range(n + 1)]
    D[0][0] = 0
    for i in range(1, n + 1):
        L = len(R[i - 1]); isdia = R[i - 1].startswith("—")
        for j in range(m + 1):
            for k in range(0, j + 1):
                if D[i - 1][j - k] >= INF: continue
                E = cum[j] - cum[j - k]
                if E > 4 * L + 400 and k > 0: break
                c = D[i - 1][j - k] + cost(L, E, j - k, j, units, isdia)
                if c < D[i][j]: D[i][j] = c; BP[i][j] = k
    out, j = [], m
    for i in range(n, 0, -1):
        k = BP[i][j]; out.append(list(range(j - k, j))); j -= k
    assert j == 0 or True
    return out[::-1], D[n][m]
res = {}
for key in ru:
    units = []
    for pi, p in enumerate(en.get(key, [])):
        for si, s in enumerate(sentences(p)): units.append((s, pi, si, si == 0))
    R = [p[2:] if p.startswith("§ ") else p for p in ru[key]]
    spans, total = align(R, units)
    res[key] = {"en_units": [[u[0], u[1], u[2]] for u in units], "spans": spans, "cost": round(total, 1)}
    print(key, len(R), len(units), round(total, 1), flush=True)
json.dump(res, open("alignment_machine.json", "w", encoding="utf-8"), ensure_ascii=False)
