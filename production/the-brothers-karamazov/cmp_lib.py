#!/usr/bin/env python3
"""Compares source_clean.json (wikisource) with raw/lib_paras.json (az.lib.ru) word by word, book by book (normalised: lower case, yo->ye, letters and digits only).
Writes raw/cmp_lib_diffs.json: [{"book", "ws": [words], "lib": [words], "context"}] for every differing stretch."""
import json, re, difflib
ws = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
lib = json.load(open("raw/lib_paras.json", encoding="utf-8"))
def norm(ps): return re.findall(r"[а-яa-z0-9]+", " ".join(p for p in ps if not p.startswith("§")).lower().replace("ё", "е"))
out = []; tot = [0, 0]
for b in [str(i) for i in range(1, 13)] + ["E", "0"]:
    ks = [k for k in ws if k.split(".")[0] == b]
    a = norm([p for k in ks for p in ws[k]]); c = norm([p for k in lib if k.split(".")[0] == b for p in lib[k]])
    tot[0] += len(a); tot[1] += len(c)
    sm = difflib.SequenceMatcher(None, a, c, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag != "equal": out.append({"book": b, "tag": tag, "ws": a[i1:i2], "lib": c[j1:j2], "context": " ".join(a[max(0, i1 - 6):i1]) + " | " + " ".join(a[i2:i2 + 4])})
json.dump(out, open("raw/cmp_lib_diffs.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
big = [d for d in out if len(d["ws"]) > 12 or len(d["lib"]) > 12]
print(tot, len(out), "differing stretches;", len(big), "longer than 12 words")
