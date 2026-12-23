#!/usr/bin/env python3
"""raw/w0.html ... w44.html (ru.wikisource.org, «Вешние воды (Тургенев)»: the unnumbered opening («Пролог», part key "0") and chapters I-XLIV; the epigraph from the
index page raw/idx.html) -> source_clean.json. Compared word by word with raw/lib_spring.html (az.lib.ru, cp1251: an independent copy, much worse scanned; see
compare_source.py). Paragraphs are those of the Wikisource copy (it keeps the dialogue paragraphs that az.lib.ru runs together, and the chapter break XII/XIII where
the standard text has it). Only <p> and the centred/right-aligned blocks (letter salutations and signatures) are taken; tags, footnote marks and wiki furniture are
removed; the text is otherwise exactly as published (modern spelling with ё, as on Wikisource). The closing date line «1872» is left out.
Fixes (the only ones; each restores what the author wrote):
 1. HOMOGLYPHS: Wikisource's scan has Cyrillic letters inside Latin words (Ргiа сhе sрinti) and Latin letters inside Russian words (неcколько, хоxлом, пустилcя). In a token
    that mixes the scripts the minority letters are turned into the script of the majority (a Latin foreign phrase becomes Latin, a Russian word Cyrillic). Logged below.
 2. FIXES: a few single scan errors, each applied exactly once."""
import html, json, re, sys

KEYS = ["0"] + ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII", "XVIII", "XIX", "XX", "XXI", "XXII", "XXIII",
               "XXIV", "XXV", "XXVI", "XXVII", "XXVIII", "XXIX", "XXX", "XXXI", "XXXII", "XXXIII", "XXXIV", "XXXV", "XXXVI", "XXXVII", "XXXVIII", "XXXIX", "XL", "XLI",
               "XLII", "XLIII", "XLIV"]
assert len(KEYS) == 45
FIXES = [   # (wrong, right)
    ("пребывания в. Германии", "пребывания в Германии"),                      # stray full stop
    ("Негг", "Herr"),                                                         # Cyrillic Н е г г -> Herr
    ("il gran Garsia,, после", "il gran Garsia, после"),                      # doubled comma
    ("хочешь?“- она", "хочешь?“ — она"),                                      # hyphen for the dash
    ("me voir- ni aujourd’hui", "me voir ni aujourd’hui"),                    # stray hyphen
    ("Ргiа сhе", "Pria che"),                                                 # г is the scan's r
    ("Еоntanges", "Fontanges"),                                               # а la Fontanges (the hair-dress): the scan has Е о for F o
    ("familiarit\u0435", "familiarit\u00e9"),                                         # French é (Cyrillic е in the scan)
    ("Nаrrеп", "Narren"), ("Sесопdе", "Seconde"),                              # п for n (Narren, Seconde): mixed scripts the rule cannot decide
    ("про себя. ) Г-н", "про себя.) Г-н"),                                    # stray space before a closing bracket
    ("не узнала. ) Хорошо", "не узнала.) Хорошо"),
    ("«всё» предчувствовала. ) Я", "«всё» предчувствовала.) Я"),
]
CYR = "аАеЕоОрРсСхХуУкКтТВМНіІ"
LAT = "aAeEoOpPcCxXyYkKTTBMHiI"
C2L, L2C = dict(zip(CYR, LAT)), dict(zip(LAT, CYR))
C2L.update({"т": "T"} if False else {})
LOG = []


def homoglyphs(text):
    def fix(m):
        w = m.group(0)
        cyr = [c for c in w if "\u0400" <= c <= "\u04ff"]
        lat = [c for c in w if c.isascii() and c.isalpha()]
        if not cyr or not lat:
            return w
        hard_c = any(c not in C2L for c in cyr)          # a Cyrillic letter that looks like no Latin one: the word is Russian
        hard_l = any(c not in L2C for c in lat)          # a Latin letter that looks like no Cyrillic one: the word is foreign
        if hard_c and not hard_l:
            to = "cyr"
        elif hard_l and not hard_c:
            to = "lat"
        else:
            to = "cyr" if len(cyr) >= len(lat) else "lat"
            LOG.append((w, "AMBIGUOUS -> " + to))
        if to == "cyr":
            out = "".join(L2C.get(c, c) if c.isascii() and c.isalpha() else c for c in w)
        else:
            out = "".join(C2L.get(c, c) if "\u0400" <= c <= "\u04ff" else c for c in w)
        LOG.append((w, out))
        return out
    return re.sub(r"[^\W\d_]+(?:[’'-][^\W\d_]+)*", fix, text)


def paragraphs(path):
    h = open(path, encoding="utf-8").read()
    h = h[h.find('<div class="indent">'):]
    h = re.split(r'<!--\s*\nNewPP|<div class="printfooter"', h)[0]
    out = []
    for m in re.findall(r'<p[^>]*>(.*?)</p>|<div (?:style|class)="[^"]*(?:align|center)[^"]*">(.*?)</div>', h, flags=re.S):
        p = m[0] or m[1]
        t = re.sub(r"<sup[^>]*>.*?</sup>", "", p, flags=re.S)
        t = re.sub(r"<[^>]+>", "", t)
        t = html.unescape(t).replace("\xa0", " ").replace("́", "")
        t = re.sub(r"\s+", " ", t).strip()
        if t:
            out.append(t)
    return out


parts = []
for i, k in enumerate(KEYS):
    ps = paragraphs(f"raw/w{i}.html")
    if k == "XLIV":
        assert ps[-1] == "1872", ps[-1]
        ps = ps[:-1]
    parts.append({"part": k, "paragraphs": ps})
parts[0]["paragraphs"][:0] = ["Весёлые годы, Счастливые дни — Как вешние воды Промчались они!", "Из старинного романса"]
for wrong, right in FIXES:
    hits = 0
    for x in parts:
        for i, p in enumerate(x["paragraphs"]):
            n = p.count(wrong)
            if n:
                x["paragraphs"][i] = p.replace(wrong, right); hits += n
    assert hits == 1, (wrong, hits)
for x in parts:
    x["paragraphs"] = [homoglyphs(p) for p in x["paragraphs"]]
json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("homoglyph fixes:", len(LOG))
for a, b in LOG:
    print("  ", a, "->", b)
print([len(x["paragraphs"]) for x in parts], sum(len(p.split()) for x in parts for p in x["paragraphs"]), "words")
