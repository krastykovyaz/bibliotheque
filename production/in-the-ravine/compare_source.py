#!/usr/bin/env python3
"""Word-by-word comparison of source_clean.json with raw/az_lib_ru.html (az.lib.ru, cp1251). Prints the differences after ё=е, dash and quote unification."""
import difflib, html, json, re
def norm(s):
    s = s.lower().replace("ё", "е").replace("…", "...")
    s = re.sub(r"[—–−-]+", " ", s); s = re.sub(r"[«»“”„\"]", " ", s)
    return re.findall(r"\w+|[^\w\s]", s)
a = [w for x in json.load(open("source_clean.json")) for p in x["paragraphs"] for w in norm(p)]
t = open("raw/az_lib_ru.html", "rb").read().decode("cp1251", "replace")
t = t.split("OCR: sad369", 1)[1].split("</noindex>", 1)[0]
t = re.sub(r"<!--.*?-->", " ", t, flags=re.S)
t = re.sub(r"<h4>.*?</h4>", " ", t, flags=re.S)       # chapter numbers
t = html.unescape(re.sub(r"<[^>]+>", " ", t))
b = norm(t)
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
n = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag != "equal":
        n += 1; print(tag, " ".join(a[max(0, i1 - 4):i2 + 4]), "||", " ".join(b[max(0, j1 - 4):j2 + 4]))
print(n, "differences;", len(a), "vs", len(b), "tokens")
