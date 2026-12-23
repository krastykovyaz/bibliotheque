#!/usr/bin/env python3
"""Word-by-word comparison of source_clean.json (ru.wikisource.org) with raw/lib_eve.html (az.lib.ru, cp1251, independent copy).
Normalised: ё=е, й=и, accents and breves dropped, dashes/quotes unified; lib.ru's {translator notes in braces} and the chapter numerals are removed.
Prints only the differences that remain."""
import difflib, html, json, re, unicodedata
def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn").replace("ё", "е").replace("й", "и").replace("…", "...")
    s = s.replace("’", "'")
    s = re.sub(r"[—–−-]", " ", s); s = re.sub(r"[«»“”„\"]", " ", s)
    return re.findall(r"\w+|[^\w\s]", s)
a = [w for x in json.load(open("source_clean.json")) for p in x["paragraphs"] for w in norm(p)]
h = open("raw/lib_eve.html", "rb").read().decode("cp1251", "replace")
h = re.sub(r"<[^>]+>", " ", h); h = html.unescape(h)
h = h[h.find("В тени высокой липы"):]
h = h.split("1859 Комментарии")[0]
h = re.sub(r"\{[^{}]*\}", " ", h)
h = re.sub(r"(?m)^\s*[IVXL]+\s*$", " ", h)
b = norm(h)
print(len(a), len(b))
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag != "equal":
        print(tag, "|", " ".join(a[max(0, i1 - 5):i2 + 5]), "||", " ".join(b[max(0, j1 - 5):j2 + 5]))
