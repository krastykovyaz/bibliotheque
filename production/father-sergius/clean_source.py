#!/usr/bin/env python3
"""raw/wikisource_sergius.wiki (ru.wikisource.org «Отец Сергий (Толстой)», the text of Собрание сочинений в 22 т., т. 12, М., 1978-85; first printed 1911 in
«Посмертные художественные произведения Л. Н. Толстого») -> source_clean.json, the 8 chapters I-VIII as published.
Compared word for word with raw/az_lib_ru_sergius.html (az.lib.ru, copy of the Magister library): see compare_source.py.
Removed: wiki templates, footnotes (<ref>), links, categories. The French phrases ({{lang|fr|...}}) are kept as the author wrote them.
The line of dashes that separates the sections inside a chapter is kept as a section marker "§ ⁂" (as in other books of the shelf).
Fixes: see FIXES (the only changes made to the text)."""
import json, re

ROM = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII"]
FIXES = [("III", "в чем: бы то", "в чем бы то"),          # stray colon (az.lib.ru: «в чем бы то ни было»)
         ("III", "не видеть их, но замечать", "не видеть их, не замечать"),   # «но» is a scan error; az.lib.ru and the sense: «не замечать»
         ("V", "опустился ни колена", "опустился на колена"),
         ("V", "сыне божки", "сыне божий"),
         ("VII", "Жуки летали а хлопались", "Жуки летали, хлопались"),
         ("VIII", "Cela dit être", "Cela doit être")]   # plus the merge of one broken paragraph in V (below)


def clean(raw):
    raw = re.sub(r"<ref>.*?</ref>", "", raw, flags=re.S)
    raw = re.sub(r"\{\{lang\|fr\|(.*?)\}\}", r"\1", raw, flags=re.S)
    raw = re.sub(r"<div style=\"text-align: center;\">[—\s]*</div>", "\n§ ⁂\n", raw)
    raw = re.sub(r"\{\{примечания\}\}", "", raw)
    raw = re.sub(r"\[\[Категория:[^\]]*\]\]|\[\[\w\w:[^\]]*\]\]", "", raw)
    raw = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", raw)
    raw = raw.replace("&nbsp;", " ").replace("'''", "").replace("''", "")
    m = re.search(r".{0,30}(?:\{\{|\[\[|<|\|\}).{0,30}", raw)
    assert not m, m and m.group(0)
    return [p for p in (re.sub(r"\s+", " ", p).strip() for p in raw.split("\n")) if p]


text = open("raw/wikisource_sergius.wiki", encoding="utf-8").read()
text = text.split("</div>{{Главы2|8}}", 1)[1].split("== Примечания ==")[0]
chunks = re.split(r"(?m)^=== ([IVX]+) ===\s*$", text)
assert chunks[1::2] == ROM, chunks[1::2]
parts = []
for r, body in zip(ROM, chunks[2::2]):
    ps = clean(body)
    for ch, old, new in FIXES:
        if ch == r:
            ps = [p.replace(old, new) for p in ps]
    if r == "V":      # fix 7: the wiki text breaks the sentence «…тот отец, который / накладывал одну руку…» into two paragraphs (az.lib.ru has one)
        k = next(i for i, p in enumerate(ps) if p.endswith("тот отец, который"))
        ps[k:k + 2] = [ps[k] + " " + ps[k + 1]]
    parts.append({"part": r, "paragraphs": ps})
json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print([len(x["paragraphs"]) for x in parts], sum(len(p.split()) for x in parts for p in x["paragraphs"] if not p.startswith("§ ")), "words")
