#!/usr/bin/env python3
"""raw/ilibrary_p1.html (https://ilibrary.ru/text/494/p.1/index.html; M. Gorky, BVL edition, 1975) -> source_clean.json.
The author does not number or name any parts (there is only one blank-line break, between what are here parts I and II); the five parts and
their names are made for this edition. Only the listed scanning errors are changed, each checked against the Russian Wikisource copy."""
import html, json, re

FIXES = [("какне-то особые слова", "какие-то особые слова"), ("друг друга, и— вот она", "друг друга, и — вот она")]
# first words of the paragraph that opens each part
STARTS = [("I", "Нас было двадцать шесть"), ("II", "Но, кроме песен"), ("III", "Кроме крендельной"), ("IV", "Прошло с месяц"), ("V", "— Братцы! Сегодня срок")]

s = open("raw/ilibrary_p1.html", "rb").read().decode("cp1251")
s = s[s.find('<div id="text"'):s.find("<iframe id=\"noteFrame\"")]
paras = []
for m in re.finditer(r"<z[^>]*>(.*?)</z>", s, re.S):
    t = " ".join(html.unescape(re.sub(r"<[^>]+>", "", m.group(1)).replace("&#151;", "—")).split())
    if t:
        paras.append(t)
done = {a: 0 for a, _ in FIXES}
parts = []
for t in paras:
    for a, b in FIXES:
        if a in t:
            t = t.replace(a, b); done[a] += 1
    if len(parts) < len(STARTS) and t.startswith(STARTS[len(parts)][1]):
        parts.append({"part": STARTS[len(parts)][0], "paragraphs": []})
    parts[-1]["paragraphs"].append(t)
assert all(v == 1 for v in done.values()), done
assert len(parts) == len(STARTS)
json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print([len(x["paragraphs"]) for x in parts], sum(len(p.split()) for p in paras), "tokens")
