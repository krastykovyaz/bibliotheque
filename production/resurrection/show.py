#!/usr/bin/env python3
"""show.py <chapter> [<chapter> ...]: every alignment group (final alignment.json), full text, with group index, RU and EN paragraph numbers (0-based)."""
import json, sys
ru = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json"))}
en = json.load(open("raw/en_paras_fixed.json")); al = json.load(open("alignment.json"))
for ch in sys.argv[1:]:
    print(f"\n######## CHAPTER {ch}  (RU paragraphs {len(ru[ch])}, EN paragraphs {len(en[ch])}, groups {len(al[ch])})")
    for gi, g in enumerate(al[ch]):
        print(f"--- group {gi}  RU {g['ru']}  EN {g['en']}")
        for i in g["ru"]: print(f"  R{i}: {ru[ch][i]}")
        for j in g["en"]: print(f"  E{j}: {en[ch][j]}")
