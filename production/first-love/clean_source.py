#!/usr/bin/env python3
"""raw/ch1.wiki ... ch22.wiki (ru.wikisource.org, «Первая любовь (Тургенев)», chapters I-XXII; the text of ilibrary.ru) -> source_clean.json.
Compared word for word with raw/az_lib_ru_first_love.html (az.lib.ru, windows-1251) by compare_source.py.
Wikisource editors' footnotes (the translations of the French phrases), templates, links and italic marks are removed; the dedication
«Посвящено П. В. Анненкову» is the first paragraph of part I, marked "§ " (a heading line). The author's 22 numbered chapters are kept as I-XXII.
Fixes: see FIXES below (obvious scan/typesetting errors only; each is listed in PROGRESS.md)."""
import json, re

ROM = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII", "XVIII", "XIX", "XX", "XXI", "XXII"]
DEDICATION = "Посвящено П. В. Анненкову"
FIXES = [      # (part, wrong, right): the obvious scan errors of the Wikisource copy (the other copy, az.lib.ru, has the right word in every case)
    ("I", "Тем лучше… Рассказывайте,", "Тем лучше… Рассказывайте."),
    ("I", "ветх, в мал, и низок", "ветх, и мал, и низок"),
    ("XVII", "начал караулить. ,", "начал караулить."),
    ("XII", "Взберусь, бывала, на", "Взберусь, бывало, на"),
    ("XII", "да не смотрите не меня так", "да не смотрите на меня так"),
    ("XIII", "чтобы меня утешит,", "чтобы меня утешить,"),
    ("XV", "Впрочем, это поездка оказалась", "Впрочем, эта поездка оказалась"),
    ("XXI", "до конца, довернул за угол", "до конца, повернул за угол"),
    ("XXII", "— в только с последней искрой", "— и только с последней искрой"),
]


def clean(raw):
    raw = re.sub(r"\{\{Отексте.*?\n\}\}", "", raw, flags=re.S)
    raw = re.sub(r"<ref>.*?</ref>", "", raw, flags=re.S)
    raw = re.sub(r"<references\s*/>", "", raw)
    raw = re.sub(r"\{\{right\|[^}]*\}\}", "", raw)
    raw = re.sub(r"\[\[Категория:[^\]]*\]\]", "", raw)
    # the two verse lines Maidanov declaims run on into the next line of prose (as in az.lib.ru): one paragraph
    raw = re.sub(r"<poem>\n(.*?)\n</poem>\n</div>\n\n", lambda m: re.sub(r"\s*\n\s*", " ", m.group(1)) + " ", raw, flags=re.S)
    raw = re.sub(r"</?div[^>]*>", "", raw)
    raw = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", raw)
    raw = re.sub(r"(?m)^-{4,}\s*$", "", raw)
    raw = re.sub(r"(?m)^=+[^=\n]*=+\s*$", "", raw)      # chapter heading lines of the wiki page ("== II ==", "== Примечания ==")
    raw = raw.replace("&nbsp;", " ").replace("''", "").replace("́", "")
    m = re.search(r".{0,30}(?:\{\{|\[\[|<|\|\}).{0,30}", raw)
    assert not m, m and m.group(0)
    raw = re.sub(r"(?m)^:\s*", "", raw)          # the wiki indent mark of the two lines of verse in chapter XXII
    return [p for p in (re.sub(r"\s+", " ", p).strip() for p in raw.split("\n")) if p]


parts = []
for i, r in enumerate(ROM, 1):
    ps = clean(open(f"raw/ch{i}.wiki", encoding="utf-8").read())
    for part, a, b in FIXES:
        if part == r:
            assert sum(p.count(a) for p in ps) == 1, a
            ps = [p.replace(a, b) for p in ps]
    parts.append({"part": r, "paragraphs": ([f"§ {DEDICATION}"] if i == 1 else []) + ps})
json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print([len(x["paragraphs"]) for x in parts], sum(len(p.split()) for x in parts for p in x["paragraphs"]), "words")
