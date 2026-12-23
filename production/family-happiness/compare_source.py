#!/usr/bin/env python3
"""Word-by-word comparison of source_clean.json (Wikisource) with az.lib.ru (raw/az39.html). Prints the differences left after ё=е, dash and quote unification.
  compare_source.py [az.json]   (az.json: chapters of az.lib.ru, made by the helper that splits raw/az39.html)"""
import difflib, html, json, re, sys
def norm(s):
    s = s.lower().replace("ё", "е").replace("…", "...")
    s = re.sub(r"[—–−-]+", " ", s).replace("гг", "гг"); s = re.sub(r"[«»“”„\"]", " ", s)
    return re.findall(r"\w+", s)
s = open("raw/az39.html", encoding="utf-8").read()
t = s[s.find("Часть первая"):]
t = re.sub(r"<br\s*/?>|</p>|</dd>|<dd>|<p[^>]*>|</div>|</li>", "\n", t)
t = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\xa0", " ")
lines = [x.strip() for x in t.split("\n") if x.strip()]
end = next(n for n, x in enumerate(lines) if x.startswith("Оценка") or x.startswith("Связаться") or x == "очень хорошо")
lines = lines[:end]
az = {}; cur = None
for x in lines:
    if x in ("Часть первая", "Часть вторая"): continue
    if re.fullmatch(r"[IVX]+", x): cur = x; az[cur] = []; continue
    az[cur].append(x)
src = json.load(open("source_clean.json", encoding="utf-8"))
tot = 0
for c in src:
    k = c["part"].split(".")[1]
    a = [w for p in c["paragraphs"] for w in norm(p)]
    b = [w for p in az[k] for w in norm(p)]
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    print("==", c["part"], len(c["paragraphs"]), "paragraphs vs az", len(az[k]), "| words", len(a), len(b))
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag != "equal":
            tot += 1
            print(" ", tag, " ".join(a[max(0, i1 - 4):i2 + 4]), "||", " ".join(b[max(0, j1 - 4):j2 + 4]))
print(tot, "differences")
