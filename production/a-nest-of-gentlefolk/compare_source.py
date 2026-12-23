#!/usr/bin/env python3
"""Compares source_clean.json (ru.wikisource.org) with raw/lib_nest.html (az.lib.ru, cp1251): paragraph counts per chapter, then a word-by-word diff
after ё=е, dash and quote unification. Prints only the differences. Run in this folder."""
import difflib, html, json, re, sys
def norm(s):
    s = s.lower().replace("ё", "е").replace("…", "...").replace("’", "'")
    s = re.sub(r"[—–−-]", " ", s); s = re.sub(r"[«»“”„\"]", " ", s)
    return re.findall(r"\w+|[^\w\s]", s)
l = open("raw/lib_nest.html", "rb").read().decode("cp1251", "replace")
i = l.find("Весенний, светлый день")
l = l[i:]
j = l.find("Проходили годы") if False else len(l)
# chapter headings are <p>\nROMAN\n</p> blocks
chunks = re.split(r'<p\s*>\s*(?:[IVXL]+|ЭПИЛОГ|Эпилог)\s*</p>', l)
src = json.load(open("source_clean.json", encoding="utf-8"))
def paras(c):
    c = re.split(r'<!-+\s*Section|<noindex|<small>\s*<I>Примечан|Примечания', c)[0] if False else c
    ps = re.split(r'<dd>', c)
    out = []
    for p in ps:
        t = re.sub(r"<[^>]+>", "", p); t = html.unescape(t).replace("\xa0", " ")
        t = re.sub(r"\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\}", "", t); t = re.sub(r"\{[^}]*\)\s*\.\s*\}", "", t)
        t = re.sub(r"\s+", " ", t).strip()
        if t: out.append(t)
    return out
chap = [paras(c) for c in chunks]
print(len(chap), "lib chunks;", len(src), "wiki parts")
chap = chap[:len(src)]
tot = 0
for x, c in zip(src, chap):
    a = [w for p in x["paragraphs"] for w in norm(p)]; b = [w for p in c for w in norm(p)]
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    d = [(t, i1, i2, j1, j2) for t, i1, i2, j1, j2 in sm.get_opcodes() if t != "equal"]
    print(x["part"], "paras wiki", len(x["paragraphs"]), "lib", len(c), "words", len(a), len(b), "diffs", len(d))
    for t, i1, i2, j1, j2 in d:
        print("   ", t, "|", " ".join(a[max(0, i1 - 5):i2 + 5]), "||", " ".join(b[max(0, j1 - 5):j2 + 5]))
