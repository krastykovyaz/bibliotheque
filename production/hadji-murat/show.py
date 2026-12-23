#!/usr/bin/env python3
"""show.py CH [CH ...]: prints the numbered Russian paragraphs of the chapters (keys 0 I II ... XXV) with running word counts: `n [cumulative words in the chapter] text`."""
import json, sys
src = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
for k in sys.argv[1:]:
    print(f"== {k}  ({len(src[k])} paragraphs, {sum(len(p.split()) for p in src[k])} words)")
    c = 0
    for n, p in enumerate(src[k], 1):
        c += len(p.split())
        print(f"{n} [{c}] {p}")
