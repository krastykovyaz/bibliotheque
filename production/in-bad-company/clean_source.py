#!/usr/bin/env python3
"""raw/ws/chNN.wiki (ru.wikisource.org, edition of 1914 in modern spelling) -> source_clean.json. Only the wiki markup is removed, the words
are not touched (stress marks are kept as combining accents; the footnotes are dropped). Run in this folder."""
import json, re

PARTS = "I II III IV V VI VII VIII IX X".split()
out = []
for i, part in enumerate(PARTS, 1):
    t = open(f"raw/ws/ch{i:02}.wiki", encoding="utf-8").read()
    t = t[re.search(r"<div class=['\"]text['\"]>", t).end():]
    t = re.sub(r"<ref>.*?</ref>", "", t, flags=re.S)
    t = re.sub(r"<div style=\"text-align: center;\">'''.*?</div>|<small>.*?</small>|\{\{indent[^}]*\}\}|== Примечания ==|\{\{примечания\}\}|</?div[^>]*>|\[\[Категория[^\n]*", "", t)
    t = t.replace("—{{fsp}}", "— ").replace("{{fsp}}", " ").replace("{{Акут}}", "\u0301").replace("{{Гравис}}", "\u0300").replace("{{нп}}", "\xa0").replace("&nbsp;", "\xa0")
    t = re.sub(r"\{\{(?:lang\|la|razr2)\|([^{}]*)\}\}", r"\1", t).replace("''", "")
    left = re.findall(r"\{\{|\}\}|\[\[|<|==|&\w+;", t)
    assert not left, (part, left)
    ps = [re.sub(r"[ \t\r\n]+", " ", p).strip() for p in re.split(r"\n\s*\n", t) if p.strip()]
    out.append({"part": part, "paragraphs": ps})
    print(part, len(ps))
json.dump(out, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
