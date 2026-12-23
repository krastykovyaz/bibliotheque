#!/usr/bin/env python3
"""Word-by-word comparison of source_clean.json with the az.lib.ru copy, chapter by chapter (ё=е, dashes and quotes unified). Prints the differences; also paragraph-split differences."""
import difflib, re
import clean_source as c
def norm(s):
    s = s.lower().replace("ё", "е").replace("…", "...")
    s = re.sub(r"[—–−-]", " ", s); s = re.sub(r"[«»“”„\"]", " ", s)
    return re.findall(r"\w+|[^\w\s]", s)
import json
az = c.az_chapters(); il = {x['part']: x['paragraphs'] for x in json.load(open('source_clean.json'))}   # source_clean.json against the az.lib.ru copy
n = 0
for r in c.ROM:
    a = [w for p in az[r] for w in norm(p)]; b = [w for p in il[r] for w in norm(p)]
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag != "equal":
            n += 1
            print(r, tag, "AZ:", " ".join(a[max(0, i1 - 4):i2 + 4]), "|| IL:", " ".join(b[max(0, j1 - 4):j2 + 4]))
print(n, "differences")
