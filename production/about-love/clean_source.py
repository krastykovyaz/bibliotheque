#!/usr/bin/env python3
"""raw/wikisource.wiki (ru.wikisource.org, "О любви (Чехов)", taken there from ilibrary.ru/text/461: PSS in 30 vols, vol. 10) -> source_clean.json.
Compared word for word with raw/ilibrary.html: the same 48 paragraphs, no differences but the way the one ellipsis is typed. No corrections.
The author does not divide the story; the five parts (and their names) are made for this edition."""
import json, re

# first words of the paragraph that opens each part
STARTS = [("I", "На другой день к завтраку"), ("II", "— Я живу в Софьине"), ("III", "Это было неожиданно"), ("IV", "Я был несчастлив"), ("V", "Мы провожали Анну")]

raw = open("raw/wikisource.wiki", encoding="utf-8").read()
body = raw.split('<div class="indent">')[1].split("</div>")[0]
body = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", body)      # wiki links -> their words
assert not re.search(r"\{\{|\[\[|<", body)
parts = []
for p in (re.sub(r"\s+", " ", p).strip() for p in body.split("\n")):
    if not p:
        continue
    if len(parts) < len(STARTS) and p.startswith(STARTS[len(parts)][1]):
        parts.append({"part": STARTS[len(parts)][0], "paragraphs": []})
    parts[-1]["paragraphs"].append(p)
assert len(parts) == len(STARTS) and sum(len(x["paragraphs"]) for x in parts) == 48
json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print([len(x["paragraphs"]) for x in parts])
