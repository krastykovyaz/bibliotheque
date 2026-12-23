#!/usr/bin/env python3
"""raw/ch1.wiki ... ch13.wiki (ru.wikisource.org, «Гранатовый браслет (Куприн)», chapters 1-13; the text of lib.ru after "А.И.Куприн. Избранные сочинения",
М., 1985) -> source_clean.json. Compared with raw/lib_ru_garnet.txt (see compare_source.py): the only differences are ё/е, spaces and a few dash/ellipsis marks.
Wikisource editors' footnotes, templates and links are removed; each poem (the three verse pieces) is one paragraph, its lines joined by a space.
The epigraph (Beethoven, as given in lib.ru; its scan errors «ор.», «N», «Appassionatu» are corrected) is the first paragraph of part I, marked "§ " (a heading line).
Fixes (the only ones): the stray combining stress mark in «стаившихся» is removed; the epigraph scan errors are corrected.
The author numbers the chapters 1-13; they are kept as I-XIII."""
import json, re

ROM = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII"]
EPIGRAPH = "L. van Beethoven. 2 Son. (op. 2, No. 2). Largo Appassionato"


def clean(raw):
    raw = re.sub(r"<ref>.*?</ref>", "", raw, flags=re.S)
    raw = re.sub(r"\{\{Отексте.*?\n\}\}", "", raw, flags=re.S)
    raw = re.sub(r"\{\{примечания\}\}", "", raw)
    raw = re.sub(r"\[\[Категория:[^\]]*\]\]", "", raw)
    raw = re.sub(r"\{\{poemx1\|\|\n(.*?)\n\|\}\}", lambda m: re.sub(r"\s*\n\s*", " ", m.group(1)), raw, flags=re.S)
    raw = re.sub(r"</?div[^>]*>", "", raw)
    raw = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", raw)
    raw = re.sub(r"(?m)^-{4,}\s*$", "", raw)      # wiki horizontal rules
    raw = raw.replace("&nbsp;", " ").replace("''", "")      # wiki italics of the letters are dropped
    m = re.search(r".{0,30}(?:\{\{|\[\[|<|''|\|\}).{0,30}", raw)
    assert not m, m and m.group(0)
    raw = raw.replace("\u0301", "")      # fix 1: a stray stress mark in «стаи́вшихся» (chapter 1)
    return [p for p in (re.sub(r"\s+", " ", p).strip() for p in raw.split("\n")) if p]


parts = []
for i, r in enumerate(ROM, 1):
    parts.append({"part": r, "paragraphs": ([f"§ {EPIGRAPH}"] if i == 1 else []) + clean(open(f"raw/ch{i}.wiki", encoding="utf-8").read())})
json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print([len(x["paragraphs"]) for x in parts], sum(len(p.split()) for x in parts for p in x["paragraphs"]), "words")
