#!/usr/bin/env python3
"""Compares ru.wikisource (raw/ws_paras.json) with az.lib.ru (raw/ru_paras.json) word by word per chapter (az has chapters 3.XX and 3.XXI as one, numerals shifted after it);
writes raw/source_diffs.json: [chapter, ws words, az words] for every difference of the words (case, dashes, hyphens, e/ё ignored)."""
import json, re, difflib
ws = json.load(open("raw/ws_paras.json", encoding="utf-8")); az = json.load(open("raw/ru_paras.json", encoding="utf-8"))
# az numbering after 3.XX: az 3.XXI = ws 3.XXII, az 3.XXII = ws 3.XXIII
azm = dict(az); azm["3.XX+XXI"] = az["3.XX"]; azm["3.XXII*"] = az["3.XXI"]; azm["3.XXIII*"] = az["3.XXII"]
pairs = {k: k for k in ws if k not in ("3.XX", "3.XXI", "3.XXII", "3.XXIII")}
def words(ps):
    t = " ".join(ps).lower().replace("ё", "е")
    return re.findall(r"[\w'’-]+", t.replace("-", " ")) if False else re.findall(r"\w+", t)
res = []
def cmp(k, W, A):
    sm = difflib.SequenceMatcher(None, W, A, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag != "equal": res.append([k, " ".join(W[max(0,i1-3):i2+3]), " ".join(A[max(0,j1-3):j2+3]), tag])
for k in pairs: cmp(k, words(ws[k]), words(az[k]))
cmp("3.XX+XXI", words(ws["3.XX"] + ws["3.XXI"]), words(az["3.XX"]))
cmp("3.XXII", words(ws["3.XXII"]), words(az["3.XXI"])); cmp("3.XXIII", words(ws["3.XXIII"]), words(az["3.XXII"]))
json.dump(res, open("raw/source_diffs.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(res), "differences")
