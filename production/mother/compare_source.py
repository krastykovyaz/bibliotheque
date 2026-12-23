#!/usr/bin/env python3
"""Word-by-word comparison of source_clean.json (ru.wikisource) with raw/libru.html (az.lib.ru, the same Nauka text, other scan): prints differing word runs."""
import json, re, difflib, html as H, sys
S = json.load(open("source_clean.json"))
raw = open("raw/libru.html", encoding="utf-8").read()
paras = []
for line in raw.split("\n"):
    if line.startswith("<dd>"):
        t = H.unescape(re.sub(r"<[^>]+>", "", line)).replace("\xa0", " ")
        t = re.sub(r"\s+", " ", t).strip().replace("--", "—")
        if t: paras.append(t)
norm = lambda w: re.sub(r"[^\w]", "", w.lower().replace("ё", "е"))
a = [norm(w) for x in S for p in x["paragraphs"] for w in p.split() if norm(w)]
aw = [w for x in S for p in x["paragraphs"] for w in p.split() if norm(w)]
b = [norm(w) for p in paras for w in p.split() if norm(w)]
bw = [w for p in paras for w in p.split() if norm(w)]
print(len(a), len(b), file=sys.stderr)
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
n = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == "equal": continue
    n += 1
    print(f"{tag}: WS[{' '.join(aw[max(0,i1-4):i1])} <<{' '.join(aw[i1:i2])}>> {' '.join(aw[i2:i2+3])}] LIB[<<{' '.join(bw[j1:j2])}>>]")
print(n, "diffs", file=sys.stderr)
