#!/usr/bin/env python3
"""Ruslan and Ludmila: wikitext (raw/rl.wiki, ru.wikisource, PSS 1977 text, with the 1828 prologue and epilogue) -> blocks.json
(parts I-VI = cantos; each block is one stanza-like group of lines, lines joined with \\n).  Run: python3 clean_src.py"""
import re, json, unicodedata
t = open("raw/rl.wiki", encoding="utf-8").read()
body = t.split("<poem>", 1)[1].split("</poem>", 1)[0]
body = re.sub(r"\{\{poem-title[^\n]*\n", "", body)
body = re.sub(r"<center>.*?</center>\n?", "", body)
body = re.sub(r"\{\{indent\|\d+\|([^}]*)\}\}", r"\1", body)
body = re.sub(r"\{\{poem-section\|\{\{uc\|([^}]*)\}\}\}\}", r"@@\1", body)
body = re.sub(r"''\s*1817—1820\s*''", "", body)
body = re.sub(r"<[^>]+>", "", body).replace("''", "")
body = unicodedata.normalize("NFC", body.replace("́", "")).replace("\xa0", " ")
secs, cur = [], None
for blk in re.split(r"\n\s*\n", body):
    blk = blk.strip("\n")
    if not blk.strip(): continue
    lines = [l.strip() for l in blk.split("\n") if l.strip()]
    if lines[0].startswith("@@"):
        cur = [lines[0][2:], []]; secs.append(cur); lines = lines[1:]
    if lines: cur[1].append("\n".join(lines))
json.dump(secs, open("blocks.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for name, bl in secs:
    print(name, len(bl), "blocks", sum(len(b.split("\n")) for b in bl), "lines", sum(len(b.split()) for b in bl), "words")
