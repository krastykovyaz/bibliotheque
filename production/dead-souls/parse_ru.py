#!/usr/bin/env python3
"""raw/ws/*.html (ru.wikisource.org, "Мёртвые души (Гоголь)", Том I гл. I-XI, Том II гл. I-IV and «Одна из последних глав», fetched 2026-12-22)
-> raw/ru_paras.json {chapter: [paragraphs]}, raw/ru_notes.json (Wikisource editorial footnotes of vol. 2). Only mechanical changes: tags removed, footnote marks removed,
nbsp -> space, whitespace joined. Chapter keys: "I".."XI" (Volume One), "2.I".."2.IV", "2.V" (the last surviving chapter of Volume Two)."""
import html, json, re
KEYS = [(f"I.{r}", f"raw/ws/v1_{r}.html") for r in "I II III IV V VI VII VIII IX X XI".split()]
KEYS = [(k.split(".")[1], f) for k, f in KEYS] + [("2." + r, f"raw/ws/v2_{r}.html") for r in "I II III IV".split()] + [("2.V", "raw/ws/v2_last.html")]
paras, notes = {}, {}
for key, f in KEYS:
    s = open(f, encoding="utf-8").read()
    i = s.index('mw-content-ltr mw-parser-output'); j = s.index("NewPP")
    b = s[i:j]
    b = b[b.index("header&#95;notes"):]
    nt = []
    m = re.search(r'<ol class="references">(.*)', b, flags=re.S)
    if m:
        for li in re.findall(r"<li id=\"cite&#95;note-\d+\">(.*?)</li>", m.group(1), flags=re.S):
            t = re.sub(r"<span class=\"mw-cite-backlink\">.*?</span>", "", li, flags=re.S)
            t = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\xa0", " ")
            nt.append(re.sub(r"\s+", " ", t).strip())
    ps = []
    for m in re.finditer(r"<p>(.*?)</p>", b, flags=re.S):
        t = re.sub(r"<sup[^>]*class=\"reference\".*?</sup>", "", m.group(1), flags=re.S)
        t = re.sub(r"<br\s*/?>", " ", t)
        t = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\xa0", " ")
        t = re.sub(r"\s+", " ", t).strip()
        if t: ps.append(t)
    paras[key] = ps; notes[key] = nt
json.dump(paras, open("raw/ru_paras.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(notes, open("raw/ru_notes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print({k: len(v) for k, v in paras.items()}, sum(len(p.split()) for v in paras.values() for p in v), "words")
