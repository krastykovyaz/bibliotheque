#!/usr/bin/env python3
"""raw/wikisource.wiki (ru.wikisource.org, "Человек в футляре (Чехов)", from ilibrary.ru/text/438 after PSS vol. 10, pp. 42-54) -> source_clean.json.
Compared word for word with raw/ilibrary.html: the only differences are ё/е, the ellipsis character and one stray space in the ilibrary copy,
so no text fix is made. Wikisource editors' footnotes and link markup are removed. The author does not divide the story; the five parts are
made for this edition."""
import json, re

STARTS = [("I", "На самом краю"), ("II", "И этот учитель"), ("III", "И он не делал"), ("IV", "На другой день"), ("V", "Дня через три")]

raw = open("raw/wikisource.wiki", encoding="utf-8").read()
body = raw.split('<div class="indent">')[1].split("</div>")[0]
body = re.sub(r"<ref>.*?</ref>", "", body, flags=re.S)
body = body.replace("{{lang|de|kolossalische Skandal}}", "kolossalische Skandal")
body = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", body)
assert not re.search(r"\{\{|\[\[|<|''", body)
# only line breaks and plain spaces are normalised; the non-breaking spaces of the source become ordinary ones
paras = [p for p in (re.sub(r"\s+", " ", p).strip() for p in body.split("\n")) if p]
parts = []
for p in paras:
    if len(parts) < len(STARTS) and p.startswith(STARTS[len(parts)][1]):
        parts.append({"part": STARTS[len(parts)][0], "paragraphs": []})
    parts[-1]["paragraphs"].append(p)
assert len(parts) == len(STARTS) and len(paras) == 93
json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print([len(x["paragraphs"]) for x in parts])
