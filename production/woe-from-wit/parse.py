#!/usr/bin/env python3
"""raw/act1..4.wiki (ru.wikisource, «Горе от ума (Грибоедов)/ПСС 1911 (ВТ)») -> raw/units.json and raw/to_translate.txt.
Units: {"i": id, "part": act, "k": "scene"|"set"|"dir"|"sp"|"rem"|"line", "t": text, "ind": printed indent}. Words are not changed."""
import json, re, os, unicodedata
os.chdir(os.path.dirname(os.path.abspath(__file__)))
ROMAN = ["I", "II", "III", "IV"]

def clean(s):
    s = re.sub(r"\{\{(?:razr2?|lang\|fr)\|([^{}]*)\}\}", r"\1", s)
    s = s.replace("''", "").replace("&nbsp;", " ").replace("\xa0", " ").replace("<br />", " ")
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", s)).strip()

U, U_open = [], []
def add(part, k, t, **kw): U.append(dict(i=len(U) + 1, part=part, k=k, t=t, **kw))

for n, part in enumerate(ROMAN, 1):
    for line in open(f"raw/act{n}.wiki", encoding="utf-8").read().split("<div class='drama text'>")[1].split("</div>")[0].split("\n"):
        line = clean(line)
        line = line.replace("{{lang|fr|Eh!", "Eh!")
        if "Eh! bon" in line: U_open.append(1)
        elif U_open and line.endswith("}}") and line.count("}}") > line.count("{{"): line = line[:-2]; U_open.clear()
        if not line or line.startswith("[[") or line in ("<poem>", "</poem>") or line.startswith("== "): continue
        m = re.match(r"^=== (.*) ===$", line)
        if m: add(part, "scene", m[1]); continue
        line = re.sub(r"^\{\{№\|\d+\}\}\s*", "", line)
        m = re.match(r"^\{\{[Rr]em\|(.*)\}\}$", line)
        if m: add(part, "set", m[1]); continue
        m = re.match(r"^\{\{[Rr]e\|([^|{}]*)(?:\|(.*))?\}\}$", line)
        if m:
            if m[1]:
                add(part, "sp", m[1])
                if m[2]: add(part, "rem", m[2])
            else: add(part, "dir", m[2])
            continue
        if not line: continue
        ind = 0
        m = re.match(r"^\{\{indent\|(\d+)\}\}\s*", line)
        if m: ind, line = int(m[1]), line[m.end():]
        assert "{" not in line and "<" not in line and "[" not in line, (part, line)
        add(part, "line", line, ind=ind)

json.dump(U, open("raw/units.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
with open("raw/to_translate.txt", "w", encoding="utf-8") as f:
    names = set()
    for u in U:
        if u["k"] == "sp": f.write(f"= {u['t']}\n")
        elif u["k"] == "scene": f.write(f"## {u['part']} {u['t']}\n")
        else: f.write(f"{u['i']}{'' if u['k']=='line' else ' ['+u['k']+']'} {u['t']}\n")
