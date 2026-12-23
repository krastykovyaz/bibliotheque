#!/usr/bin/env python3
"""raw/ilibrary.html (ilibrary.ru/text/1550, from the Collected Works in 9 volumes, 1994; windows-1251) -> source_clean.json.
The author does not divide the story; the three parts (and their names) are made for this edition. Only the listed misprints are changed."""
import html, json, re

FIXES = [("из мамок, дочек", "из мамок, детей, дочек"),           # a word lost in the ilibrary copy (Wikisource has it)
         ("вроде полупоклонов, Чертокуцкий выступал", "вроде полупоклонов. Чертокуцкий выступал")]
# first words of the paragraph that opens each part
STARTS = [("I", "Городок Б."), ("II", "У генерала, полковника"), ("III", "Было уже такое время")]

raw = open("raw/ilibrary.html", "rb").read().decode("cp1251")
body = raw[raw.index('<div class="title">'):raw.index('<div id="tbd">')]
paras = [re.sub(r"[ \t\r\n\xa0]+", " ", html.unescape(re.sub(r"<[^>]+>", "", p))).strip() for p in re.findall(r"<z[^>]*>(.*?)</z>", body, re.S)]
text = "\n".join(p for p in paras if p)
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
print([len(x["paragraphs"]) for x in parts], len(text.split()), "words")
