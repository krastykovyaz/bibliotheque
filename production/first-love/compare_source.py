#!/usr/bin/env python3
"""Word-by-word comparison of source_clean.json with raw/az_lib_ru_first_love.html (az.lib.ru, windows-1251). Prints the differences left after ё=е, dash and quote unification."""
import difflib, json, re
def norm(s):
    s = s.lower().replace("ё", "е").replace("…", "...").replace("&quot;", '"')
    s = re.sub(r"[—–−-]", " ", s); s = re.sub(r"[«»“”„\"]", " ", s); s = re.sub(r"\.\.\.|́", " ", s)
    return re.findall(r"\w+", s)  # words only: punctuation differences between the two copies are not listed
a = [w for x in json.load(open("source_clean.json")) for p in x["paragraphs"] if not p.startswith("§ ") for w in norm(p)]
html = open("raw/az_lib_ru_first_love.html", "rb").read().decode("cp1251", "replace")
html = html.split("<xxx7>")[1].split("<!--------------- Блок ссылок")[0]
html = re.sub(r"<[^>]+>", " ", html).replace("&nbsp;", " ").replace("&quot;", '"').replace("&gt;", ">").replace("&lt;", "<")
html = re.sub(r"(?m)^\s*(?:[IVXL]+|\d+)\s*$", " ", html)      # chapter numbers
b = norm(html)
a = a[a.index("шестнадцать") - 2:] if False else a
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
n = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag != "equal":
        n += 1; print(tag, " ".join(a[max(0, i1 - 4):i2 + 4]), "||", " ".join(b[max(0, j1 - 4):j2 + 4]))
print(n, "differences;", len(a), "vs", len(b), "words")
