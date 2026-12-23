#!/usr/bin/env python3
"""raw/wikisource.wiki (ru.wikisource.org, "Пещера (Замятин)", taken from az.lib.ru) -> source_clean.json.
The author does not divide the story; the five parts (and their names) are made for this edition. Only the listed misprints are changed."""
import json, re

FIXES = [("всей это вселенной", "всей этой вселенной"), ("тукался в погодок", "тукался в потолок"), ("причесалась постарому", "причесалась по-старому"),
         ("обледенелей ступеньке", "обледенелой ступеньке"), ("ты же знаешь. Маша:", "ты же знаешь, Маша:"), ("возле огня -на корточках", "возле огня — на корточках"),
         ("дай мне -…", "дай мне —…")]
# first words of the paragraph that opens each part
STARTS = [("I", "Ледники, мамонты"), ("II", "Пещерный бог затихал"), ("III", "Двадцать девятое. С утра"), ("IV", "Сумерки."), ("V", "В пещере еще темно")]

raw = open("raw/wikisource.wiki", encoding="utf-8").read()
body = raw.split("=== Пещера ===")[1]
body = re.sub(r"\{\{[^{}]*\}\}|\[\[Категория:[^\]]*\]\]|<[^>]+>", "", body)
paras = [re.sub(r"\s+", " ", p).strip() for p in body.split("\n")]          # (also the no-break and thin spaces of the wiki page)
paras = [p for p in paras if p and not re.fullmatch(r"\d{4}\.?", p)]
text = "\n".join(paras)
for a, b in FIXES:
    assert text.count(a) == 1, (a, text.count(a))
    text = text.replace(a, b)
n = text.count("«")                                      # the quotation marks and ellipses of the page are kept as they are
assert '"' not in text and "--" not in text
print("quotations:", n)
parts = []
for p in text.split("\n"):
    if len(parts) < len(STARTS) and p.startswith(STARTS[len(parts)][1]):
        parts.append({"part": STARTS[len(parts)][0], "paragraphs": []})
    parts[-1]["paragraphs"].append(p)
assert len(parts) == len(STARTS)
json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
