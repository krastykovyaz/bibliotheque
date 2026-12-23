#!/usr/bin/env python3
"""Word-by-word comparison of source_clean.json (ru.wikisource) with raw/az_text_0290.html (az.lib.ru, cp1251). Prints the differences left after ё=е, dash and quote unification."""
import difflib, html as H, json, re, sys
def norm(s):
    s = s.lower().replace("ё", "е").replace("…", "...").replace("\xa0", " ")
    s = re.sub(r"[—–−-]", " ", s); s = re.sub(r"[«»“”„‟\"'`]", " ", s)
    return re.findall(r"\w+|[^\w\s]", s)
a = [w for x in json.load(open("source_clean.json")) for p in x["paragraphs"] for w in norm(p)]
t = open("raw/az_text_0290.html", "rb").read().decode("cp1251", "replace")
t = t[t.index("Часть I. Подполье"):]
t = t[:t.index("остановиться.") + 13]
t = re.sub(r"<[^>]+>", " ", t); t = H.unescape(t)
t = re.sub(r"Часть I\. Подполье\*|-{5,}", " ", t)
t = re.sub(r"(?m)^\s*(?:[IVX]+)\s*$", " ", t)        # chapter numerals
b = norm(t)
a = [w for w in a if w not in ()]
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
n = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag != "equal":
        n += 1
        print(tag, "WS:", " ".join(a[max(0, i1 - 4):i2 + 4]), " || AZ:", " ".join(b[max(0, j1 - 4):j2 + 4]))
print(n, "differences;", len(a), len(b), "tokens")
