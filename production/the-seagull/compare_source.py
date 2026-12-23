#!/usr/bin/env python3
"""Word-by-word comparison of source_clean.json (Wikisource) with raw/az_lib_ru.html (az.lib.ru, cp1251). Prints the differences that remain after ё=е, dash/quote/bracket unification."""
import difflib, json, re
def norm(s):
    s = s.lower().replace("ё", "е").replace("…", "...")
    s = re.sub(r"[—–−-]+", " ", s); s = re.sub(r"[«»“”„\"()]", " ", s)
    return re.findall(r"\w+|[^\w\s]", s)
a = [w for x in json.load(open("source_clean.json")) for p in x["paragraphs"] for w in norm(p.removeprefix("§ "))]
html = open("raw/az_lib_ru.html", "rb").read().decode("cp1251", "replace")
html = html.split("ДЕЙСТВУЮЩИЕ ЛИЦА", 1)[1].split("Оставить комментарий")[0]
html = re.sub(r"<[^>]+>", " ", html).replace("&nbsp;", " ").replace("&quot;", '"').replace("&gt;", ">").replace("&lt;", "<")
b = norm("Чайка Комедия в четырех действиях Действующие лица " + html)
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
n = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag != "equal":
        n += 1
        print(tag, " ".join(a[max(0, i1 - 4):i2 + 3]), "||", " ".join(b[max(0, j1 - 4):j2 + 3]))
print(n, "differences;", len(a), len(b), "words")
