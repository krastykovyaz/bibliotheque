#!/usr/bin/env python3
"""raw/wikisource.wiki (ru.wikisource.org, "Студент (Чехов)", from FEB: PSS vol. 8, pp. 306-309) -> source_clean.json.
Compared word for word with ilibrary.ru/text/979: the one real difference is the misprint listed below. The author does not divide the story;
the four parts (and their names) are made for this edition."""
import json, re

FIXES = [("тот час же запел петух", "тотчас же запел петух")]
# first words of the paragraph that opens each part
STARTS = [("I", "Погода вначале"), ("II", "Огороды назывались"), ("III", "Он посмотрел кругом"), ("IV", "Работники возвращались")]

raw = open("raw/wikisource.wiki", encoding="utf-8").read()
body = raw.split('<div class="text">')[1].split("</div>")[0]
assert not re.search(r"\{\{|\[\[|<", body)
text = "\n".join(p for p in (re.sub(r"\s+", " ", p).strip() for p in body.split("\n")) if p)
for a, b in FIXES:
    assert text.count(a) == 1, (a, text.count(a))
    text = text.replace(a, b)
parts = []
for p in text.split("\n"):
    if len(parts) < len(STARTS) and p.startswith(STARTS[len(parts)][1]):
        parts.append({"part": STARTS[len(parts)][0], "paragraphs": []})
    parts[-1]["paragraphs"].append(p)
assert len(parts) == len(STARTS)
json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print([len(x["paragraphs"]) for x in parts])
