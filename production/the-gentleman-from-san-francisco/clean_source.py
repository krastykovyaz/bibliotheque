#!/usr/bin/env python3
"""raw/ilibrary.txt (ilibrary.ru/text/1016, after Бунин, «Стихотворения. Рассказы. Повести», БВЛ, 1973; one paragraph a line, made by extract_raw.py)
-> source_clean.json. The author's footnote translations of foreign phrases are the editors' and are not part of the text. The author does not divide the
story: the six parts and their titles were made for this edition. Only the listed misprints are changed."""
import json, re

FIXES = [("с неистовой злобой, сирена,", "с неистовой злобой сирена,"),
         ("снова вереницы, шуршащих", "снова вереницы шуршащих"),
         ("декольтированных дам, Снова широко", "декольтированных дам, снова широко"),
         ("Íà sonato", "Ha sonato")]
STARTS = [("I", "Господин из Сан-Франциско — имени"), ("II", "В Гибралтаре всех обрадовало"), ("III", "В день отъезда"), ("IV", "А затем он снова стал"),
          ("V", "Не будь в читальне немца"), ("VI", "А на рассвете, когда побелело")]
text = open("raw/ilibrary.txt", encoding="utf-8").read().strip()
for a, b in FIXES:
    assert text.count(a) == 1, (a, text.count(a))
    text = text.replace(a, b)
mixed = [w for w in re.findall(r"[^\W\d_]+", text) if re.search("[A-Za-zÀ-ÿ]", w) and re.search("[а-яА-ЯёЁ]", w)]
assert not mixed, mixed
parts = []
for p in text.split("\n"):
    if len(parts) < len(STARTS) and p.startswith(STARTS[len(parts)][1]):
        parts.append({"part": STARTS[len(parts)][0], "paragraphs": []})
    parts[-1]["paragraphs"].append(p)
assert len(parts) == len(STARTS)
json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print({x["part"]: (len(x["paragraphs"]), sum(len(p.split()) for p in x["paragraphs"])) for x in parts})
