#!/usr/bin/env python3
"""Word-by-word comparison of source_clean.json with raw/lib_ru_garnet.txt (lib.ru, koi8-r). Prints the differences that remain after ё=е, dash and quote unification."""
import difflib, json, re
def norm(s):
    s = s.lower().replace("ё", "е").replace("…", "...")
    s = re.sub(r"[—–−-]", " ", s); s = re.sub(r"[«»“”„\"]", " ", s)
    return re.findall(r"\w+|[^\w\s]", s)
a = [w for x in json.load(open("source_clean.json"))for p in x["paragraphs"] if not p.startswith("§ ") for w in norm(p)]
html = open("raw/lib_ru_garnet.txt", "rb").read().decode("koi8-r", "replace")
html = re.sub(r"<[^>]+>", " ", html).replace("&quot;", '"').replace("&gt;", ">").replace("&lt;", "<")
html = html.split("Appassionatu")[1]
b = [w for w in norm(html)]
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag != "equal":
        print(tag, " ".join(a[max(0, i1 - 3):i2 + 3]), "||", " ".join(b[max(0, j1 - 3):j2 + 3]))
