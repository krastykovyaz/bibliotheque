#!/usr/bin/env python3
"""Word-by-word comparison of source_clean.json (ru.wikisource.org <- ilibrary.ru) with raw/lib_rudin.html (az.lib.ru, cp1251).
Prints the differences that remain after ё=е, dash and quote unification."""
import difflib, html, json, re, unicodedata
LAT = str.maketrans({'a':'а','e':'е','o':'о','c':'с','p':'р','x':'х','y':'у','i':'і'}) if False else {}
def norm(s):
    s = s.lower().replace("ё", "е").replace("…", "...")
    s = unicodedata.normalize("NFD", s); s = "".join(c for c in s if unicodedata.category(c) != "Mn").replace("й", "и") if False else s
    s = "".join(c for c in unicodedata.normalize("NFD", s) if c != "\u0306" and unicodedata.category(c) != "Mn") if False else s
    s = s.translate(LAT)
    s = s.replace("’", "'")
    s = re.sub(r"[—–−-]", " ", s); s = re.sub(r"[«»“”„\"]", " ", s)
    return re.findall(r"\w+|[^\w\s]", s)
a = [w for x in json.load(open("source_clean.json")) for p in x["paragraphs"] for w in norm(p)]
h = open("raw/lib_rudin.html", "rb").read().decode("cp1251", "replace")
h = re.sub(r"<[^>]+>", " ", h); h = html.unescape(h)
h = h[h.find("Было тихое летнее утро"):]
h = h.split("Файл с книгой")[0] if "Файл с книгой" in h else h
b = norm(h)
print(len(a), len(b))
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag != "equal":
        print(tag, "|", " ".join(a[max(0, i1 - 4):i2 + 4]), "||", " ".join(b[max(0, j1 - 4):j2 + 4]))
