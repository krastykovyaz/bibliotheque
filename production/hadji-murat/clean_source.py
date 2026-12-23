#!/usr/bin/env python3
"""raw/w_<chapter>.html (ru.wikisource.org «Хаджи-Мурат (Толстой)», page I holds the unnumbered introduction «Вступление» and chapter I; text after Tolstoy,
Собр. соч. в 22 т., т. 14, 1983 = rvb.ru) -> source_clean.json. Checked word by word against two other copies: az.lib.ru (raw/lib.html, cp1251; see compare_source.py)
and rvb.ru (raw/rvb_text.txt; the pages of rvb.ru are the origin of the Wikisource text, so they agree with it, apart from their own page furniture).
Only the paragraphs (<p>) are taken; tags, footnote marks (the French translations in the footnotes are the editor's, not Tolstoy's) and wiki furniture are removed.
Part keys: "0" = the unnumbered introduction (the thistle, «Вступление»), then I .. XXV as published.
The fixes (the only ones; each restores the word the author wrote; az.lib.ru, an independent copy, agrees) are in FIXES below."""
import html, json, re

KEYS = ["0"] + "I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI XVII XVIII XIX XX XXI XXII XXIII XXIV XXV".split()
FIXES = [   # (wrong, right): each is applied exactly once; the scan of the 22-volume edition has these slips, lib.ru has the right word
    ("Брата Вату пошлю", "Брата Бату пошлю"),
    ("Был здесь Вата?", "Был здесь Бата?"),
    ("с Ватою из своего", "с Батою из своего"),
    ("надел оружие на бурку", "надел оружие и бурку"),
    ("тронул лошадь я поехал", "тронул лошадь и поехал"),
    ("ему но было доложено", "ему не было доложено"),
    ("адъютанты в другие", "адъютанты и другие"),
    ("Гаджи-Aгa мехтулинский", "Гаджи-Ага мехтулинский"),     # Latin A and a -> Cyrillic (the lower-case «мехтулинский» is as published)
]


def clean(p):
    t = re.sub(r"<[^>]+>", "", p)
    t = html.unescape(t).replace("\xa0", " ").replace("́", "")
    return re.sub(r"\s+", " ", t).strip()


def body(path):
    h = open(path, encoding="utf-8").read()
    h = h[h.find("mw-content-ltr mw-parser-output"):]
    h = h[h.find('<br clear="all" /></div>'):]
    h = re.split(r"<!--\s*\nNewPP|<div class=\"printfooter\"", h)[0]
    h = re.sub(r"<table.*?</table>", "", h, flags=re.S)
    h = re.sub(r"<sup[^>]*class=\"reference\".*?</sup>", "", h, flags=re.S)
    return h


def blocks(h):
    out = []
    for m in re.finditer(r"<(p|dd|li|h[1-6])(?:\s[^>]*)?>(.*?)</\1>", h, flags=re.S):
        t = clean(m.group(2))
        if t:
            out.append((m.group(1), t))
    return out


parts = []
for k in KEYS[1:]:
    b = blocks(body(f"raw/w_{k}.html"))
    if k == "I":
        hi = [i for i, (t, x) in enumerate(b) if t.startswith("h") and x == "I"][0]
        parts.append({"part": "0", "paragraphs": [x for t, x in b[:hi] if t == "p"]})
        b = b[hi + 1:]
    parts.append({"part": k, "paragraphs": [x for t, x in b if t == "p"]})
assert [x["part"] for x in parts] == KEYS
for wrong, right in FIXES:
    hits = 0
    for x in parts:
        for i, p in enumerate(x["paragraphs"]):
            hits += p.count(wrong)
            x["paragraphs"][i] = p.replace(wrong, right)
    assert hits == 1, (wrong, hits)
json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print([len(x["paragraphs"]) for x in parts], sum(len(p.split()) for x in parts for p in x["paragraphs"]), "words")
