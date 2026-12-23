#!/usr/bin/env python3
"""Compares the Wikisource text (units.json, the Academy edition of 1951) word for word with raw/lib.html (az.lib.ru/g/gogolx_n_w/text_0070.shtml,
the 1967 seven-volume edition, cp1251). Words only (lower case, е for ё, no punctuation). Prints every difference with its context.
The two are different editions (spelling: чорт/черт, маминька/маменька, пожалуста/пожалуйста; a few words); none of the differences is a scanning error of
the Wikisource copy, so source_clean.json has no fixes."""
import difflib, html, json, re, os
HERE = os.path.dirname(os.path.abspath(__file__))
words = lambda t: re.findall(r"[а-яa-z0-9]+(?:-[а-яa-z0-9]+)*", t.lower().replace("ё", "е").replace("\xa0", " "))
U = json.load(open(os.path.join(HERE, "raw", "units.json"), encoding="utf-8"))
ws = words(" ".join(u.get("label", "") + " " + u.get("rem", "") + " " + u["text"] for u in U if u["part"] and u["k"] not in ("epi", "head", "cast", "note")))
s = open(os.path.join(HERE, "raw", "lib.html"), encoding="cp1251", errors="replace").read()
i, j = s.find("ДЕЙСТВИЕ ПЕРВОЕ"), s.find("Версия </i>")
lib = words(html.unescape(re.sub(r"<[^>]+>", " ", s[i:j])))
sm = difflib.SequenceMatcher(None, ws, lib, autojunk=False)
n = 0
for op, a1, a2, b1, b2 in sm.get_opcodes():
    if op != "equal":
        n += 1
        print(op, "WS:", " ".join(ws[max(0, a1 - 4):a1]), "[[", " ".join(ws[a1:a2]), "]]", "|| LIB: [[", " ".join(lib[b1:b2]), "]]")
print(len(ws), len(lib), "words;", n, "differences")
