#!/usr/bin/env python3
"""Gale-Church style paragraph alignment of the Russian (source_clean.json) and English (en_chapters.json). Writes align_auto.json:
list of {"ru": [(part_idx, para_idx),...], "en": [(chap_idx, para_idx),...]} beads, in order. Only a first draft: the result is proof-read."""
import json, math, sys
RU = json.load(open("source_clean.json")); EN = json.load(open("en_chapters.json"))
ru = [(i, j, p) for i, x in enumerate(RU) for j, p in enumerate(x["paragraphs"])]
en = [(i, j, p) for i, x in enumerate(EN) for j, p in enumerate(x["paragraphs"]) if p.strip("* ") and not p.startswith("Transcriber") and not p.startswith("Page numbers")]
C = sum(len(p) for *_, p in en) / sum(len(p) for *_, p in ru)
print(len(ru), len(en), "ratio", C)
QU = ('"', "“", "‘", "'")
def dlg_ru(p): return p[0] in "—–-"
def dlg_en(p): return p[0] in QU
def cost(rs, es):
    lr = sum(len(p) for *_, p in rs); le = sum(len(p) for *_, p in es)
    if lr == 0 or le == 0:
        return 6.0 + 0.002 * (lr + le)
    d = (le - C * lr) / math.sqrt(max(lr, 20) * C * 1.0 * 3.0)
    pr = math.erfc(abs(d) / math.sqrt(2))
    c = -math.log(max(pr, 1e-9))
    # dialogue marker agreement for first paragraph
    if dlg_ru(rs[0][2]) != dlg_en(es[0][2]): c += 1.5
    return c
MOVES = [(1, 1, 0.0), (1, 0, 0.5), (0, 1, 0.5), (2, 1, 0.6), (1, 2, 0.6), (2, 2, 1.2), (3, 1, 1.2), (1, 3, 1.2), (3, 2, 1.6), (2, 3, 1.6), (4, 1, 2), (1, 4, 2)]
n, m = len(ru), len(en)
BAND = 400
INF = 1e18
best = {}; back = {}
best[(0, 0)] = 0.0
import collections
rows = [dict() for _ in range(n + 1)]; bk = [dict() for _ in range(n + 1)]
rows[0][0] = 0.0
for i in range(n + 1):
    centre = int(i * m / n)
    for j in range(max(0, centre - BAND), min(m, centre + BAND) + 1):
        b = rows[i].get(j)
        if b is None: continue
        for di, dj, pen in MOVES:
            ni, nj = i + di, j + dj
            if ni > n or nj > m: continue
            if len({x[0] for x in ru[i:ni]}) > 1 or len({x[0] for x in en[j:nj]}) > 1: continue
            c = b + pen + cost(ru[i:ni], en[j:nj])
            # soft anchors: an English chapter opening should meet a Russian chapter opening, and the two kinds of break should not drift apart
            if nj > j and i < n and en[j][1] == 0 and ru[i][1] == 0 and ni > i: c -= 2.0
            elif nj > j and i < n and en[j][1] == 0 and ni > i and ru[i][1] != 0: c += 1.5
            if c < rows[ni].get(nj, INF):
                rows[ni][nj] = c; bk[ni][nj] = (i, j)
    rows[i] = {k: v for k, v in rows[i].items()} if i == n else rows[i]
    if i % 500 == 0: print(i, file=sys.stderr)
i, j = n, m
beads = []
while (i, j) != (0, 0):
    pi, pj = bk[i][j]
    beads.append({"ru": [(a, b) for a, b, _ in ru[pi:i]], "en": [(a, b) for a, b, _ in en[pj:j]]})
    i, j = pi, pj
beads.reverse()
json.dump(beads, open("align_auto.json", "w"))
print(len(beads), "beads; cost", rows[n][m])
