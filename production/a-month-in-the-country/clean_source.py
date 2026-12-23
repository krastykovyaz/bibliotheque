#!/usr/bin/env python3
"""Cleans raw/main.wiki (ru.wikisource, Месяц в деревне) into rows_ru.json: one row per speech or stage direction.
row = {act, kind: 'speech'|'rem', speaker, dir (delivery note), text}. Inline stage directions inside a speech stay in the text in (...)."""
import re, json, unicodedata
t = open("raw/main.wiki", encoding="utf-8").read()
t = t.split("<div class='text'>", 1)[1].split("== Примечания ==", 1)[0]
t = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", t, flags=re.S)
t = re.sub(r"\{\{lang(?:-\w+)?\|[^|}]*\|([^}]*)\}\}", r"\1", t)
t = re.sub(r"\{\{lang-\w+\|([^}]*)\}\}", r"\1", t)
def fix(s):
    s = re.sub(r"\{\{Ремарка\|([^{}]*)\}\}", r"\1", s, flags=re.I)
    s = re.sub(r"\{\{Razr\|([^{}]*)\}\}", r"\1", s)
    s = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", s)
    s = re.sub(r"<[^>]+>", "", s).replace("''", "").replace("\xa0", " ")
    s = unicodedata.normalize("NFC", s.replace("́", ""))
    return re.sub(r"\s+", " ", s).strip()
acts = re.split(r"^== (ДЕЙСТВИЕ \w+) ==\s*$", t, flags=re.M)
cast = fix(acts[0])
rows = []
for k in range(1, len(acts), 2):
    act = (k + 1) // 2
    for blk in re.split(r"\n\s*\n", acts[k + 1]):
        blk = blk.strip()
        if not blk: continue
        m = re.match(r"\{\{Реплика\|([^|}]*)(?:\|([^}]*))?\}\}\s*(.*)", blk, re.S)
        if m:
            rows.append({"act": act, "kind": "speech", "speaker": fix(m.group(1)), "dir": fix(m.group(2) or ""), "text": fix(m.group(3))}); continue
        m = re.match(r"\{\{rem\|(.*?)\}\}\s*$", blk, re.S | re.I)
        if m:
            rows.append({"act": act, "kind": "rem", "speaker": "", "dir": "", "text": fix(m.group(1))}); continue
        m = re.match(r"\{\{Razr\|([^|}]*)\}\}\s*(.*)", blk, re.S)
        if m:
            rows.append({"act": act, "kind": "speech", "speaker": fix(m.group(1)), "dir": "", "text": fix(m.group(2))}); continue
        m = re.match(r"\{?Razr\|([^|}]*)\}\}\.?\s*(.*)", blk, re.S)
        if m:
            rows.append({"act": act, "kind": "speech", "speaker": fix(m.group(1)), "dir": "", "text": fix(m.group(2))}); continue
        m = re.match(r"\{\{Rem\|(.*)\}\}\s*$", blk, re.S | re.I)
        if m:
            rows.append({"act": act, "kind": "rem", "speaker": "", "dir": "", "text": fix(m.group(1))}); continue
        rows.append({"act": act, "kind": "other", "speaker": "", "dir": "", "text": fix(blk)})
json.dump({"cast": cast, "rows": rows}, open("rows_ru.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
from collections import Counter
print(Counter(r["kind"] for r in rows)); print(Counter(r["speaker"] for r in rows if r["kind"]=="speech"))
for a in range(1, 6): print(a, sum(len(r["text"].split()) for r in rows if r["act"] == a))
for r in rows:
    if r["kind"] == "other": print("OTHER", r)
print("{{" , [r["text"][:80] for r in rows if "{{" in r["text"] or "}}" in r["text"] or "|" in r["text"]])
