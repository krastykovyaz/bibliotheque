#!/usr/bin/env python3
"""Word-by-word comparison of source_clean.json with raw/lib_ru_devil.html (az.lib.ru, cp1251). Prints the differences left after ё=е, dash and quote unification
(the lib.ru copy has many scanning errors of its own; see clean_source.py for the decisions)."""
import difflib, html, json, re
def norm(s):
    s = s.lower().replace("ё", "е").replace("…", "...")
    s = re.sub(r"[—–−]|--|-", " ", s); s = re.sub(r"[«»“”„\"]", " ", s)
    return re.findall(r"\w+|[^\w\s]", s)
a = [w for x in json.load(open("source_clean.json")) for p in x["paragraphs"] for w in norm(p[2:] if p.startswith("§ ") else p)]
h = open("raw/lib_ru_devil.html", "rb").read().decode("cp1251", "replace").split("Section Ends")[0]
h = re.sub(r"<br>|<p >|</p>|<dd>", "\n", h); h = html.unescape(re.sub(r"<[^>]+>", "", h)).replace("\xa0", " ")
h = "Евгения Иртенева ожидала" + h.split("Евгения Иртенева ожидала")[1].split("Примечания")[0]
h = "\n".join(l for l in h.split("\n") if not re.fullmatch(r"\s*[IVX]+\s*", l))
h = re.sub(r"\[[^\]]*\]|Приложение:", " ", h)
b = norm(h)
print(len(a), len(b))
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag != "equal":
        print(tag, " ".join(a[max(0, i1 - 3):i2 + 3]), "||", " ".join(b[max(0, j1 - 3):j2 + 3]))
