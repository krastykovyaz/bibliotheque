#!/usr/bin/env python3
"""Word-by-word comparison of source_clean.json with raw/az_lib_ru_cp1251.html (az.lib.ru, cp1251). Prints the differences left after ё=е, dash and quote unification."""
import difflib, json, re, html as H
def norm(s):
    s = s.lower().replace("ё", "е").replace("…", "...")
    s = re.sub(r"[—–−-]", " ", s); s = re.sub(r"[«»“”„\"]", " ", s)
    return re.findall(r"\w+|[^\w\s]", s)
a = [w for x in json.load(open("source_clean.json")) for p in x["paragraphs"] if not p.startswith("§ ") for w in norm(p)]
h = open("raw/az_lib_ru_cp1251.html", "rb").read().decode("cp1251", "replace")
h = h.split("<b>I</b>", 1)[1]
h = h.split("Конец", 1)[0] if False else h
h = re.sub(r"<[^>]+>", " ", h)
h = H.unescape(h)
h = h.split("Примечания")[0] if False else h
b = norm(h)
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag != "equal":
        print(tag, " ".join(a[max(0, i1 - 4):i2 + 3]), "||", " ".join(b[max(0, j1 - 4):j2 + 3]))
