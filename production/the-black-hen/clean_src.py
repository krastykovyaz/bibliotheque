#!/usr/bin/env python3
"""raw/wikitext_v2.txt (ru.wikisource.org, «Черная курица, или Подземные жители (Погорельский)/Версия 2», after az.lib.ru; Rosmen, 1999:
the full text) -> raw/clean.json, a list of paragraphs. Only wiki markup is removed (header box, headings, the source line, the closing
date, the '' italics); words and spellings are not changed. The two clucking songs, set one line per paragraph on the page, are each one
paragraph with line breaks. (raw/wikitext.txt is the abridged 1980 text, no longer used.)"""
import json, re
t = open("raw/wikitext_v2.txt", encoding="utf-8").read()
t = t[t.index("Лет сорок тому назад"):t.index("''1829''")].replace("''", "")
P = [re.sub(r"[ \t\xa0\u2000-\u200a\u202f]+", " ", x).strip() for x in t.split("\n")]
P = [x for x in P if x]
i = 0
songs = 0
while i < len(P):
    if P[i].startswith("Кудах, кудах"):
        P[i:i + 4] = ["\n".join(P[i:i + 4])]
        songs += 1
    i += 1
assert songs == 2
assert not any(c in x for x in P for c in "{}<>|=\xad") and not any("[[" in x for x in P), "markup left"
json.dump(P, open("raw/clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(P), "paragraphs,", sum(len(x.split()) for x in P), "words")
