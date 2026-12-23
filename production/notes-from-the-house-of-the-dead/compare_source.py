#!/usr/bin/env python3
"""Word-by-word comparison of source_clean.json (Wikisource copy) with raw/lib_zapiski.html (az.lib.ru copy). Writes compare_report.txt: every place where the words differ
(letters lower-cased, ё=е, punctuation ignored), with a few words of context and the chapter key."""
import difflib, html, json, re
src = json.load(open("source_clean.json", encoding="utf-8"))
a_words, a_key = [], []
for x in src:
    for p in x["paragraphs"]:
        for w in re.findall(r"[а-яёА-ЯЁa-zA-Z0-9]+(?:[-’'][а-яёА-ЯЁa-zA-Z0-9]+)*", p):
            a_words.append(w.lower().replace("ё", "е")); a_key.append(x["part"])
h = open("raw/lib_zapiski.html", "rb").read().decode("cp1251", "replace")
h = h[h.find("ЧАСТЬ ПЕРВАЯ"):]
h = h[:h.rfind("<center>")]
h = re.sub(r"<[^>]+>", " ", h)
h = html.unescape(h).replace("\xa0", " ")
h = h.replace("Прим. автора", " ")
b_words = [w.lower().replace("ё", "е") for w in re.findall(r"[а-яёА-ЯЁa-zA-Z0-9]+(?:[-’'][а-яёА-ЯЁa-zA-Z0-9]+)*", h)]
print(len(a_words), len(b_words))
sm = difflib.SequenceMatcher(None, a_words, b_words, autojunk=False)
out, n = [], 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == "equal": continue
    n += 1
    out.append(f"{a_key[min(i1, len(a_key)-1)]} {tag}: WS [{' '.join(a_words[max(0,i1-4):i1])} | {' '.join(a_words[i1:i2])} | {' '.join(a_words[i2:i2+3])}]  AZ [{' '.join(b_words[j1:j2])}]")
open("compare_report.txt", "w", encoding="utf-8").write("\n".join(out) + "\n")
print(n, "differences")
