#!/usr/bin/env python3
"""raw/ws_duel.html (ru.wikisource.org, «Дуэль (Чехов)»: Chekhov's Complete Works text, chapters I-XXI) -> source_clean.json.
Compared word for word with raw/lib_ru_duel.txt (lib.ru, 1968 edition, OCR by M. Bychkov; see compare_source.py): lib.ru is a rough OCR full of scan errors, the Wikisource text is clean.
Footnotes (4 translator notes), tables of contents, edit links are removed. Chapter numbers are Chekhov's own I-XXI (the Wikisource heading for X uses a Cyrillic letter; it is written with the Latin X here).
Fix (the only one): «дькон» -> «дьякон» (typo restored, chapter XVI)."""
import html, json, re

s = open("raw/ws_duel.html", encoding="utf-8").read()
a = s.index('<div class="mw-heading mw-heading2"><h2 id="I">')
b = s.index('<h2 id="Примечания">')
chs = re.split(r'<div class="mw-heading mw-heading2"><h2 id="([IVXLХ]+)">', s[a:b])
out = []
for i in range(1, len(chs), 2):
    P = []
    for p in re.findall(r"<p>(.*?)</p>", chs[i + 1], re.S):
        p = re.sub(r"<sup.*?</sup>", "", p, flags=re.S)
        p = html.unescape(re.sub(r"<[^>]+>", "", p)).replace("\xa0", " ")
        p = re.sub(r"\s+", " ", p).strip()
        if p:
            P.append(p)
    out.append({"part": chs[i].replace("Х", "X"), "paragraphs": P})
n = 0
for x in out:
    for k, p in enumerate(x["paragraphs"]):
        if "дькон" in p:
            x["paragraphs"][k] = p.replace("дькон", "дьякон"); n += 1
assert n == 1
json.dump(out, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print([len(x["paragraphs"]) for x in out], sum(len(p.split()) for x in out for p in x["paragraphs"]), "words")
