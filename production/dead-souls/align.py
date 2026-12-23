#!/usr/bin/env python3
"""Paragraph alignment RU <-> EN per chapter (length-based dynamic programming, Gale-Church style, with a dialogue cue).
Writes alignment.json {chapter: [{"ru": [i..], "en": [j..]}]} (0-based paragraph numbers) and prints the non-1:1 groups for review."""
import json, math, re
ru = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
en = json.load(open("raw/en_paras.json"))
BEADS = [(1, 1), (1, 0), (0, 1), (2, 1), (1, 2), (2, 2), (3, 1), (1, 3), (3, 2), (2, 3), (4, 1), (1, 4), (3, 3), (1, 5), (1, 6), (5, 1), (2, 4), (4, 2), (4, 3), (3, 4), (4, 4), (1, 7), (1, 8)]
PRIOR = {(1, 1): 0.0, (1, 0): 6, (0, 1): 6, (2, 1): 2.2, (1, 2): 2.2, (2, 2): 3.5, (3, 1): 3.5, (1, 3): 3.5, (3, 2): 4.5, (2, 3): 4.5, (4, 1): 5, (1, 4): 5, (3, 3): 5.5, (1, 5): 5.5, (1, 6): 6, (5, 1): 6, (2, 4): 5.5, (4, 2): 5.5, (4, 3): 6, (3, 4): 6, (4, 4): 7, (1, 7): 6.5, (1, 8): 7}
C = 1.3; S2 = 8.0
def clen(ps): return sum(len(p) for p in ps)
def starts_dialog_ru(p): return p.startswith("—") or p.startswith("«")
def starts_dialog_en(p): return p[:1] in "\"“‘'"
def cost(a, b, bead):
    l1, l2 = clen(a), clen(b)
    if l1 == 0 and l2 == 0: return 0
    if l1 == 0 or l2 == 0: return PRIOR[bead] + 12
    d = (l2 - C * l1) / math.sqrt(max(l1, 20) * S2)
    pr = math.erfc(abs(d) / math.sqrt(2)); pr = max(pr, 1e-12)
    c = -math.log(pr) + PRIOR[bead]
    # dialogue cue: a bead whose first paragraphs disagree on dialogue is unlikely
    if a and b and starts_dialog_ru(a[0]) != starts_dialog_en(b[0]): c += 1.5
    return c
def align(R, E):
    n, m = len(R), len(E)
    INF = 1e18
    D = [[INF] * (m + 1) for _ in range(n + 1)]; BP = [[None] * (m + 1) for _ in range(n + 1)]
    D[0][0] = 0
    for i in range(n + 1):
        for j in range(m + 1):
            if D[i][j] >= INF: continue
            for (x, y) in BEADS:
                if i + x > n or j + y > m: continue
                c = D[i][j] + cost(R[i:i + x], E[j:j + y], (x, y))
                if c < D[i + x][j + y]: D[i + x][j + y] = c; BP[i + x][j + y] = (i, j, x, y)
    out, i, j = [], n, m
    while (i, j) != (0, 0):
        pi, pj, x, y = BP[i][j]; out.append({"ru": list(range(pi, i)), "en": list(range(pj, j))}); i, j = pi, pj
    return out[::-1]
res = {k: align(ru[k], en[k]) for k in ru}
json.dump(res, open("alignment_machine.json", "w"), indent=0)
tot = sum(len(v) for v in res.values()); odd = [(k, g) for k, v in res.items() for g in v if (len(g["ru"]), len(g["en"])) != (1, 1)]
print("groups", tot, "non 1:1", len(odd))
from collections import Counter
print(Counter((len(g["ru"]), len(g["en"])) for _, g in odd))
