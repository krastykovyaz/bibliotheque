#!/usr/bin/env python3
"""Paragraph alignment RU <-> EN per chapter (length-based dynamic programming, Gale-Church style, with a dialogue cue), run section by section when the section
markers ('§ I' ...) agree in both texts. Writes alignment_machine.json {chapter: [{"ru": [i..], "en": [j..]}]} (0-based paragraph numbers)."""
import json, math
ru = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
en = json.load(open("raw/en_fixed.json", encoding="utf-8"))
BEADS = [(1, 1), (1, 0), (0, 1), (2, 1), (1, 2), (2, 2), (3, 1), (1, 3), (3, 2), (2, 3), (4, 1), (1, 4), (3, 3), (1, 5), (1, 6), (5, 1), (2, 4), (4, 2), (4, 3), (3, 4), (4, 4), (1, 7), (1, 8), (6, 1), (5, 2), (2, 5)]
PRIOR = {(1, 1): 0.0, (1, 0): 6, (0, 1): 6, (2, 1): 2.2, (1, 2): 2.2, (2, 2): 3.5, (3, 1): 3.5, (1, 3): 3.5, (3, 2): 4.5, (2, 3): 4.5, (4, 1): 5, (1, 4): 5, (3, 3): 5.5, (1, 5): 5.5, (1, 6): 6, (5, 1): 6, (2, 4): 5.5, (4, 2): 5.5, (4, 3): 6, (3, 4): 6, (4, 4): 7, (1, 7): 6.5, (1, 8): 7, (6, 1): 6.5, (5, 2): 6.5, (2, 5): 6.5}
C = 1.13; S2 = 8.0
def clen(ps): return sum(len(p) for p in ps)
def dlg_ru(p): return p.startswith("—")
def dlg_en(p): return p[:1] in "\"“‘'"
def cost(a, b, bead):
    l1, l2 = clen(a), clen(b)
    if l1 == 0 and l2 == 0: return 0
    if l1 == 0 or l2 == 0: return PRIOR[bead] + 12
    d = (l2 - C * l1) / math.sqrt(max(l1, 20) * S2)
    pr = max(math.erfc(abs(d) / math.sqrt(2)), 1e-12)
    c = -math.log(pr) + PRIOR[bead]
    if a and b and dlg_ru(a[0]) != dlg_en(b[0]): c += 1.5
    return c
def align(R, E, r0=0, e0=0):
    n, m = len(R), len(E); INF = 1e18
    D = [[INF] * (m + 1) for _ in range(n + 1)]; BP = [[None] * (m + 1) for _ in range(n + 1)]; D[0][0] = 0
    for i in range(n + 1):
        for j in range(m + 1):
            if D[i][j] >= INF: continue
            for (x, y) in BEADS:
                if i + x > n or j + y > m: continue
                c = D[i][j] + cost(R[i:i + x], E[j:j + y], (x, y))
                if c < D[i + x][j + y]: D[i + x][j + y] = c; BP[i + x][j + y] = (i, j, x, y)
    out, i, j = [], n, m
    while (i, j) != (0, 0):
        pi, pj, x, y = BP[i][j]; out.append({"ru": list(range(r0 + pi, r0 + i)), "en": list(range(e0 + pj, e0 + j))}); i, j = pi, pj
    return out[::-1]
def secs(ps):
    idx = [i for i, p in enumerate(ps) if p.startswith("§ ") and p[2:].strip() in ("I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X") ]
    return idx
res = {}
for k in ru:
    R, E = ru[k], en[k]
    # the epigraph block of 1.I (up to the first '§ I') and section markers
    rs = [i for i in secs(R) if R[i] in {"§ " + x for x in ["I","II","III","IV","V","VI","VII","VIII","IX","X"]}]
    es = secs(E)
    rl = [R[i] for i in rs]; el = [E[i] for i in es]
    if k == "1.I":  # first '§ I' of the chapter body is the one after the epigraph (the epigraph lines are '§ ...' too but not numerals)
        pass
    if rl == el and rl:
        gs = []
        rb = rs + [len(R)]; eb = es + [len(E)]
        if rs[0] > 0 or es[0] > 0: gs += align(R[:rs[0]], E[:es[0]], 0, 0)
        for a in range(len(rs)):
            gs += align(R[rb[a]:rb[a+1]], E[eb[a]:eb[a+1]], rb[a], eb[a])
        res[k] = gs
    else:
        print("sections differ in", k, len(rl), len(el)); res[k] = align(R, E)
json.dump(res, open("alignment_machine.json", "w"), indent=0)
from collections import Counter
odd = [(k, g) for k, v in res.items() for g in v if (len(g["ru"]), len(g["en"])) != (1, 1)]
print("groups", sum(len(v) for v in res.values()), "non 1:1", len(odd)); print(Counter((len(g["ru"]), len(g["en"])) for _, g in odd))
for k, v in res.items(): print(k, sum(1 for g in v if (len(g["ru"]), len(g["en"])) != (1, 1)), end="; ")
