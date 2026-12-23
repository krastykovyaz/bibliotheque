#!/usr/bin/env python3
"""raw/wikisource.wiki (ru.wikisource.org "Поцелуй (Чехов)", from FEB: PSS vol. 6, 1976; raw/feb.html compared word for word) -> source_clean.json.
The author does not divide the story; the five parts and their names are made for this edition. Only the listed misprints are changed."""
import json, re

FIXES = [("ве?рхом", "ве́рхом"),                                   # broken stress mark of the wiki page (FEB has it)
         ("по знакомей тропинке", "по знакомой тропинке"),          # scanning error, also in FEB's web copy
         ("это сознание, стало привычным", "это сознание стало привычным")]   # stray comma, also in FEB's web copy
STARTS = [("I", "20-го мая"), ("II", "После чая офицеры пошли"), ("III", "Придя на квартиру"), ("IV", "Через четверть часа бригада"), ("V", "Наступила лагерная жизнь")]

raw = open("raw/wikisource.wiki", encoding="utf-8").read()
body = raw[raw.index("20-го мая"):].replace("&nbsp;", " ")
body = re.sub(r"\[\[Категория:[^\]]*\]\]", "", body)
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
print([len(x["paragraphs"]) for x in parts], sum(len(x["paragraphs"]) for x in parts))
