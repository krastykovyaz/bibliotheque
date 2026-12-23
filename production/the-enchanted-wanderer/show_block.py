#!/usr/bin/env python3
"""show_block.py I [II ...]  -> prints the Russian paragraphs of those chapters, numbered (the numbering the English file must follow)."""
import json, sys
src = {x["part"]: x["paragraphs"] for x in json.load(open(__file__.rsplit("/", 1)[0] + "/source_clean.json", encoding="utf-8"))}
for k in sys.argv[1:]:
    print("== " + k)
    for n, p in enumerate(src[k], 1):
        print(f"[{n}] {p}")
