#!/usr/bin/env python3
"""show.py <part key>: the English text of a chapter, each group headed with the Russian paragraph numbers (1-based) it corresponds to (use these as 'para')."""
import json, sys
en = json.load(open("raw/en_paras_fixed.json")); al = json.load(open("alignment.json")); ch = sys.argv[1]
print(f"=== {ch}: {len(al[ch])} groups")
for g in al[ch]:
    print("[RU", ",".join(str(i + 1) for i in g["ru"]) or "-", "]")
    for j in g["en"]: print("  ", en[ch][j])
