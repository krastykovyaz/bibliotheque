#!/usr/bin/env python3
"""raw/ch1.wiki ... ch19.wiki (ru.wikisource.org, «Дубровский (Пушкин)», chapters I-XIX; the text of the 10-volume Collected Works, ГИХЛ 1959-62, vol. 5, as on rvb.ru)
-> source_clean.json. Compared with raw/lib_ru_dubrovsky.html (lib.ru, older spelling): see compare_source.py.
Wikisource editors' footnotes (<ref>), templates and links are removed; the italic marks are dropped; the signature lines of the two letters ({{right|...}}) are kept
as paragraphs of their own, the song in chapter XIX is one paragraph (its two lines joined by a space).
Volume headings «Том первый» (before chapter I) and «Том второй» (before chapter IX) and the epigraph of chapter IV (Derzhavin) are the first paragraphs of those chapters,
marked "§ " (a heading line). The author numbers the chapters I-XIX straight through both volumes; they are kept as I-XIX.
Fixes: none needed in the Wikisource text so far (see PROGRESS.md for the list from the comparison)."""
import html, json, re

ROM = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII", "XVIII", "XIX"]
HEAD = {1: ["§ Том первый"], 4: ["§ Где стол был яств, там гроб стоит."], 9: ["§ Том второй"]}
FIX = []      # (chapter, wrong, right) applied to the cleaned text


def clean(raw, i):
    raw = raw.split("}}__NOEDITSECTION__", 1)[1]
    raw = re.sub(r"<ref>.*?</ref>", "", raw, flags=re.S)
    raw = re.sub(r"<references\s*/>", "", raw)
    raw = re.sub(r"\[\[Категория:[^\]]*\]\]", "", raw)
    raw = re.sub(r"\[\[pl:[^\]]*\]\]", "", raw)
    raw = re.sub(r"(?m)^==.*==\s*$", "", raw)
    raw = re.sub(r"\{\{эпиграф2\|.*\}\}", "", raw)
    raw = re.sub(r"\{\{right\|(.*?)\}\}", r"\1", raw)
    raw = re.sub(r"</?(?:div|blockquote)[^>]*>", "", raw)
    raw = re.sub(r"</?poem>", "", raw)
    raw = re.sub(r"(?m)^-{4,}\s*$", "", raw)      # wiki horizontal rules
    raw = raw.replace("{{nbhy}}", "-")
    raw = re.sub(r"<br\s*/>", "", raw)
    raw = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", raw)
    raw = raw.replace("''", "").replace("&nbsp;", " ")
    raw = html.unescape(raw)
    m = re.search(r".{0,30}(?:\{\{|\[\[|\]\]|<(?!…)|''|\|\}|&[a-z]+;).{0,30}", raw)
    assert not m, (i, m and m.group(0))
    for ch, a, b in FIX:
        if ch == i:
            assert raw.count(a) == 1, (i, a)
            raw = raw.replace(a, b)
    return [p for p in (re.sub(r"\s+", " ", p).strip() for p in raw.split("\n")) if p]


parts = []
for i, r in enumerate(ROM, 1):
    parts.append({"part": r, "paragraphs": HEAD.get(i, []) + clean(open(f"raw/ch{i}.wiki", encoding="utf-8").read(), i)})
json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print([len(x["paragraphs"]) for x in parts], sum(len(p.split()) for x in parts for p in x["paragraphs"] if not p.startswith("§ ")), "words")
