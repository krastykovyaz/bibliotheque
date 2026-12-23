#!/usr/bin/env python3
"""mt/out/*.json -> translation_en.json, checking that every Russian paragraph has its English and verse keeps its lines."""
import glob, json, re
T = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
E = {}
for f in sorted(glob.glob("mt/out/chunk_*.json")):
    d = json.load(open(f, encoding="utf-8")); assert not set(d) & set(E), f; E.update(d)
want = [f"{k}:{i}" for k, ps in T.items() for i in range(len(ps))]
print("missing", [i for i in want if not E.get(i, "").strip()][:20], "extra", [i for i in E if i not in set(want)][:20])
for k, ps in T.items():
    for i, p in enumerate(ps):
        t = E[f"{k}:{i}"]
        r = len(t) / max(1, len(p))
        if p.count("\n") != t.count("\n"): print("LINES", k, i)
        if len(p) > 80 and not .8 < r < 1.8: print("RATIO", k, i, round(r, 2), len(p))
        if re.search("[а-яА-Я]", t): print("CYR", k, i, t[:200])
        for m in "*†":
            if p.count(m) != t.count(m): print("MARK", k, i, m)
        if (p[:2] in ("§ ", "* ", "† ")) != (t[:2] in ("§ ", "* ", "† ")): print("PREFIX", k, i)
json.dump({k: [E[f"{k}:{i}"] for i in range(len(ps))] for k, ps in T.items()}, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("paragraphs", len(want), "English words", sum(len(x.split()) for x in E.values()))
