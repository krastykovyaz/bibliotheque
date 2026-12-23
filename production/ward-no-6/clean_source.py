#!/usr/bin/env python3
"""raw/ch1.wiki ... ch19.wiki (ru.wikisource.org, «Палата № 6 (Чехов)», chapters I-XIX; the text of the Complete Works, vol. 8, via FEB) -> source_clean.json.
Compared with az.lib.ru (raw/az_1892_94.html, see compare_source.py): the only differences are ё/е, dash and spacing marks (see PROGRESS.md).
Only the wiki markup and templates are removed; the text is not changed. The author numbers the chapters I-XIX; they are kept."""
import json, re

ROM = "I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI XVII XVIII XIX".split()
FIXES = [(16, "раздражением, — Редкий", "раздражением. — Редкий")]      # (chapter, wrong, right): the only fix: a comma for a full stop in the Wikisource copy (az.lib.ru has the full stop)


def clean(raw, n):
    raw = re.sub(r"<ref[^>]*>.*?</ref>", "", raw, flags=re.S)
    raw = re.sub(r"\{\{Отексте.*?\n\}\}", "", raw, flags=re.S)
    raw = re.sub(r"<references */>", "", raw)
    raw = re.sub(r"(?m)^-{4,}\s*$", "", raw)      # wiki horizontal rules
    raw = re.sub(r"\{\{lang(?:-la)?\|(?:la\|)?([^}|]*)\}\}", r"\1", raw)
    raw = re.sub(r"\[\[Категория:[^\]]*\]\]", "", raw)
    raw = re.sub(r"\[\[[a-z]{2}:[^\]]*\]\]", "", raw)
    raw = re.sub(r"(?m)^==.*==\s*$", "", raw)
    raw = re.sub(r"</?div[^>]*>|</?span[^>]*>", "", raw)
    raw = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", raw)
    raw = raw.replace("&nbsp;", " ").replace("\xa0", " ").replace("''", "")
    for c, a, b in FIXES:
        if c == n:
            assert a in raw, (c, a)
            raw = raw.replace(a, b)
    m = re.search(r".{0,30}(?:\{\{|\[\[|<|\|\}|&\w+;).{0,30}", raw)
    assert not m, (n, m and m.group(0))
    return [p for p in (re.sub(r"\s+", " ", p).strip() for p in raw.split("\n")) if p]


if __name__ == "__main__":
    parts = []
    for i, r in enumerate(ROM, 1):
        ps = clean(open(f"raw/ch{i}.wiki", encoding="utf-8").read(), i)
        parts.append({"part": r, "paragraphs": ps})
        print(r, len(ps), sum(len(p.split()) for p in ps))
    json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("words", sum(len(p.split()) for x in parts for p in x["paragraphs"]))
