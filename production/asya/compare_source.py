#!/usr/bin/env python3
"""Word-by-word comparison of source_clean.json with raw/az_asya.html (az.lib.ru, cp1251). Prints the differences that remain after ё=е, dash/quote/ellipsis unification."""
import difflib, html, json, re
def norm(s):
    s = s.lower().replace("ё", "е").replace("…", "...")
    s = re.sub(r"[—–−-]", " ", s); s = re.sub(r"[«»“”„\"]", " ", s)
    return re.findall(r"\w+|[^\w\s]", s)
a = [w for x in json.load(open("source_clean.json")) for p in x["paragraphs"] for w in norm(p)]
t = open("raw/az_asya.html", "rb").read().decode("cp1251", "replace")
t = t.split("<!----------- Собственно произведение ------------>")[-1] if "Собственно произведение" in t else t
t = re.sub(r"<[^>]+>", " ", t); t = html.unescape(t)
i = t.index("Мне было тогда лет двадцать пять"); j = t.index("Впрочем, я должен сознаться")
j = t.index("\n", t.index("утешался", j)) if "утешался" in t[j:] else len(t)
b = norm(t[i:j])
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
n = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag != "equal":
        n += 1
        print(tag, " ".join(a[max(0, i1 - 3):i2 + 3]), "||", " ".join(b[max(0, j1 - 3):j2 + 3]))
print(len(a), "words in source_clean,", len(b), "in lib.ru,", n, "differences")
