#!/usr/bin/env python3
"""Anchored version of align.py: the reviewers' anchors (review/fix_R*.json: Russian chapter starts and verified paragraph pairs) split the two texts into segments, each segment is aligned by the same dynamic programme. Writes align_final.json (beads) and anchors_used.json."""
import json, glob, math, re, sys
sys.setrecursionlimit(10000)
exec(open("align.py").read().split("MOVES =")[0].split("print(len(ru)")[0])   # loads RU, EN, ru, en, C and helpers (up to the first print)
src = open("align.py").read()
exec(src[src.index("QU = "):src.index("MOVES =")])
MOVES = [(1, 1, 0.0), (1, 0, 0.5), (0, 1, 0.5), (2, 1, 0.6), (1, 2, 0.6), (2, 2, 1.2), (3, 1, 1.2), (1, 3, 1.2), (3, 2, 1.6), (2, 3, 1.6), (4, 1, 2), (1, 4, 2)]
ridx = {(a, b): k for k, (a, b, _) in enumerate(ru)}
eidx = {(a, b): k for k, (a, b, _) in enumerate(en)}
rpart = {x["part"]: i for i, x in enumerate(RU)}
epart = {(x["part"], x["chapter"]): i for i, x in enumerate(EN)}
def rkey(s):
    p, n = s.rsplit(":", 1); return ridx[(rpart[p], int(n))]
def ekey(s):
    p, n = s.rsplit(":", 1); a, c = p.split(".", 1); ci, n = epart[(a, c)], int(n)
    while (ci, n) not in eidx and n < len(EN[ci]["paragraphs"]): n += 1      # a separator line: take the next paragraph
    return eidx[(ci, n)]
anchors = []
for f in sorted(glob.glob("review/fix_R*.json")):
    d = json.load(open(f))
    for k, v in d["boundaries"].items():
        anchors.append((rkey(f"{k}:0"), ekey(v["en"]), "boundary " + k))
    for r, e in d["anchors"]:
        try: anchors.append((rkey(r), ekey(e), f))
        except Exception as ex: print("bad anchor", r, e, ex, file=sys.stderr)
anchors.sort()
good, dropped = [(0, 0, "start")], []
for r, e, w in anchors:
    pr, pe, _ = good[-1]
    if r > pr and e > pe: good.append((r, e, w))
    elif (r, e) != (pr, pe): dropped.append((r, e, w))
good.append((len(ru), len(en), "end"))
print(len(good) - 2, "anchors used,", len(dropped), "dropped", file=sys.stderr)
json.dump({"used": good, "dropped": dropped}, open("anchors_used.json", "w"))
beads = []
INF = 1e18
def seg(i0, j0, i1, j1):
    R, E = ru[i0:i1], en[j0:j1]; n, m = len(R), len(E)
    if n == 0 or m == 0:
        return [(i0, i1, j0, j1)] if n or m else []
    rows = [dict() for _ in range(n + 1)]; bk = [dict() for _ in range(n + 1)]
    rows[0][0] = 0.0
    band = max(60, abs(n - m) + 40)
    for i in range(n + 1):
        centre = int(i * m / n)
        for j in range(max(0, centre - band), min(m, centre + band) + 1):
            b = rows[i].get(j)
            if b is None: continue
            for di, dj, pen in MOVES:
                ni, nj = i + di, j + dj
                if ni > n or nj > m: continue
                if len({x[0] for x in R[i:ni]}) > 1 or len({x[0] for x in E[j:nj]}) > 1: continue
                c = b + pen + cost(R[i:ni], E[j:nj])
                if c < rows[ni].get(nj, INF): rows[ni][nj] = c; bk[ni][nj] = (i, j)
    if m not in rows[n]:                       # band too narrow: one bead for the whole segment
        return [(i0, i1, j0, j1)]
    out, i, j = [], n, m
    while (i, j) != (0, 0):
        pi, pj = bk[i][j]; out.append((i0 + pi, i0 + i, j0 + pj, j0 + j)); i, j = pi, pj
    return out[::-1]
for (r0, e0, _), (r1, e1, _) in zip(good, good[1:]):
    beads += seg(r0, e0, r1, e1)
out = [{"ru": [(a, b) for a, b, _ in ru[i0:i1]], "en": [(a, b) for a, b, _ in en[j0:j1]]} for i0, i1, j0, j1 in beads]
json.dump(out, open("align_final.json", "w"))
import collections
print(len(out), "beads", collections.Counter((len(b["ru"]), len(b["en"])) for b in out).most_common(8))
