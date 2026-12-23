#!/usr/bin/env python3
"""Paragraph alignment RU <-> EN (length-based DP, Gale-Church style, dialogue cue). One chapter at a time; for the parts whose chapter division differs
between the Russian text and Maude's translation (1.1: 25 vs 28 chapters, 2.2: 21 vs 22) the whole part is aligned and the English is cut at the Russian chapter
boundaries. Writes raw/en_cut.json (English keyed by the Russian chapters) and alignment_machine.json {chapter: [{"ru": [i..], "en": [j..]}]}."""
import json, math, collections
ru = json.load(open("raw/ru_clean0.json", encoding="utf-8")); en = json.load(open("raw/en_parts.json", encoding="utf-8"))
BEADS = [(1, 1), (1, 0), (0, 1), (2, 1), (1, 2), (2, 2), (3, 1), (1, 3), (3, 2), (2, 3), (4, 1), (1, 4), (3, 3), (1, 5), (1, 6), (5, 1), (2, 4), (4, 2), (4, 3), (3, 4), (4, 4), (1, 7), (1, 8), (6, 1), (5, 2), (2, 5)]
PRIOR = {(1, 1): 0.0, (1, 0): 6, (0, 1): 6, (2, 1): 2.2, (1, 2): 2.2, (2, 2): 3.5, (3, 1): 3.5, (1, 3): 3.5, (3, 2): 4.5, (2, 3): 4.5, (4, 1): 5, (1, 4): 5, (3, 3): 5.5, (1, 5): 5.5, (1, 6): 6, (5, 1): 6, (2, 4): 5.5, (4, 2): 5.5, (4, 3): 6, (3, 4): 6, (4, 4): 7, (1, 7): 6.5, (1, 8): 7, (6, 1): 6.5, (5, 2): 6.5, (2, 5): 6.5}
tr = sum(len(p) for v in ru.values() for p in v); te = sum(len(p) for v in en.values() for p in v)
C = te / tr; S2 = 8.0
print("char ratio EN/RU", round(C, 3))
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
def align(R, E):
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
        pi, pj, x, y = BP[i][j]; out.append({"ru": list(range(pi, i)), "en": list(range(pj, j))}); i, j = pi, pj
    return out[::-1]
parts = collections.OrderedDict()
for k in ru: parts.setdefault(".".join(k.split(".")[:2]), []).append(k)
res, en_cut, crossing = {}, {}, []
for p, ks in parts.items():
    eks = [k for k in en if k.startswith(p + ".")]
    if len(ks) == len(eks):
        for k, ek in zip(ks, eks):
            res[k] = align(ru[k], en[ek]); en_cut[k] = en[ek]
    else:
        R, owner = [], []
        for k in ks:
            for i in range(len(ru[k])): R.append(ru[k][i]); owner.append((k, i))
        E = [x for ek in eks for x in en[ek]]
        g = align(R, E)
        # cut: each group belongs to the chapter of its first RU paragraph (an EN-only group stays with the previous chapter)
        cur = ks[0]; groups = {k: [] for k in ks}
        for x in g:
            if x["ru"]:
                chs = []
                for i in x["ru"]:
                    if owner[i][0] not in chs: chs.append(owner[i][0])
                if len(chs) > 1:       # a group straddling a Russian chapter boundary: the English goes with the first chapter, the rest stay unmatched for the readers
                    crossing.append((p, [owner[i] for i in x["ru"]]))
                    for n, c in enumerate(chs):
                        groups[c].append({"ru": [i for i in x["ru"] if owner[i][0] == c], "en": x["en"] if n == 0 else []})
                    cur = chs[-1]; continue
                cur = chs[0]
            groups[cur].append(x)
        for k in ks:
            ro = [owner[i][1] for x in groups[k] for i in x["ru"]]; eo = [j for x in groups[k] for j in x["en"]]
            base_r = min(ro) if ro else 0; base_e = min(eo) if eo else 0
            en_cut[k] = [E[j] for j in eo]
            res[k] = [{"ru": [owner[i][1] - base_r for i in x["ru"]], "en": [eo.index(j) for j in x["en"]]} for x in groups[k]]
        print(p, "part-level alignment; cut points (RU chapter: EN paragraphs):", {k: len(en_cut[k]) for k in ks})
for k in ru:
    R_ = [i for g in res[k] for i in g["ru"]]; E_ = [j for g in res[k] for j in g["en"]]
    assert R_ == list(range(len(ru[k]))), (k, "ru"); assert E_ == list(range(len(en_cut[k]))), (k, "en")
json.dump(en_cut, open("raw/en_cut.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
json.dump(res, open("alignment_machine.json", "w"), indent=0)
odd = [(k, g) for k, v in res.items() for g in v if (len(g["ru"]), len(g["en"])) != (1, 1)]
print("groups", sum(len(v) for v in res.values()), "non 1:1", len(odd), collections.Counter((len(g["ru"]), len(g["en"])) for _, g in odd).most_common(12))
print("crossing groups:", crossing)
