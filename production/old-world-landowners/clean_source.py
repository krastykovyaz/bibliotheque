#!/usr/bin/env python3
"""raw/ilibrary_p2.txt (ilibrary.ru/text/1070/p.2, «Миргород», one paragraph a block) -> source_clean.json. The story has no chapters: the five
parts are this edition's. FIXES are the two obvious scanning errors, checked against ru.wikisource (raw/wikisource.wiki)."""
import json

FIXES = [("не были даже обиты матернею", "не были даже обиты материею"), ("кто-нибудь б то время", "кто-нибудь в то время")]
STARTS = {"I": "Я очень люблю скромную жизнь", "II": "Афанасий Иванович очень мало занимался", "III": "Но интереснее всего казались",
          "IV": "Добрые старички!", "V": "Пять лет прошло"}

s = open("raw/ilibrary_p2.txt", encoding="utf-8").read()
for a, b in FIXES:
    assert s.count(a) == 1, (a, s.count(a))
    s = s.replace(a, b)
out = []
for p in s.split("\n\n"):
    key = next((k for k, v in STARTS.items() if p.startswith(v)), None)
    if key:
        out.append({"part": key, "paragraphs": [], "other_blocks": []})
    out[-1]["paragraphs"].append(p.strip())
assert [x["part"] for x in out] == list(STARTS)
json.dump(out, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print({x["part"]: len(x["paragraphs"]) for x in out}, sum(len(p.split()) for x in out for p in x["paragraphs"]), "words")
