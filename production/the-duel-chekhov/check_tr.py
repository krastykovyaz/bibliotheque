#!/usr/bin/env python3
"""Quick check: paragraph counts of tr/*.txt per chapter against source_clean.json; prints mismatches with line starts."""
import glob, json, re
src = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
T = {}
for f in sorted(glob.glob("tr/*.txt")):
    part = None
    for line in open(f, encoding="utf-8").read().split("\n"):
        if not line.strip() or line.startswith("@"):
            continue
        if line.startswith("== "):
            part = line[3:].strip(); T[part] = []; continue
        T[part].append(line)
for p, L in T.items():
    ok = len(L) == len(src[p])
    print(p, len(src[p]), len(L), "OK" if ok else "MISMATCH")
    if not ok:
        for i in range(max(len(L), len(src[p]))):
            a = src[p][i][:40] if i < len(src[p]) else "-"
            b = re.sub(r"\|\w\|", "", L[i])[:40] if i < len(L) else "-"
            print("  ", i + 1, a, "||", b)
