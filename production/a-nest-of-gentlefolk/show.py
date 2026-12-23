#!/usr/bin/env python3
"""show.py FIRST LAST : prints the Russian paragraphs of chapters FIRST..LAST (keys I..XLVI; XLVI = the Epilogue) as `== KEY` then `n. text`."""
import json, sys
src = json.load(open("source_clean.json", encoding="utf-8"))
keys = [x["part"] for x in src]
a, b = keys.index(sys.argv[1]), keys.index(sys.argv[2])
for x in src[a:b + 1]:
    print("== " + x["part"], f"({len(x['paragraphs'])} paragraphs)")
    for n, p in enumerate(x["paragraphs"], 1):
        print(f"{n}. {p}")
