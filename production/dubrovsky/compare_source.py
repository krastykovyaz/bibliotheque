#!/usr/bin/env python3
"""Word-by-word comparison of source_clean.json (Wikisource) with raw/lib_ru_dubrovsky.html (lib.ru, older spelling), per chapter.
Words only (punctuation ignored); prints what differs after ё=е. Most differences are old vs new spelling (lib.ru keeps Pushkin-era forms)."""
import difflib, html, json, re, sys
def norm(s):
    s = s.lower().replace("ё", "е").replace("…", "...")
    s = re.sub(r"[—–−-]", " ", s); s = re.sub(r"[«»“”„\"]", " ", s)
    return re.findall(r"\w+", s)
src = json.load(open("source_clean.json"))
raw = open("raw/lib_ru_dubrovsky.html", encoding="utf-8").read()
raw = raw.split("ТОМ ПЕРВЫЙ", 1)[1]
raw = re.sub(r"<a name=\d+></a><h2>.*?</h2>", lambda m: "\n@@CH@@\n" if "ГЛАВА" in m.group(0) else "\n", raw)
raw = re.sub(r"<[^>]+>", " ", raw)
raw = html.unescape(raw)
chs = raw.split("@@CH@@")[1:]
assert len(chs) == 19, len(chs)
tot = 0
for x, c in zip(src, chs):
    a = [w for p in x["paragraphs"] if not p.startswith("§ ") for w in norm(p)]
    b = norm(c)
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag != "equal":
            tot += 1
            print(x["part"], tag, " ".join(a[max(0, i1 - 3):i2 + 3]), "||", " ".join(b[max(0, j1 - 3):j2 + 3]))
print(tot, "differences")
