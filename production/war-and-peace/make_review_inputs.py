#!/usr/bin/env python3
"""alignment_machine.json -> review/in/<chapter>.txt (machine pairing group by group, plus the places where the two Russian sources disagree) and
review/tasks.json (reader N -> chapters, about 7,000 Russian words each)."""
import json, os
from clean_ru import clean_par
import re, unicodedata
ru = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
en = json.load(open("translation_en.json", encoding="utf-8")); al = json.load(open("alignment_machine.json"))
pairs = json.load(open("raw/ru_pairs.json", encoding="utf-8"))
def n(t): return re.sub(r"[^\w]+", "", clean_par(t).lower().replace("ё", "е"))
real = {}
for p in pairs:
    if p["kind"] == "differs" and n("".join(p["ws"])) == n("".join(p["az"])): continue
    real.setdefault(p["chapter"], []).append(p)
os.makedirs("review/in", exist_ok=True)
for k, gs in al.items():
    with open(f"review/in/{k}.txt", "w", encoding="utf-8") as f:
        if k in real:
            f.write("=== RUSSIAN SOURCE DISAGREEMENTS (text above = Wikisource, the base text; AZ = az.lib.ru) ===\n")
            for p in real[k]:
                f.write(f"-- near RU[{p['ru_par'][0] if p['ru_par'] else '?'}]-RU[{p['ru_par'][-1] if p['ru_par'] else '?'}] ({p['kind']})\n  WS: " + " // ".join(p["ws"]) + "\n  AZ: " + (" // ".join(p["az"]) or "(nothing)") + "\n")
            f.write("=== END DISAGREEMENTS ===\n\n")
        for i, g in enumerate(gs):
            f.write(f"### G{i}  RU{g['ru']}  EN{g['en']}\n")
            for a in g["ru"]: f.write(f"RU[{a}] {ru[k][a]}\n")
            for b in g["en"]: f.write(f"EN[{b}] {en[k][b]}\n")
            f.write("\n")
tasks, cur, w, n_ = [], [], 0, 1
for k in ru:
    ww = len(" ".join(ru[k]).split())
    if cur and w + ww > 7500: tasks.append({"reader": n_, "chapters": cur, "ru_words": w}); n_ += 1; cur, w = [], 0
    cur.append(k); w += ww
tasks.append({"reader": n_, "chapters": cur, "ru_words": w})
json.dump(tasks, open("review/tasks.json", "w"), indent=0)
print(len(tasks), "readers;", sum(len(v) for v in real.values()), "real source disagreements in", len(real), "chapters")
