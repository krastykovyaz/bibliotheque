#!/usr/bin/env python3
"""Word-by-word comparison of source_clean.json (ru.wikisource.org <- РВБ/ГИХЛ 1959-62) with raw/lib_kd.html (az.lib.ru, cp1251), from «Береги честь смолоду» to the editor's signature
(the appendix «Пропущенная глава» is excluded). Punctuation is ignored (the two copies follow different editions); prints the word differences."""
import difflib, html, json, re
def norm(s):
    s = s.lower().replace("ё", "е").replace("…", "...").replace("’", "'")
    s = re.sub(r"[—–−-]+", " ", s); s = re.sub(r"[«»“”„\"]", " ", s)
    return re.findall(r"\w+", s)
src = json.load(open("source_clean.json"))
a = [w for x in src for p in x["paragraphs"] for w in norm(p)]
h = open("raw/lib_kd.html", "rb").read().decode("cp1251", "replace")
h = re.sub(r"<[^>]+>", " ", h); h = html.unescape(h)
i = h.find("Береги честь смолоду")
j = h.find("19 окт. 1836")
h = h[i:j + 13]
h = re.sub(r"ГЛАВА [IVX]+", " ", h)
for t in ["СЕРЖАНТ ГВАРДИИ", "ВОЖАТЫЙ", "КРЕПОСТЬ", "ПОЕДИНОК", "ЛЮБОВЬ", "ПУГАЧЕВЩИНА", "ПРИСТУП", "НЕЗВАНЫЙ ГОСТЬ", "РАЗЛУКА", "ОСАДА ГОРОДА", "МЯТЕЖНАЯ СЛОБОДА", "СИРОТА", "АРЕСТ", "СУД"]:
    h = h.replace(t, " ")
b = norm(h)
print(len(a), len(b))
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag != "equal":
        print(tag, "|", " ".join(a[max(0, i1 - 4):i2 + 4]), "||", " ".join(b[max(0, j1 - 4):j2 + 4]))
