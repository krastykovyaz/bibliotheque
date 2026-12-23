#!/usr/bin/env python3
"""source_clean.json against az.lib.ru (raw/az_1892_94.html, cp1251; «Палата No 6» = anchor 10). Prints every word-level difference after normalising
ё/е, dashes, quotes and spaces."""
import difflib, json, re, html
s = open("raw/az_1892_94.html", "rb").read().decode("cp1251")
a = s.index('<a name="10">'); b = s.index('<a name="11">')
t = html.unescape(re.sub(r"<[^>]+>", " ", s[a:b]))
def norm(x):
    x = x.replace("ё", "е").replace("Ё", "Е").replace("No", "№").replace("--", "—").replace("\xa0", " ")
    x = re.sub(r"[«»“”„\"]", "", x); x = re.sub(r"[—–-]", " ", x)
    return re.findall(r"[\w№]+|[^\w\s]", x)
src = json.load(open("source_clean.json", encoding="utf-8"))
w = norm(" ".join(p for x in src for p in x["paragraphs"]))
z = norm(t)
z = z[z.index("I"): ] if False else z
i0 = next(i for i in range(len(z)) if z[i:i + 4] == w[:4])
z = z[i0:]
sm = difflib.SequenceMatcher(None, w, z, autojunk=False)
n = 0
for op, i1, i2, j1, j2 in sm.get_opcodes():
    if op != "equal":
        n += 1; print(op, "WS:", " ".join(w[max(0, i1 - 4):i2 + 3]), "| AZ:", " ".join(z[max(0, j1 - 4):j2 + 3]))
print(n, "differences;", len(w), "vs", len(z), "tokens")
