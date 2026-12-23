#!/usr/bin/env python3
"""dump_src.py FROM TO: prints the Russian paragraphs of parts FROM..TO of source_clean.json, one per line, numbered (for the translators)."""
import json, sys
S = json.load(open("source_clean.json", encoding="utf-8"))
keys = [x["part"] for x in S]
a, b = keys.index(sys.argv[1]), keys.index(sys.argv[2])
for x in S[a:b + 1]:
    print("== " + x["part"], f"({len(x['paragraphs'])} paragraphs)")
    for n, p in enumerate(x["paragraphs"], 1):
        print(f"[{n}] {p}")
