#!/usr/bin/env python3
"""raw/wikisource.txt (ru.wikisource.org, «Чем люди живы (Толстой)», raw wikitext, after L. N. Tolstoy, Collected Works in 22 volumes,
Moscow 1982, vol. 10, pp. 234-253; compared with the page rvb.ru/tolstoy/01text/vol_10/01text/0245.htm) -> source_clean.json.
The eight verses of the epigraph are the first eight paragraphs of part I (book.json "epigraph": 8). Chapters have no titles.
Markup is removed; only the scanning errors listed in FIXES are corrected."""
import json, re

FIXES = [  # (as found, corrected): obvious scanning errors, each found exactly once
    ("Увядал Михайлу", "Увидал Михайлу"),
    ("у Михаилы из барского", "у Михайлы из барского"),
    ("от Михаилы свет", "от Михайлы свет"),
    ("видит— человек", "видит — человек"),
    ("— Давай-поддевку-то", "— Давай поддевку-то"),
    # the page break of the printed volume falls here; the lead-in to Matryona's reply is its own paragraph (as on rvb.ru)
    ("а ему горя мало. А Матрена говорит:", "а ему горя мало.\n\nА Матрена говорит:"),
]
s = open("raw/wikisource.txt", encoding="utf-8").read()
epi = s.split("{{Эпиграф2|", 1)[1].split("}}", 1)[0]
epi = " ".join(re.sub(r"<br ?/>", " ", epi).replace("''", "").split())
verses = [v.strip() for v in re.findall(r".*?\((?:I посл\. Иоан\. )?[IVX]+, ?\d+\)", epi)]
assert len(verses) == 8 and " ".join(verses) == epi, verses
body = s[s.index("=== I ==="):s.index("<div>\n\n[[")]
for a, b in FIXES:
    assert body.count(a) == 1, a
    body = body.replace(a, b)
bits = re.split(r"^=== ([IVX]+) ===\s*$", body, flags=re.M)
out = []
for k, text in zip(bits[1::2], bits[2::2]):
    ps = [p.strip() for p in text.split("\n") if p.strip()]
    out.append({"part": k, "title": "", "paragraphs": (verses if k == "I" else []) + ps, "other_blocks": []})
assert len(out) == 12
for x in out:
    for p in x["paragraphs"]:
        assert not re.search(r"[<>{}\[\]&'=|]|  ", p), p
        for w in re.findall(r"[A-Za-z]+", p):
            assert set(w) <= set("IVX"), (x["part"], w, p[:60])
json.dump(out, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print({x["part"]: len(x["paragraphs"]) for x in out}, "| words", sum(len(p.split()) for x in out for p in x["paragraphs"]))
