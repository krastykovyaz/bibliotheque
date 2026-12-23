#!/usr/bin/env python3
"""raw/wikisource.wiki -> source_clean.json. The words are not edited: only wiki markup and Wikisource's own notes are removed. The epigraph is kept as a "§ " line."""
import re, json
w = open("raw/wikisource.wiki", encoding="utf-8").read()
ep = re.search(r"\{\{эпиграф2\|''(.*?)''\{\{Примечание ВТ", w).group(1)
b = w[w.index("Вечерние сумерки"):w.index("{{примечания ВТ}}")]
b = re.sub(r"\{\{Примечание ВТ\|.*?\}\}(?=&nbsp;|\n| )", "", b)
b = b.replace("&nbsp;", "\xa0")
assert not re.search(r"\{\{|\}\}|\[\[|<|''|&\w+;", b)
ps = ["§ " + ep] + [p.strip() for p in b.split("\n") if p.strip()]
json.dump([{"part": "I", "paragraphs": ps}], open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for n, p in enumerate(ps): print(n, p[:60])
