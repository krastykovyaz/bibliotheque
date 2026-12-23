#!/usr/bin/env python3
"""showch.py I [II ...]: prints the numbered Russian paragraphs of the chapters (for translators and picture authors)."""
import json, sys
src = {x["part"]: x for x in json.load(open("source_clean.json", encoding="utf-8"))}
for k in sys.argv[1:]:
    print(f"== {k}  {src[k]['title']}  ({len(src[k]['paragraphs'])} paragraphs)")
    for i, p in enumerate(src[k]["paragraphs"], 1):
        print(f"[{i}] {p}\n")
