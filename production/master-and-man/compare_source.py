#!/usr/bin/env python3
"""Word-by-word comparison of source_clean.json with raw/az_0290.html (az.lib.ru, cp1251): prints the differences left after e=yo, dash and quote unification."""
import difflib, html, json, re
def norm(s):
    s = s.lower().replace("ё", "е").replace("…", "...")
    s = re.sub(r"[—–−-]+", " ", s); s = re.sub(r"[«»“”„\"]", " ", s)
    return re.findall(r"\w+", s)
a = [w for x in json.load(open("source_clean.json")) for p in x["paragraphs"] for w in norm(p)]
s = html.unescape(open("raw/az_0290.html", "rb").read().decode("cp1251"))
L = [x.strip() for x in re.sub(r"<[^>]+>", "\n", s).split("\n") if x.strip()]
i = L.index("I")
j = next(k for k in range(i, len(L)) if L[k].startswith("Пролежал Никита в больнице"))
b = [w for l in L[i + 1:j + 1] if not re.fullmatch(r"[IVX]+", l) for w in norm(l)]
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
n = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag != "equal":
        n += 1
        print(tag, " ".join(a[max(0, i1 - 4):i2 + 4]), "||", " ".join(b[max(0, j1 - 4):j2 + 4]))
print(len(a), len(b), n, "differences")
