#!/usr/bin/env python3
"""raw/ilibrary_p1..5.html (ilibrary.ru/text/4207, after the Collected Works in 15 volumes, vol. 14, Leningrad: Nauka, 1995) -> source_clean.json.
Compared word for word with ru.wikisource.org (raw/wikisource.wiki); only the three obvious copying errors below are corrected."""
import html, json, re

FIXES = [("в пошлом ноябре", "в прошлом ноябре"),
         ("родная сила, света, того же", "родная сила света, того же"),
         ("найти что-то чтоб помочь маме", "найти что-то, чтоб помочь маме")]
parts, seen = [], [0] * len(FIXES)
for i in range(1, 6):
    t = open(f"raw/ilibrary_p{i}.html", "rb").read().decode("cp1251")
    seg = t[t.find("<h2>"):t.find('<iframe id="tocFrame"')]
    ps = []
    for p in re.findall(r"<z>(.*?)</z>", seg, re.S):
        p = re.sub(r"\s+", " ", html.unescape(re.sub(r"</?[oi]>", "", p))).strip()
        assert "<" not in p, p[:80]
        for k, (a, b) in enumerate(FIXES):
            seen[k] += p.count(a)
            p = p.replace(a, b)
        ps.append(p)
    parts.append({"part": re.findall(r"<h2>(.*?)</h2>", seg)[0], "paragraphs": ps})
assert [x["part"] for x in parts] == ["I", "II", "III", "IV", "V"] and seen == [1, 1, 1], seen
json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print([len(x["paragraphs"]) for x in parts], sum(len(p.split()) for x in parts for p in x["paragraphs"]))
