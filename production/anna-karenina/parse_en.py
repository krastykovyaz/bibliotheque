#!/usr/bin/env python3
"""raw/pg1399.txt (Project Gutenberg #1399, Tolstoy, Anna Karenina, tr. Constance Garnett) -> raw/en_paras.json {"1.I": [paragraphs]}.
Mechanical changes only: line breaks joined, _italics_ marks dropped, "--" -> em dash, Gutenberg wrapper dropped; chapter numbers 1..N -> roman."""
import json, re
def R(n):
    s = ''
    for a, b in [(100,'C'),(90,'XC'),(50,'L'),(40,'XL'),(10,'X'),(9,'IX'),(5,'V'),(4,'IV'),(1,'I')]:
        while n >= a: s += b; n -= a
    return s
t = open("raw/pg1399.txt", encoding="utf-8").read().replace("\r", "")
t = t[t.index("\nPART ONE\n\nChapter 1"):t.index("*** END OF")]
blocks = [b for b in re.split(r"\n\s*\n", t) if b.strip()]
NUM = {"ONE":1,"TWO":2,"THREE":3,"FOUR":4,"FIVE":5,"SIX":6,"SEVEN":7,"EIGHT":8}
part, paras, cur, breaks = 0, {}, None, []
for b in blocks:
    s = " ".join(x.strip() for x in b.strip().split("\n"))
    m = re.fullmatch(r"PART (\w+)", s)
    if m: part = NUM[m.group(1)]; continue
    m = re.fullmatch(r"Chapter (\d+)", s)
    if m: cur = f"{part}.{R(int(m.group(1)))}"; paras[cur] = []; continue
    if re.fullmatch(r"[\s*]+", s): breaks.append(cur); continue
    s = s.replace("_", "").replace("--", "—"); s = re.sub(r"\s+", " ", s).strip()
    paras[cur].append(s)
# Tolstoy's epigraph (Rom. 12:19 / Deut. 32:35); Garnett prints none. Added by us in front of 1.I (King James wording)
paras["1.I"] = ["Vengeance is mine; I will repay."] + paras["1.I"]
json.dump(paras, open("raw/en_paras.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(paras), sum(len(v) for v in paras.values()), "paragraphs", sum(len(p.split()) for v in paras.values() for p in v), "words; breaks", breaks)
from collections import Counter
print(Counter(k.split('.')[0] for k in paras))
