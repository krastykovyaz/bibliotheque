#!/usr/bin/env python3
"""show_block.py N [first_paragraph last_paragraph]: prints the Russian paragraphs of translation block N (blocks.json) from source_clean.json, numbered as in the source ("== KEY" lines
open a chapter; "@n" = first paragraph number of that piece when the block starts inside a chapter). Read-only; the source is never edited."""
import json, sys
src = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
KEYS = list(src)
B = {b["n"]: b for b in json.load(open("blocks.json"))}[int(sys.argv[1])]
a, b = B["from"][0], B["to"][0]
for k in KEYS[KEYS.index(a):KEYS.index(b) + 1]:
    lo = B["from"][1] if k == a else 1
    hi = B["to"][1] if (k == b and B["to"][1]) else len(src[k])
    print(f"== {k}" + (f" @{lo}" if lo != 1 else "") + f"    ({lo}-{hi} of {len(src[k])} paragraphs)")
    for n in range(lo, hi + 1):
        print(f"[{n}] {src[k][n - 1]}")
