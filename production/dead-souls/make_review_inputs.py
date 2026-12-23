#!/usr/bin/env python3
"""Writes review/in/<chapter>.txt: the machine alignment group by group, both texts in full, for the second readers."""
import json
ru = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
en = json.load(open("raw/en_paras.json", encoding="utf-8")); al = json.load(open("alignment_machine.json"))
for ch, gs in al.items():
    out = [f"# CHAPTER {ch}: {len(ru[ch])} Russian paragraphs (RU0..RU{len(ru[ch])-1}), {len(en[ch])} English paragraphs (EN0..EN{len(en[ch])-1}), {len(gs)} machine groups (G0..G{len(gs)-1})\n"]
    for gi, g in enumerate(gs):
        out.append(f"## G{gi}  RU{g['ru']}  EN{g['en']}")
        for i in g["ru"]: out.append(f"RU{i}: {ru[ch][i]}")
        for j in g["en"]: out.append(f"EN{j}: {en[ch][j]}")
        out.append("")
    open(f"review/in/{ch}.txt", "w", encoding="utf-8").write("\n".join(out))
print(len(al), "files")
