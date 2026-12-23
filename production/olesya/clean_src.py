#!/usr/bin/env python3
"""Cleans raw/<chapter>.wiki (ru.wikisource, Kuprin PSS 1912 vol. 5) into chapters_ru.json: {chapter: [paragraphs]}."""
import re, json, unicodedata
CH = "I II III IV V VI VII VIII IX X XI XII XIII XIV".split()
out = {}
for c in CH:
    t = open(f"raw/{c}.wiki", encoding="utf-8").read()
    body = t.split("<div class='text'>", 1)[1]
    body = body.split("{{PD-old", 1)[0]
    body = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", body, flags=re.S)
    body = re.sub(r'<div style="text-align: center;">.*?</div>', "", body, flags=re.S)
    body = re.sub(r"\{\{fsp\}\}", " ", body)
    body = re.sub(r"\{\{razr\|([^}]*)\}\}", r"\1", body)
    body = re.sub(r"\{\{[^}]*\}\}", "", body)
    body = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", body)
    body = re.sub(r"<[^>]+>", "", body).replace("'''", "").replace("''", "")
    body = unicodedata.normalize("NFC", body.replace("̀", "").replace("́", "")).replace("\xa0", " ")
    ps = [re.sub(r"\s+", " ", p).strip() for p in re.split(r"\n+", body)]
    ps = [p for p in ps if p and p != "—"]
    ps = [re.sub(r"^—\s*", "— ", p) for p in ps]
    out[c] = ps
    print(c, len(ps), sum(len(p.split()) for p in ps))
json.dump(out, open("chapters_ru.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(sum(len(p.split()) for v in out.values() for p in v))
