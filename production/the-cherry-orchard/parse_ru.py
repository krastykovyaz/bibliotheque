#!/usr/bin/env python3
"""Parses raw/ru_*.wiki (ru.wikisource, Вишнёвый сад) into ru_items.json: per act a list of blocks
{kind: 'S'|'C'|'D', speaker, lead, text}. S = a speech (label), C = an unlabelled continuation paragraph of the previous speech, D = a stand-alone stage direction.
Inline {{ремарка|..}} become '(..)'. Footnote refs and language templates are stripped. Words are not changed."""
import re, json, unicodedata
ACTS = ["первое", "второе", "третье", "четвёртое"]
def fix(s):
    s = re.sub(r"<ref[^>]*>.*?</ref>", "", s, flags=re.S)
    s = re.sub(r"\{\{lang(?:-\w+)?\|(?:[a-z]+\|)?([^{}]*)\}\}", r"\1", s)
    s = re.sub(r"\{\{[Рр]емарка\|([^{}]*)\}\}", r"(\1)", s)
    s = re.sub(r"\{\{razr\|([^{}]*)\}\}", r"\1", s, flags=re.I)
    s = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", s)
    s = s.replace("&agrave;", "à").replace("''", "").replace("&nbsp;", " ").replace("\xa0", " ").replace("\u0301", "")
    s = unicodedata.normalize("NFC", s)
    return re.sub(r"\s+", " ", s).strip()
out = []
for a in ACTS:
    t = open(f"raw/ru_{a}.wiki", encoding="utf-8").read()
    t = t.split("== Действие %s ==" % a, 1)[1]
    t = re.split(r"\{\{примечания\}\}|\[\[Категория|== Примечания ==", t)[0]
    blocks = []
    for blk in re.split(r"\n\s*\n", t):
        blk = blk.strip()
        if not blk:
            continue
        m = re.match(r"\{\{Реплика\|([^|}]*)(?:\|([^}]*))?\}\}\s*(.*)", blk, re.S)
        if m:
            blocks.append({"kind": "S", "speaker": fix(m.group(1)), "lead": fix(m.group(2) or ""), "text": fix(m.group(3))}); continue
        m = re.match(r"\{\{rem2?\|(.*)\}\}\s*$", blk, re.S)
        if m:
            blocks.append({"kind": "D", "speaker": "", "lead": "", "text": fix(m.group(1))}); continue
        if blk.startswith("За дверью сдержанный смех"):
            blocks.append({"kind": "D", "speaker": "", "lead": "", "text": fix(blk)}); continue   # an unwrapped stage direction in the source
        blocks.append({"kind": "C", "speaker": "", "lead": "", "text": fix(blk)})
    out.append(blocks)
json.dump(out, open("ru_items.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
import collections
for i, b in enumerate(out, 1):
    print(i, collections.Counter(x["kind"] for x in b), sum(len(x["text"].split()) for x in b))
for b in out:
    for x in b:
        if "{" in x["text"] or "|" in x["text"] or "<" in x["text"]: print("ODD", x)
print([x["text"][:60] for b in out for x in b if x["kind"]=="C"][:60])
