#!/usr/bin/env python3
"""raw/wikisource.wiki -> source_clean.json. Words are not changed; only wiki markup is removed. Run in this folder."""
import re, json, html, difflib, os
FIRST, CHECK = 'Земская больница', 'raw/feb-web.html'
raw = open("raw/wikisource.wiki", encoding="utf-8").read()
body = raw[raw.index(FIRST):]
body = re.split(r"\n</div>|\n==|\n\[\[Категория", body)[0]
body = body.replace("&nbsp;", "\xa0")
assert not re.search(r"\{\{|\[\[|<|''|&\w+;", body)
ps = [re.sub(r"[ \t\r]+", " ", p).strip(" \t\r") for p in body.split("\n") if p.strip()]
def words(t): return re.findall(r"[а-яё]+", t.lower().replace("ё", "е").replace("\u0301", ""))
if CHECK and os.path.exists(CHECK):     # a second copy of the text: compare the words
    il = open(CHECK, "rb").read().decode("cp1251", "replace")
    h, w = words(html.unescape(re.sub(r"<[^>]+>", "", il))), words(" ".join(ps))
    blocks = [b for b in difflib.SequenceMatcher(None, h, w, autojunk=False).get_matching_blocks() if b.size > 5]
    sub = h[max(blocks[0].a - blocks[0].b, 0):blocks[-1].a + blocks[-1].size]
    sub = sub + h[blocks[-1].a + blocks[-1].size:][:max(0, len(w) - blocks[-1].b - blocks[-1].size)]
    print("differences:", [(t, " ".join(sub[a:b]), " ".join(w[c:d])) for t, a, b, c, d in difflib.SequenceMatcher(None, sub, w, autojunk=False).get_opcodes() if t != "equal"])
parts = [{"part": "I", "paragraphs": ps}]
json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(ps), "paragraphs,", len(words(" ".join(ps))), "words")
