#!/usr/bin/env python3
"""Word-by-word comparison of source_clean.json with raw/az_lib_ru_sergius.html (az.lib.ru). Prints the differences left after ё=е, dash and quote unification."""
import difflib, html, json, re
def norm(s):
    s = s.lower().replace("ё", "е").replace("…", "...")
    s = re.sub(r"[—–−-]", " ", s); s = re.sub(r"[«»“”„\"]", " ", s)
    return re.findall(r"\w+|[^\w\s]", s)
a = [w for x in json.load(open("source_clean.json")) for p in x["paragraphs"] if not p.startswith("§ ") for w in norm(p)]
t = open("raw/az_lib_ru_sergius.html", "rb").read().decode("cp1251", "replace")
t = t[t.index("<!--Section Begins-->"):t.index("Оригинал здесь")]
t = re.sub(r"<[^>]+>", " ", t); t = html.unescape(t)
t = t.split("Отец Сергий", 1)[1]
b = [w for w in norm(t) if w not in ("-",)]
b = [w for w in b if not re.fullmatch(r"-+", w)]
if b and b[0] == "i": b = b[1:]
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
n = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag != "equal":
        n += 1; print(tag, " ".join(a[max(0, i1 - 4):i2 + 4]), "||", " ".join(b[max(0, j1 - 4):j2 + 4]))
print(n, "differences;", len(a), len(b), "words")
