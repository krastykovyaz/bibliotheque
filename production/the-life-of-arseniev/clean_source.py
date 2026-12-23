#!/usr/bin/env python3
"""raw/azbyka_parsed.json (azbyka.ru/fiction/zhizn-arseneva, the Soviet Rossiya 1982 text: five books, 107 chapters, parsed from the page's h2/h3/p tags) -> source_clean.json.
Part keys: "<book>.<chapter>" e.g. "1.I" .. "1.XXI", "2.I" .. "2.XIX", "3.I" .. "3.XIV", "4.I" .. "4.XXII", "5.I" .. "5.XXXI" (Bunin's own numbering; he gave no chapter titles).
Changes to the text (all listed): (a) every en dash used as a dash is made an em dash (the house typography; the date range 1927–1929 keeps its en dash);
(b) "* * *" lines and the author's closing place/date line become heading rows ("§ ..."); (c) the FIXES below."""
import json, re

raw = json.load(open("raw/azbyka_parsed.json", encoding="utf-8"))
BOOKS = {"Книга первая": 1, "Книга вторая": 2, "Книга третья": 3, "Книга четвертая": 4, "Книга пятая": 5}
parts, cur, book = [], None, 0
for tag, x in raw:
    x = re.sub(r"\s+", " ", x.replace("\xa0", " ")).strip()
    if tag == "h2":
        book = BOOKS[x]
    elif tag == "h3":
        cur = {"part": f"{book}.{x}", "paragraphs": []}; parts.append(cur)
    elif x:
        cur["paragraphs"].append(x)

FIXES = [  # (old, new, why)
    ("guantite", "quantite", "OCR error in the French passage (Loti)"),
    ("perroguet", "perroquet", "OCR error in the French passage"),
    ("coguilles", "coquilles", "OCR error in the French passage"),
    ("lesguelles", "lesquelles", "OCR error in the French passage"),
    ("d’insectes, Dans", "d’insectes. Dans", "comma for a full stop in the French passage (the new sentence begins with a capital)"),
    ("Antilles…[1]", "Antilles…", "stray footnote number"),
    ("„бiлом камiнi“", "„білом камні“", "Latin i in a Ukrainian phrase"),
]
FIXES_DONE = []
for a, b, why in FIXES:
    hit = [(x, n) for x in parts for n, p in enumerate(x["paragraphs"]) if a in p]
    assert hit, a
    for x, n in hit:
        x["paragraphs"][n] = x["paragraphs"][n].replace(a, b)
    FIXES_DONE.append((a, b, why, [x["part"] for x, _ in hit]))

for x in parts:
    ps = []
    for p in x["paragraphs"]:
        if p == "* * *":
            ps.append("§ * * *"); continue
        if p.startswith("1927–1929"):
            ps.append("§ " + p); continue
        p = re.sub(r"(?<!\d)–(?!\d)", "—", p)
        ps.append(p)
    x["paragraphs"] = ps
json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
if __name__ == "__main__":
    print(len(parts), "parts;", sum(len(x["paragraphs"]) for x in parts), "paragraphs;", sum(len(p.split()) for x in parts for p in x["paragraphs"] if not p.startswith("§")), "words")
    for f in FIXES_DONE:
        print("FIX", f)
