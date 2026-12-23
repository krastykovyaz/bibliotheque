#!/usr/bin/env python3
"""raw/ws_main.wiki (ru.wikisource.org «Запечатленный ангел (Лесков)», 16 chapters, source az.lib.ru) -> source_clean.json.
Compared word for word with raw/az.html (az.lib.ru, cp1251) in compare_source.py. Wikisource templates and footnotes are removed; the only text changes are listed in FIXES.
Part keys: "1".."16" = the author's chapters. Lines inside a paragraph are joined (Wikisource puts each sentence on its own line)."""
import json, re

def clean(raw):
    raw = re.sub(r"<ref>.*?</ref>", "", raw, flags=re.S)
    raw = re.sub(r"\{\{Отексте.*?\n\}\}", "", raw, flags=re.S)
    raw = re.sub(r"\{\{Отексте.*?\}\}__NOTOC__", "", raw, flags=re.S)
    return raw

FIXES = [("простые нИвари чернорабочие", "простые нивари чернорабочие"),   # fix 1: stray capital inside a word (stress mark left by the scan)
         ("скорее лОхмот старой", "скорее лохмот старой")]                      # fix 2: same

if __name__ == "__main__":
    t = open("raw/ws_main.wiki", encoding="utf-8").read()
    t = t.split("== Примечания ==")[0]
    t = re.sub(r"<ref[^>]*>.*?</ref>", "", t, flags=re.S)
    t = re.sub(r"\{\{Отексте.*?\}\}__NOTOC__", "", t, flags=re.S)
    t = re.sub(r"\{\{нет источника\}\}", "", t)
    t = re.sub(r"</?div[^>]*>", "", t)
    t = t.replace("&nbsp;", " ").replace("''", "")
    chunks = re.split(r"(?m)^==\s*(\d+)\s*==\s*$", t)
    parts = []
    for i in range(1, len(chunks), 2):
        key, body = chunks[i], chunks[i + 1]
        paras = []
        for blk in re.split(r"\n\s*\n", body):
            p = re.sub(r"\s+", " ", blk.replace("\n", " ")).strip()
            if p: paras.append(p)
        parts.append({"part": key, "paragraphs": paras})
    bad = [p for x in parts for p in x["paragraphs"] if re.search(r"[{}\[\]<>|]", p)]
    assert not bad, bad[:3]
    for a, b in FIXES:
        hit = [(x, n) for x in parts for n, p in enumerate(x["paragraphs"]) if a in p]
        assert len(hit) == 1, a
        hit[0][0]["paragraphs"][hit[0][1]] = hit[0][0]["paragraphs"][hit[0][1]].replace(a, b)
    json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print([len(x["paragraphs"]) for x in parts], sum(len(p.split()) for x in parts for p in x["paragraphs"]), "words")
