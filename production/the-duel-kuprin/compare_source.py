#!/usr/bin/env python3
"""Compares source_clean.json (Wikisource) with the lib.ru copy (raw/az_lib_ru_text_0150.html), chapter by chapter, word by word (ё=е, dashes/quotes/punctuation ignored)."""
import difflib, html, json, re, sys
az = open("raw/az_lib_ru_text_0150.html", encoding="utf-8").read()
az = az[az.index("<b>Поединок</b>"):]
az = az[:az.index("<!--Section Ends-->")]
chap = re.split(r'<h4><div align="center" >\s*<p >\s*<b>([IVX]+)</b>', az)
A = {chap[i]: chap[i + 1] for i in range(1, len(chap), 2)}
def words(t):
    t = html.unescape(re.sub(r"<[^>]+>", " ", t)).lower().replace("ё", "е")
    return re.findall(r"[^\W\d_]+|\d+", t)
src = json.load(open("source_clean.json", encoding="utf-8"))
tot = 0
for x in src:
    a = words(A[x["part"]]); b = words(" ".join(x["paragraphs"]))
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op != "equal":
            tot += 1
            print(x["part"], op, "AZ:", " ".join(a[max(0, i1 - 3):i2 + 3]), "| WS:", " ".join(b[max(0, j1 - 3):j2 + 3]))
    print(x["part"], "az words", len(a), "ws words", len(b), file=sys.stderr)
print("differences:", tot)
