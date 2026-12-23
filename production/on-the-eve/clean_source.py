#!/usr/bin/env python3
"""raw/w1.html ... w35.html (ru.wikisource.org, «Накануне (Тургенев)», chapters I-XII and «Эпилог»; Wikisource's source is ilibrary.ru)
-> source_clean.json. Compared word by word with raw/lib_eve.html (az.lib.ru, independent copy; see compare_source.py).
Only the paragraphs (<p>) of the text are taken; tags, footnote marks and wiki furniture are removed; text is otherwise exactly as published.
The fixes (the only ones, each restores a word) are in FIXES below. Chapters: I-XII and «Эпилог»."""
import html, json, re

def roman(n):
    r = ""
    for v, c in ((10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")):
        while n >= v: r += c; n -= v
    return r
KEYS = [roman(i) for i in range(1, 36)]
FILES = [f"raw/w{i}.html" for i in range(1, 36)]
FIXES = [   # (wrong, right): each applied exactly once; each restores the word the author wrote (scan errors of the Wikisource copy; lib.ru agrees except where noted)
    ("хотел отметить, но он только ранил", "хотел отмстить, но он только ранил"),
    ('ни "лова ему не сказал', "ни слова ему не сказал"),
    ("чем-то неуместный, почти ложным", "чем-то неуместным, почти ложным"),
    ("стало быть, в я этого хочу", "стало быть, и я этого хочу"),
    ("Ходить вдвоем о любимым существом", "Ходить вдвоем с любимым существом"),
    ("Payмера уж он давно кончил", "Раумера уж он давно кончил"),          # Latin P, a, y for Cyrillic Р, а, у (both copies)
    ("спросила его по-итальянски Елена. и голос ее", "спросила его по-итальянски Елена и голос ее"),   # stray full stop (lib.ru has none)
    ("не осуждайте меня.", "не осуждайте меня. Е.»."),                      # signature and closing quote of Elena's letter, set apart in an aligned block on Wikisource
]


def paragraphs(path):
    h = open(path, encoding="utf-8").read()
    j = h.find('<div class="mw-content-ltr mw-parser-output"')
    h = h[j:]
    a = h.find('<h2 id=')
    h = h[a:]
    h = re.split(r'<!--\s*\nNewPP|<div class="printfooter"|<div class="ws-noexport" id="ws-footer"|<table class="headertemplate ws-noexport"', h)[0]
    h = re.sub(r'<h2.*?</h2>|<div class="mw-heading.*?</div>', '', h, flags=re.S)
    h = re.sub(r'<sup[^>]*class="reference".*?</sup>', '', h, flags=re.S)
    out = []
    for p in re.findall(r'<p[^>]*>(.*?)</p>', h, flags=re.S):
        t = re.sub(r'<[^>]+>', '', p)
        t = html.unescape(t).replace(' ', ' ').replace('́', '')
        t = re.sub(r'\s+', ' ', t).strip()
        if t and not t.startswith("Если произведение является переводом"):
            out.append(t)
    return out


def apply_fixes(parts):
    for wrong, right in FIXES:
        hits = 0
        for x in parts:
            for i, p in enumerate(x["paragraphs"]):
                if isinstance(wrong, str):
                    n = p.count(wrong); x["paragraphs"][i] = p.replace(wrong, right)
                else:
                    x["paragraphs"][i], n = wrong.subn(right, p)
                hits += n
        assert hits == 1, (wrong, hits)


parts = []
for k, f in zip(KEYS, FILES):
    ps = paragraphs(f)
    ps = [html.unescape(p) for p in ps]
    parts.append({"part": k, "paragraphs": ps})
apply_fixes(parts)
json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print([len(x["paragraphs"]) for x in parts], sum(len(p.split()) for x in parts for p in x["paragraphs"]), "words")
