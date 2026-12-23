#!/usr/bin/env python3
"""raw/ws_1.wiki ... ws_9.wiki (ru.wikisource.org «Семейное счастие (Толстой)», Part I ch. I-V, Part II ch. VI-IX; the text of
Л. Н. Толстой, Собрание сочинений в 22 т., М., 1979, т. 3; first printed in «Русский вестник», 1859, Nos. 7-8) -> source_clean.json.
The two parts are kept: the units are the nine chapters under the keys "1.I" ... "1.V", "2.VI" ... "2.IX" (the published numbering runs on from I to IX).
The text is compared word for word with az.lib.ru (raw/az39.html, see compare_source.py).
Removed: Wikisource templates, the editors' footnotes (the French phrases themselves stay in the text), wiki markup.
The two verse lines of Lermontov in chapter VII (two <div> lines) are joined into one paragraph of two lines, the lines kept in one string.
Fixes: see FIXES below (only obvious scan/typing errors; every one restores a word, none deletes one)."""
import json, re, sys

KEYS = ["1.I", "1.II", "1.III", "1.IV", "1.V", "2.VI", "2.VII", "2.VIII", "2.IX"]
FIXES = [      # (chapter key, wrong, right): each restores the word the author wrote (checked against az.lib.ru)
    ("1.III", "что никто его ни видит", "что никто его не видит"),
    ("1.III", "это смещение уже", "это смущение уже"),
    ("1.III", "своими аленькими шажками", "своими маленькими шажками"),
    ("1.IV", "глубокое я трогательное", "глубокое и трогательное"),
    ("1.V", "венчать, Ката и его мать", "венчать, Катя и его мать"),
    ("2.VI", "лучшее я приятное", "лучшее и приятное"),
    ("2.VI", "де находившее", "не находившее"),
    ("2.VII", "приедем долой", "приедем домой"),
    ("2.VII", "в ею взгляде", "в его взгляде"),
    ("2.VII", "обо мне я особенно о муже", "обо мне и особенно о муже"),
    ("2.VIII", "заставлял ценя", "заставлял меня"),
    ("2.IX", "нашей городской жизня", "нашей городской жизни"),
]


def clean(raw):
    raw = re.sub(r"<ref>.*?</ref>", "", raw, flags=re.S)
    raw = re.sub(r"\{\{Отексте.*?\n\}\}", "", raw, flags=re.S)
    raw = re.sub(r"\{\{lang(?:-fr)?\|(?:fr\|)?([^}]*)\}\}", r"\1", raw)
    raw = re.sub(r"<references />", "", raw)
    raw = re.sub(r"\[\[Категория:[^\]]*\]\]", "", raw)
    raw = re.sub(r"</?div[^>]*>", "", raw)
    raw = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", raw)
    raw = re.sub(r"(?m)^-{4,}\s*$", "", raw)
    raw = raw.replace("&nbsp;", " ").replace("''", "")
    m = re.search(r".{0,30}(?:\{\{|\[\[|<|''|\|\}).{0,30}", raw)
    assert not m, m and m.group(0)
    return raw


chapters = []
for i, key in enumerate(KEYS, 1):
    raw = clean(open(f"raw/ws_{i}.wiki", encoding="utf-8").read())
    raw = re.sub(r"(?m)^==+ .* ==+\s*$", "", raw)       # part / chapter headings
    paras = [re.sub(r"\s+", " ", p).strip() for p in raw.split("\n")]
    paras = [p for p in paras if p]
    paras = [p.replace(" ,", ",") for p in paras]       # the space left where a footnote mark stood (two French phrases)
    for k, wrong, right in FIXES:
        if k == key:
            assert sum(p.count(wrong) for p in paras) == 1, (k, wrong)
            paras = [p.replace(wrong, right) for p in paras]
    chapters.append({"part": key, "paragraphs": paras})
# Lermontov's two lines (ch. VII) are two lines of one verse: one paragraph
for c in chapters:
    ps = c["paragraphs"]
    for n in range(len(ps) - 1):
        if ps[n].startswith("...А он, безумный") and ps[n + 1].startswith("Как будто в бурях"):
            ps[n:n + 2] = [ps[n] + " " + ps[n + 1]]
            break
json.dump(chapters, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print([len(c["paragraphs"]) for c in chapters], sum(len(p.split()) for c in chapters for p in c["paragraphs"]), "words")
