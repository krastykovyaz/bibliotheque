#!/usr/bin/env python3
"""raw/wikisource.wiki (ru.wikisource.org, "Крыжовник (Чехов)", from ilibrary.ru/text/460: PSS vol. 10) -> source_clean.json.
Compared word for word with the ilibrary.ru copy: the only differences are the letter ё. The editor's footnotes of Wikisource are left out.
The author does not divide the story: the five parts (and their names) are made for this edition."""
import json, re

FIXES = [("b) людская, с) огород", "b) людская, c) огород")]     # a Cyrillic "с" in the list a), b), c), d)
STARTS = [("I", "Ещё с раннего утра"), ("II", "— Нас два брата"), ("III", "В прошлом году"), ("IV", "Было жёстко и кисло"), ("V", "Потом все трое")]

raw = open("raw/wikisource.wiki", encoding="utf-8").read()
body = raw.split('<div class="indent">')[1].split("</div>")[0]
body = re.sub(r"<ref>.*?</ref>", "", body, flags=re.S).replace("&nbsp;", "\xa0")
assert not re.search(r"\{\{|\[\[|<|''|&\w+;", body)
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
for x in parts:
    for n, p in enumerate(x["paragraphs"], 1):
        print(x["part"], n, len(p.split()), p[:60])
