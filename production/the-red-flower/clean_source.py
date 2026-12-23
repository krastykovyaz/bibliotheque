#!/usr/bin/env python3
"""source_clean.json from raw/wikisource.wiki (Russian Wikisource, «Красный цветок (Гаршин)», from Moshkov's library). The text is not edited:
only the wiki markup and the two footnotes added by Wikisource's editors are removed. The dedication is kept as a "§ " line."""
import json, re

w = open("raw/wikisource.wiki", encoding="utf-8").read()
ded = re.search(r"\{\{right\|''(.*?)(?:'')?\}\}", w).group(1)
ded = re.sub(r"\[\[[^\]|]*\|([^\]]*)\]\]", r"\1", ded)
body = w[w.index("== I =="):w.index("== Примечания ==")]
body = re.sub(r"<ref>.*?</ref>", "", body, flags=re.S)
parts = []
for name, text in re.findall(r"== (\w+) ==(.*?)(?=^== |\Z)", body, flags=re.S | re.M):
    ps = [l.strip() for l in text.split("\n") if l.strip() and not l.strip().startswith("<")]
    assert not any(c in p for p in ps for c in "[]{}<>"), name
    parts.append({"part": name, "paragraphs": ps})
parts[0]["paragraphs"].insert(0, "§ " + ded)
json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print([(p["part"], len(p["paragraphs"])) for p in parts], sum(len(x.split()) for p in parts for x in p["paragraphs"]), "words")
