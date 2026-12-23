#!/usr/bin/env python3
"""show.py <chapter> [<chapter> ...]: every alignment group (MACHINE alignment until review is applied), full text, with group index, RU and EN paragraph numbers (0-based).
Usage by readers: python3 show.py --group N  (N = 0-based line of review/groups.json) prints all chapters of that group."""
import json, sys, os
ru = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json"))}
en = json.load(open("raw/en_paras_fixed.json" if os.path.exists("raw/en_paras_fixed.json") else "raw/en_paras.json"))
al = json.load(open("alignment_machine.json"))
chs = sys.argv[1:]
if chs[:1] == ["--group"]: chs = json.load(open("review/groups.json"))[int(chs[1])]
for ch in chs:
    print(f"\n######## CHAPTER {ch}  (RU paragraphs {len(ru[ch])}, EN paragraphs {len(en[ch])}, groups {len(al[ch])})")
    for gi, g in enumerate(al[ch]):
        print(f"--- group {gi}  RU {g['ru']}  EN {g['en']}")
        for i in g["ru"]: print(f"  R{i}: {ru[ch][i]}")
        for j in g["en"]: print(f"  E{j}: {en[ch][j]}")
