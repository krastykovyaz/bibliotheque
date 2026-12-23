#!/usr/bin/env python3
"""Word-by-word comparison of the Wikisource copy (raw/ws_index.html, via extract_ws.py, before the scan fixes) with raw/lib_eh.html (az.lib.ru, cp1251).
Prints the differences that remain after ё=е, dash and quote unification, leaving out the chapter headings and the notes at the end of the lib.ru page."""
import difflib, html, re
from extract_ws import wikisource
def norm(s):
    s = s.lower().replace("ё", "е").replace("…", "...").replace("’", "'")
    s = re.sub(r"[—–−-]", " ", s); s = re.sub(r"[«»“”„\"]", " ", s)
    return re.findall(r"\w+|[^\w\s]", s)
a = [w for k, t, p, n in wikisource() for x in p for w in norm(x)]
h = open("raw/lib_eh.html", "rb").read().decode("cp1251", "replace")
h = html.unescape(re.sub(r"<[^>]+>", " ", h))
h = h[h.find("Пришло лето"):]
h = h[:h.find("как жалел потом") + 16]
b = norm(h)
print(len(a), len(b))
HEAD = re.compile(r"\b(i|ii|iii|iv|v|vi|vii|viii|ix|x|xi|xii|xiii|xiv|xv|xvi|xvii)\b")
for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
    if tag != "equal" and not (tag == "insert" and j2 - j1 < 9 and HEAD.search(" ".join(b[j1:j2]))):
        print(tag, "|", " ".join(a[max(0, i1 - 4):i2 + 4]), "||", " ".join(b[max(0, j1 - 4):j2 + 4]))
