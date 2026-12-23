#!/usr/bin/env python3
"""Word-by-word comparison of source_clean.json (Wikisource) with raw/il_1..11.html (ilibrary.ru, cp1251; il_1 = «От автора», the full text of the story is in il_2..il_11).
Prints the differences that remain after ё=е, dash and quote unification."""
import difflib, html, json, re


def norm(s):
    s = s.lower().replace("ё", "е").replace("…", "...")
    s = re.sub(r"[—–−-]", " ", s); s = re.sub(r"[«»“”„\"]", " ", s)
    return re.findall(r"\w+|[^\w\s]", s)


a = [w for x in json.load(open("source_clean.json")) for p in x["paragraphs"] for w in norm(p)]
b = []
for i in range(1, 12):
    t = open(f"raw/il_{i}.html", "rb").read().decode("cp1251", "replace")
    t = t[t.find('<div id="text"'):]
    if i == 1:
        t = t[t.find("Я прошу извинения"):]
    t = t.split('<div id="bnbg"')[0]
    t = re.sub(r"<a\s+name=\"comment\d+\">(.*?)</a>", r"\1", t)
    t = re.sub(r"<h3>.*?</h3>", "", t, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    b += norm(html.unescape(t))
print(len(a), len(b))
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag != "equal":
        print(tag, " ".join(a[max(0, i1 - 4):i2 + 4]), "||", " ".join(b[max(0, j1 - 4):j2 + 4]))
