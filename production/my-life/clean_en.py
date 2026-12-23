#!/usr/bin/env python3
"""raw/enws.wiki (en.wikisource.org, 'My Life and other Stories/My Life', Koteliansky & Cannan, 1920) -> raw/en_parts.json (chapters I-XX, paragraphs, raw OCR text before the fixes of fix_en.py)."""
import json, re
raw = open("raw/enws.wiki", encoding="utf-8").read()
raw = raw[raw.index("__NOTOC__") + 9:raw.index("[[Category:")]
raw = re.sub(r"\{\{TextQuality[^}]*\}\}", "", raw)
raw = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", raw)
raw = raw.replace("''", "")
parts = re.split(r"(?m)^==([IVX]+)==\s*$", "==I==\n" + raw.replace("''THE STORY OF A PROVINCIAL''", ""))
out = []
for k, body in zip(parts[1::2], parts[2::2]):
    paras = [re.sub(r"\s+", " ", p).strip() for p in re.split(r"\n\s*\n", body)]
    out.append({"part": k, "paragraphs": [p for p in paras if p]})
json.dump(out, open("raw/en_parts.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
ru = json.load(open("raw/ru_parts.json"))
for a, b in zip(out, ru):
    print(a["part"], b["part"], "EN paras", len(a["paragraphs"]), "RU paras", len(b["paragraphs"]), "EN words", sum(len(p.split()) for p in a["paragraphs"]), "RU", sum(len(p.split()) for p in b["paragraphs"]))
