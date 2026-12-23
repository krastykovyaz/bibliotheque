#!/usr/bin/env python3
"""raw/w1.html ... w45.html, wE.html (ru.wikisource.org, «Дворянское гнездо (Тургенев)», chapters I-XLV and «Эпилог») -> source_clean.json.
Compared word by word with raw/lib_nest.html (az.lib.ru, independent copy; see compare_source.py).
Only the paragraphs (<p>) of the text are taken; tags, footnote marks and wiki furniture are removed; text is otherwise exactly as published.
The fixes (the only ones, each restores a word) are in FIXES below. Chapters I-XLV and the Epilogue (key XLVI)."""
import html, json, re

ROM = ["I","II","III","IV","V","VI","VII","VIII","IX","X","XI","XII","XIII","XIV","XV","XVI","XVII","XVIII","XIX","XX","XXI","XXII","XXIII","XXIV","XXV","XXVI","XXVII","XXVIII","XXIX","XXX",
       "XXXI","XXXII","XXXIII","XXXIV","XXXV","XXXVI","XXXVII","XXXVIII","XXXIX","XL","XLI","XLII","XLIII","XLIV","XLV","XLVI"]
KEYS = ROM
FILES = [f"raw/w{i}.html" for i in range(1, 46)] + ["raw/wE.html"]
FIXES = [   # (wrong, right): each is applied exactly once; every fix restores the word the author wrote (scan errors of the Wikisource copy; the lib.ru copy has the first one too)
    ("Araшины", "Агашины"),                                   # Latin letters for Cyrillic "Аг", "Агашины следы" (Agafya's traces)
    ("любовью..»Повторите»", "любовью. «Повторите»"),         # stray dot and a wrong quote mark
]
_UNUSED = []   # (wrong, right): each is applied exactly once; every fix restores the word the author wrote
INSERTS = []  # (part, tail of the paragraph before, text): passages that Wikisource sets as poem blocks


def paragraphs(path):
    h = open(path, encoding="utf-8").read()
    j = h.find('<div class="mw-content-ltr mw-parser-output"')
    h = h[j:]
    a = h.find('<h2 id=')
    h = h[a:]
    h = re.split(r'<!--\s*\nNewPP|<div class="printfooter"|<div class="ws-noexport" id="ws-footer"|<table class="headertemplate ws-noexport"|<h2 id="Примечания"', h)[0]
    h = re.sub(r'<h2.*?</h2>|<div class="mw-heading.*?</div>', '', h, flags=re.S)
    h = re.sub(r'<sup[^>]*class="reference".*?</sup>', '', h, flags=re.S)
    out = []
    for p in re.findall(r'<p[^>]*>(.*?)</p>', h, flags=re.S):
        t = re.sub(r'<[^>]+>', '', p)
        t = html.unescape(t).replace(' ', ' ').replace('́', '')
        t = re.sub(r'\s+', ' ', t).strip()
        if t:
            out.append(t)
    return out


def apply_fixes(parts):
    for wrong, right in FIXES:
        hits = 0
        for x in parts:
            for i, p in enumerate(x["paragraphs"]):
                n = p.count(wrong); x["paragraphs"][i] = p.replace(wrong, right)
                hits += n
        assert hits == 1, (wrong, hits)


parts = []
for k, f in zip(KEYS, FILES):
    parts.append({"part": k, "paragraphs": paragraphs(f)})
apply_fixes(parts)
for part, tail, verse in INSERTS:
    x = next(x for x in parts if x["part"] == part)
    i = [k for k, p in enumerate(x["paragraphs"]) if p.endswith(tail)]
    assert len(i) == 1, (part, tail)
    x["paragraphs"].insert(i[0] + 1, verse)
json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print([len(x["paragraphs"]) for x in parts], sum(len(p.split()) for x in parts for p in x["paragraphs"]), "words")
