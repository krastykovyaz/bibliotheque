#!/usr/bin/env python3
"""raw/wikisource.wiki (ru.wikisource.org, "Бедная Лиза (Карамзин)") -> source_clean.json. The text is kept exactly as Wikisource gives it;
only the wiki markup is taken off (italics marks, &nbsp;) and the closing date is left out. The story has no parts: the breaks into I-V
were made for this edition, between paragraphs."""
import json, re

raw = open("raw/wikisource.wiki", encoding="utf-8").read()
body = raw[raw.index("{{h2|Бедная Лиза|caps=1}}") + len("{{h2|Бедная Лиза|caps=1}}"):raw.index("''1792''")]
body = body.replace("&nbsp;", "\xa0").replace("''", "")
P = [re.sub(r"[ \t]+", " ", x).strip() for x in body.split("\n") if x.strip()]
assert not any(re.search(r"\{\{|\[\[|<|&\w+;", p) for p in P)
assert len(P) == 36, len(P)
CUT = {"I": (0, 6), "II": (6, 11), "III": (11, 18), "IV": (18, 27), "V": (27, 36)}
parts = [{"part": k, "paragraphs": P[a:b]} for k, (a, b) in CUT.items()]
json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print([len(x["paragraphs"]) for x in parts], sum(len(p.split()) for p in P), "words")
