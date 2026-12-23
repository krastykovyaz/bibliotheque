#!/usr/bin/env python3
"""alignment_machine.json -> review/in/<chapter>.txt: the machine pairing, group by group, for the second readers."""
import json
ru = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
en = json.load(open("raw/en_fixed.json", encoding="utf-8")); al = json.load(open("alignment_machine.json"))
for k, gs in al.items():
    with open(f"review/in/{k}.txt", "w", encoding="utf-8") as f:
        for n, g in enumerate(gs):
            f.write(f"### G{n}  RU{g['ru']}  EN{g['en']}\n")
            for i in g["ru"]: f.write(f"RU[{i}] {ru[k][i]}\n")
            for j in g["en"]: f.write(f"EN[{j}] {en[k][j]}\n")
            f.write("\n")
print("ok")
