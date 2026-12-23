#!/usr/bin/env python3
"""Word-by-word comparison of source_clean.json with raw/az.html (az.lib.ru, cp1251, 1842 edition) after ё=е, dash and quote unification. Prints what differs."""
import difflib, json, re
def norm(s):
    s = s.lower().replace("ё", "е").replace("…", "...")
    s = re.sub(r"[—–−]|--", " ", s); s = re.sub(r"[«»“”„\"]", " ", s)
    return re.findall(r"\w+|[^\w\s]", s)
src = json.load(open("source_clean.json"))
t = open("raw/az.html", "rb").read().decode("cp1251", "replace")
t = t.split("Редакция 1842 г.", 2)[-1]
paras = [re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", p).replace("&nbsp;", " ")).strip() for p in re.split(r"<dd>", t)]
txt = " ".join(paras)
txt = re.sub(r"<[^>]+>", " ", txt)
a = [w for x in src for p in x["paragraphs"] for w in norm(p)]
b = [w for w in norm(txt)]
# drop the chapter numerals and the footer of the az page
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
n = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag != "equal":
        n += 1
        print(tag, "|", " ".join(a[max(0, i1 - 4):i2 + 4]), "||", " ".join(b[max(0, j1 - 4):j2 + 4])[:300])
print(len(a), len(b), n, "differences")
