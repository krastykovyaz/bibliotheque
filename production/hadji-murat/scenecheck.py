#!/usr/bin/env python3
"""scenecheck.py b3 [b4 ...]: for the SCENES of the block modules art_b<N>.py: the length of each scene (estimated English minutes = Russian words / 128), flags scenes outside 2-4.5 minutes
and chapters without a scene at paragraph 1."""
import importlib, json, sys
src = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
order = [(p, n) for p in src for n in range(1, len(src[p]) + 1)]
cum, c = {}, 0
for p, n in order:
    cum[(p, n)] = c; c += len(src[p][n - 1].split())
tot = c
for b in sys.argv[1:]:
    m = importlib.import_module(f"art_{b}")
    sc = sorted(m.SCENES, key=lambda s: cum[(s[0], s[1])])
    parts = []
    for p in dict.fromkeys(s[0] for s in sc):
        parts.append(p)
        if (p, 1) not in {(s[0], s[1]) for s in sc}: print("NO SCENE AT PARAGRAPH 1 of", p)
    names = {s[2] for s in sc}
    for n in names:
        if n not in m.FUNCS or n not in m.ALT: print("MISSING FUNC/ALT", n)
    for i, s in enumerate(sc):
        nxt = cum[(sc[i + 1][0], sc[i + 1][1])] if i + 1 < len(sc) else None
        if nxt is None:
            last = [pp for pp in src][-1]
            nxt = tot if b == "b8" else cum[(parts[-1], len(src[parts[-1]]))] + len(src[parts[-1]][-1].split())
        mins = (nxt - cum[(s[0], s[1])]) / 128
        print(f"{s[0]:>5} {s[1]:>3}  {s[2]:<34} {mins:4.1f} min" + ("   <-- short" if mins < 2 else "   <-- LONG" if mins > 4.5 else ""))
    print(len(sc), "scenes,", len(names), "distinct pictures; part keys with a PART_ART:", sorted(m.PART_ART))
