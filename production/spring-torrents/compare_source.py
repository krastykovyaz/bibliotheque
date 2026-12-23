#!/usr/bin/env python3
"""Word-by-word comparison of source_clean.json (ru.wikisource.org) with raw/lib_spring.html (az.lib.ru, cp1251, an independent and much worse scanned copy).
Prints the differences that remain after ё=е, dash/quote/apostrophe unification (paragraph and chapter breaks are not compared: az.lib.ru runs some dialogue lines
together and has mis-numbered chapter headings). Each remaining difference is a scan error of az.lib.ru (checked by hand), except where listed in PROGRESS.md."""
import difflib, html, json, re
def norm(s):
    s = s.lower().replace("ё", "е").replace("…", "...").replace("’", "'")
    s = re.sub(r"[—–−-]", " ", s); s = re.sub(r"[«»“”„\"]", " ", s)
    return re.findall(r"\w+|[^\w\s]", s)
a = [w for x in json.load(open("source_clean.json")) for p in x["paragraphs"] for w in norm(p)]
h = open("raw/lib_spring.html", "rb").read().decode("cp1251", "replace")
h = h[h.find("Собственно произведение"):]
h = h[h.find("Часу во втором"):]
h = h.split("Комментарии:")[0]
h = re.sub(r"<[^>]+>", " ", h); h = html.unescape(h)
h = re.sub(r"(?m)^\s*[IVXLХИ]{1,8}\s*$", " ", h)       # chapter headings (Cyrillic Х in places)
b = [w for w in norm(h) if w != "1872"]
a = [w for w in a]
print(len(a), len(b))
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
n = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag != "equal":
        n += 1
        print(tag, "|", " ".join(a[max(0, i1 - 4):i2 + 4]), "||", " ".join(b[max(0, j1 - 4):j2 + 4]))
print(n, "differences")
