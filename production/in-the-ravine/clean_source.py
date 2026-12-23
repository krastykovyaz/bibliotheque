#!/usr/bin/env python3
"""raw/wikisource.wiki (ru.wikisource.org «В овраге (Чехов)», from FEB, Polnoe sobranie sochinenij, t. 10) -> source_clean.json (chapters I-IX, as published).
Compared with raw/az_lib_ru.html (az.lib.ru, the same edition, Nauka 1986) by compare_source.py. Wikisource templates, footnotes and links are removed; nothing else is changed.
Fixes: see FIXES (written to the screen); each one restores or corrects a scanned word and none deletes a real word."""
import json, re

FIXES = [("V", "Цыбукин на допил своего", "Цыбукин не допил своего")]   # scan error of the Wikisource copy; az.lib.ru has «не допил». Replaces one word, deletes none.
ROM = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX"]
raw = open("raw/wikisource.wiki", encoding="utf-8").read()
raw = re.sub(r"<ref[^>]*>.*?</ref>", "", raw, flags=re.S)
body = raw.split("__NOTOC__", 1)[1].split("== Примечания ==")[0]
body = re.sub(r"\{\{tocline.*?\}\}", "", body)
chapters = re.split(r"(?m)^== ([IVX]+) ==\s*$", body)
assert [c for c in chapters[1::2]] == ROM, chapters[1::2]
out = []
for k, txt in zip(chapters[1::2], chapters[2::2]):
    txt = re.sub(r"</?div[^>]*>", "", txt)
    txt = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", txt)
    txt = txt.replace("&nbsp;", " ").replace("''", "")
    txt = txt.replace("\u0301", "")      # two stray combining stress marks («чудна́я», «до́роги»); the letters stay
    m = re.search(r".{0,30}(?:\{\{|\[\[|<|''|\|\}).{0,30}", txt)
    assert not m, m and m.group(0)
    for ch, wrong, right in FIXES:
        if ch == k:
            assert txt.count(wrong) == 1, (k, wrong)
            txt = txt.replace(wrong, right)
    out.append({"part": k, "paragraphs": [p for p in (re.sub(r"\s+", " ", p).strip() for p in txt.split("\n")) if p]})
json.dump(out, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print([len(x["paragraphs"]) for x in out], sum(len(p.split()) for x in out for p in x["paragraphs"]), "words")
