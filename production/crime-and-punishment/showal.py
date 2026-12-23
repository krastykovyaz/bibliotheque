#!/usr/bin/env python3
"""Prints one chapter's machine alignment (alignment_machine.json) in full for a second reader: showal.py <chapter key>"""
import json, sys
ru = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json"))}
en = json.load(open("raw/en_paras.json")); al = json.load(open("alignment_machine.json"))
ch = sys.argv[1]
print(f"=== CHAPTER {ch}: {len(ru[ch])} RU paragraphs, {len(en[ch])} EN paragraphs, {len(al[ch])} groups ===")
for n, g in enumerate(al[ch]):
    print(f"--- group {n}: RU {g['ru']} | EN {g['en']}")
    for i in g["ru"]: print(f"RU[{i}] {ru[ch][i]}")
    for j in g["en"]: print(f"EN[{j}] {en[ch][j]}")
