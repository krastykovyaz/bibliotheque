#!/usr/bin/env python3
"""Prints the numbered Russian paragraphs of a chapter: show_ru.py XIV [first [last]]"""
import json, sys
src = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
p = src[sys.argv[1]]
a = int(sys.argv[2]) if len(sys.argv) > 2 else 1
b = int(sys.argv[3]) if len(sys.argv) > 3 else len(p)
for n in range(a, b + 1):
    print(f"[{n}] {p[n - 1]}\n")
