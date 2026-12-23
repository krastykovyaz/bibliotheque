#!/usr/bin/env python3
"""raw/wikisource.wiki -> source_clean.json. The words are not edited: only wiki markup and the editors' notes are removed."""
import re, json
w = open("raw/wikisource.wiki", encoding="utf-8").read()
b = w[w.index('<div class="text">') + 18:w.index("</div>", w.index('<div class="text">'))]
b = re.sub(r"\{\{lang\|la\|([^}]*)\}\}", r"\1", b).replace("&nbsp;", "\xa0")
assert not re.search(r"\{\{|\}\}|\[\[|<|''|&\w+;", b)
ps = [p.strip() for p in b.split("\n") if p.strip()]
json.dump([{"part": "I", "paragraphs": ps}], open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for n, p in enumerate(ps, 1): print(n, p[:60])
