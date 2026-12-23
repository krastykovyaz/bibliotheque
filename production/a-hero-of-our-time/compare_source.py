#!/usr/bin/env python3
"""Word-by-word comparison of the three raw copies (ё=е, dashes and quote marks unified, footnote digits dropped): lib.ru (raw/lib_geroi.html, koi8-r),
az.lib.ru (raw/az_0410.html, cp1251) and ru.wikisource.org 1969 (raw/wikisource_1969.wiki). Prints the differences. Usage: compare_source.py [a|w]"""
import difflib, html, re, sys
sys.path.insert(0, ".")
import clean_source as c

def norm(s):
    s = s.lower().replace("ё", "е").replace("…", "...").replace("`", "'")
    s = re.sub(r"[—–−-]", " ", s); s = re.sub(r"[«»“”„\"]", " ", s)
    s = re.sub(r"(?<=[^\s\d])\d{1,2}(?=\W|$)", "", s)
    return re.findall(r"[^\W\d_]+|\d+|[^\w\s]", s)

heads, body = c.build()
A = []
for i in (0, 2, 4, 5, 7, 9, 11):
    ps = body(i)
    if i == 0:
        ps = [p for p in ps if p != "Часть первая"]
    if i == 5:
        ps = ps[1:]
    ps = [p for p in ps if not re.match(r"^\d+ ", p)]
    for p in ps:
        A += norm(p)
which = sys.argv[1] if len(sys.argv) > 1 else "w"
if which == "w":
    t = open("raw/wikisource_1969.wiki", encoding="utf-8").read()
    t = t.split("==Примечания к повести.==")[1].split("== Часть первая ==")[0] + t.split("== Часть первая ==")[1].split("Примечания к повести")[0]
    t = re.sub(r"<pre>|</pre>|<br>|===.*?===|==.*?==", " ", t)
else:
    t = open("raw/az_0410.html", "rb").read().decode("cp1251", "replace")
    t = t[t.index("Во всякой книге"):]
    t = re.sub(r"<[^>]+>", " ", t); t = html.unescape(t)
t = t.replace("\xa0", " ")
t = t.split("Примечания к повести")[0]
B = [w for w in norm(t) if w not in ("pre",)]
sm = difflib.SequenceMatcher(None, A, B, autojunk=False)
n = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag != "equal":
        n += 1
        print(tag, "LIB:", " ".join(A[max(0, i1 - 4):i2 + 4]), "||", which.upper() + ":", " ".join(B[max(0, j1 - 4):j2 + 4]))
print(len(A), len(B), n, "differences")
