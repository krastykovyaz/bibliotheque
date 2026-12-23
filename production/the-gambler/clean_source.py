#!/usr/bin/env python3
"""raw/ch1.wiki ... ch17.wiki (ru.wikisource.org, «Игрок (Достоевский)», Глава I-XVII; checked there against Собр. соч. в 10 т., М., 1957) -> source_clean.json.
Compared word for word with raw/az_lib_ru_igrok.html (az.lib.ru, text_0050): see compare_source.py. Editors' footnotes (<ref>), templates, links and wiki italics marks are removed.
The author's chapters are numbered 1-17 and are kept as I-XVII. Fixes (the only ones) are listed in FIXES: (chapter, wrong text, right text); every fix restores a word, none deletes one."""
import json, re

ROM = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII"]
FIXES = [(17, a, b) for a, b in [("сеpебpа", "серебра"), ("вокpуг", "вокруг"), ("игоpной", "игорной"), ("pад", "рад"), ("отпpавился", "отправился"),
                                 ("договаpивайте", "договаривайте"), ("манеpы", "манеры"), ("Швейцаpия", "Швейцария"), ("проигpал", "проиграл"), ("каpмане", "кармане")]]
# the only fixes: in chapter XVII ten words were scanned with a Latin letter p instead of the Cyrillic р (ru.wikisource); az.lib.ru has the right letters


def clean(raw):
    raw = re.sub(r"<ref>.*?</ref>", "", raw, flags=re.S)
    raw = re.sub(r"<references\s*/>", "", raw)
    raw = re.sub(r"\{\{Отексте.*?\n\}\}", "", raw, flags=re.S)
    raw = re.sub(r"\[\[(?:Категория|en|es|fr|de):[^\]]*\]\]", "", raw)
    raw = re.sub(r"(?m)^==.*==\s*$", "", raw)
    raw = re.sub(r"</?div[^>]*>", "", raw)
    raw = re.sub(r"(?m)^-{4,}\s*$", "", raw)      # wiki horizontal rule above the footnotes
    raw = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", raw)
    raw = raw.replace("&nbsp;", " ").replace("''", "")
    m = re.search(r".{0,30}(?:\{\{|\[\[|<|''|\|\}).{0,30}", raw)
    assert not m, m and m.group(0)
    return [p for p in (re.sub(r"\s+", " ", p).strip() for p in raw.split("\n")) if p]


parts = []
for i, r in enumerate(ROM, 1):
    ps = clean(open(f"raw/ch{i}.wiki", encoding="utf-8").read())
    for ch, bad, good in FIXES:
        if ch == i:
            n = sum(p.count(bad) for p in ps); assert n >= 1, (ch, bad, n)
            ps = [p.replace(bad, good) for p in ps]
    parts.append({"part": r, "paragraphs": ps})
json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print([len(x["paragraphs"]) for x in parts], sum(len(p.split()) for x in parts for p in x["paragraphs"]), "words")
