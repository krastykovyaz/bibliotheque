#!/usr/bin/env python3
"""Cleans raw/islanders.wiki (ru.wikisource, after Izbrannye proizvedeniya, 1990) into chapters -> paragraphs: chapters_ru.json"""
import re, json, unicodedata
t = open("raw/islanders.wiki", encoding="utf-8").read()
body = t[t.index("=== 1. ИНОРОДНОЕ"):]
body = body.split("''1917''")[0]
body = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", body, flags=re.S)
body = re.sub(r"<br\s*/?>", " ", body)
body = re.sub(r"\{\{\*\*\*\}\}", "\n@@BREAK@@\n", body)
body = re.sub(r"\{\{lang[^|}]*\|[^|}]*\|([^}]*)\}\}", r"\1", body)
body = re.sub(r"\{\{[^}]*\}\}", "", body)
body = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", body)
body = re.sub(r"<[^>]+>", "", body).replace("''", "")
body = unicodedata.normalize("NFC", body.replace("̀", "").replace("́", "")).replace("\xa0", " ")
chapters = []
for line in body.split("\n"):
    line = re.sub(r"\s+", " ", line).strip()
    if not line: continue
    m = re.match(r"=== (\d+)\. (.*) ===$", line)
    if m: chapters.append({"n": int(m.group(1)), "title": m.group(2), "paras": []}); continue
    if line == "@@BREAK@@": chapters[-1]["paras"].append("* * *"); continue
    chapters[-1]["paras"].append(line)
json.dump(chapters, open("chapters_ru.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for c in chapters: print(c["n"], c["title"], len(c["paras"]), sum(len(p.split()) for p in c["paras"]))
print(sum(len(p.split()) for c in chapters for p in c["paras"]))
