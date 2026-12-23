#!/usr/bin/env python3
"""check a reader file: python3 review/check_reader.py review/reader_NN.json (run from the oblomov folder)"""
import json, re, sys
f = sys.argv[1]; d = json.load(open(f, encoding="utf-8"))
n = int(re.search(r"reader_(\d+)", f).group(1))
meta = json.load(open("review/chunks.json"))[n - 1]
al = json.load(open("alignment_machine.json", encoding="utf-8"))[meta["part"]]
ru = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
bad = 0; last = -1; m = len(al["en_units"])
assert set(d["starts"]) == set(meta["chapters"]), "chapters differ"
for k in meta["chapters"]:
    s = d["starts"][k]
    if len(s) != len(ru[k]): print(k, "length", len(s), "!=", len(ru[k])); bad += 1; continue
    for i, v in enumerate(s):
        if not isinstance(v, int) or v < -1 or v >= m: print(k, i, "bad id", v); bad += 1
        elif v >= 0:
            if v < last: print(k, i, "goes back:", v, "after", last); bad += 1
            last = v
for key in ("differences", "ru_fixes", "en_fixes", "summary", "boundary_notes"):
    if key not in d: print("missing key", key); bad += 1
for x in d.get("ru_fixes", []):
    p = ru[x["chapter"]][x["ru_index"]]
    if p.count(x["old"]) != 1: print("ru_fix not unique/found", x); bad += 1
for x in d.get("en_fixes", []):
    t = al["en_units"][x["sentence"]][0]
    if t.count(x["old"]) != 1: print("en_fix not unique/found", x); bad += 1
print("OK" if not bad else f"{bad} problems")
