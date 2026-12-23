#!/usr/bin/env python3
"""raw/wikisource.wiki (ru.wikisource «Записки сумасшедшего (Гоголь)») -> source_clean.json and letters.json (which paragraphs are the dog's letters,
set in italics on the wiki page). Only wiki markup is removed. The story has no chapters: the six parts are this edition's, and every date of the
diary is a "§ " paragraph. FIXES are the obvious errors, checked against ilibrary.ru/text/14 (raw/ilibrary_text14.txt)."""
import json, re

FIXES = [("=== Никакого числа.", "=== Никоторого числа."),   # the date as ilibrary and the scholarly editions print it
         ("Ах, mа chère", "Ах, ma chère"),              # a Cyrillic «а» inside the French word
         ("случается».- «Нет", "случается». — «Нет")]        # a hyphen for the dash
PARTS = {"I": "Октября 3.", "II": "Ноября 6.", "III": "Ноября 13.", "IV": "Декабря 3.", "V": "Год 2000", "VI": "Мадрид."}

s = open("raw/wikisource.wiki", encoding="utf-8").read()
s = s[s.index("=== Октября 3. ==="):s.index("[[Категория")]
s = s.replace("\xa0", " ").replace("&nbsp;", " ")
for a, b in FIXES:
    assert s.count(a) == 1, (a, s.count(a))
    s = s.replace(a, b)
out, letters = [], []
for line in s.split("\n"):
    line = re.sub(r"[ \t]+", " ", line.replace("<br />", "")).strip()
    if not line:
        continue
    m = re.fullmatch(r"=== (.*?) ===", line)
    if m:
        key = next((k for k, v in PARTS.items() if m[1].startswith(v)), None)
        if key:
            out.append({"part": key, "paragraphs": [], "other_blocks": []})
        out[-1]["paragraphs"].append("§ " + m[1])
        continue
    if line.startswith("''") and line.endswith("''"):
        letters.append([out[-1]["part"], len(out[-1]["paragraphs"]) + 1])
    line = line.replace("''", "")
    assert not re.search(r"[{}<>\[\]|=]|&#", line), line
    out[-1]["paragraphs"].append(line)
assert [x["part"] for x in out] == list(PARTS)
json.dump(out, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(letters, open("letters.json", "w"))
print({x["part"]: len(x["paragraphs"]) for x in out}, sum(len(p.split()) for x in out for p in x["paragraphs"]), "words", len(letters), "letter paragraphs")
