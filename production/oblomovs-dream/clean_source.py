#!/usr/bin/env python3
"""raw/p9.html (ilibrary.ru/text/475, Goncharov, Oblomov, Part One, chapter IX "Oblomov's Dream") -> source_clean.json.
Only markup is removed (italics are not kept). FIXES are obvious scanning errors only, each checked against raw/wikisource_check.wiki.
Run with --compare to print differences from the Wikisource copy."""
import html, json, re, sys

FIXES = [("лишенной вымысла действйтельности", "лишенной вымысла действительности"), ("песню без слов..", "песню без слов."),
         ("весь пафос жизни..", "весь пафос жизни."), ("Услыхав.. что", "Услыхав, что"), ("взглянет туда в скажет", "взглянет туда и скажет"),
         ("махнув рукой из новый", "махнув рукой на новый")]
s = open("raw/p9.html", "rb").read().decode("cp1251")
s = s[s.index('id="text"'):s.index('<iframe id="tocFrame"')]
ps = []
for p in re.findall(r"<z\b[^>]*>(.*?)</z>", s, flags=re.S):
    p = html.unescape(re.sub(r"<[^>]+>", "", p)).replace("\xa0", " ").replace(" ", " ")
    p = re.sub(r"\s+", " ", p).strip()
    if p:
        ps.append(p)
used = 0
for a, b in FIXES:
    k = [n for n, p in enumerate(ps) if a in p]
    assert len(k) == 1, (a, k)
    ps[k[0]] = ps[k[0]].replace(a, b); used += 1
assert used == len(FIXES)
for p in ps:
    assert not re.search(r"[A-Za-z{}<>|=]|&#", p), p
# Editorial division of the one chapter into 14 numbered sections (first paragraph of each); the paragraphs themselves are untouched.
STARTS = [1, 35, 77, 112, 134, 149, 177, 206, 227, 264, 280, 346, 415, 446]
KEYS = "I II III IV V VI VII VIII IX X XI XII XIII XIV".split()
assert len(ps) == 468
out = [{"part": k, "paragraphs": ps[a - 1:b - 1], "other_blocks": []} for k, a, b in zip(KEYS, STARTS, STARTS[1:] + [len(ps) + 1])]
if "--compare" in sys.argv:
    w = open("raw/wikisource_check.wiki", encoding="utf-8").read()
    w = w[w.index("}}\n") + 3:w.index("[[Категория")]
    wp = [re.sub(r"\s+", " ", html.unescape(x.replace("&nbsp;", " "))).strip() for x in w.split("\n") if x.strip()]
    N = lambda t: re.sub(r"[\s–—‒-]+", "", t.replace("ё", "е").replace("Ё", "Е").replace("<br>", ""))
    A = [N(p) for p in ps]; B = [N(p) for p in wp]
    print(len(ps), "ilibrary paragraphs;", len(wp), "wikisource lines")
    import difflib
    sm = difflib.SequenceMatcher(None, A, B, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag != "equal":
            for i in range(i1, i2): print("IL", i, ps[i][:300])
            for j in range(j1, j2): print("WS", j, wp[j][:300])
            print("---")
else:
    json.dump(out, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(ps), "paragraphs", sum(len(p.split()) for p in ps), "words;", {x["part"]: len(x["paragraphs"]) for x in out})
