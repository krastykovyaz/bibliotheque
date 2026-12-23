#!/usr/bin/env python3
"""Run after apply_review.py. translation_en_martin.json (Martin only) + gaps_ours.py (our translation of what she left out)
-> translation_en.json, and gaps_filled.json (the record of every addition)."""
import json, os
from gaps_ours import P, INS
src = "translation_en_martin.json"
T = json.load(open(src, encoding="utf-8"))
rec = []
for (k, i), t in P.items():
    old = T[k][i]
    assert not old or (k, i) == ("2.VI", 103) or k == "2.VII", (k, i, old)   # verse lines only may replace Martin's (her own words, re-cut)
    T[k][i] = t; rec.append({"chapter": k, "ru_index": i, "type": "paragraph_or_verse_line", "text": t})
for k, i, mode, anchor, t in INS:
    e = T[k][i]
    if anchor is None:
        if e.endswith("”") and t.startswith(" “‘") or (k, i) == ("4.X", 29): pass
        e = e + t
    else:
        assert e.count(anchor) >= 1 and (anchor == "“" or e.count(anchor) == 1), (k, i, anchor, e.count(anchor))
        at = e.index(anchor) + (len(anchor) if mode == "a" else 0)
        e = e[:at] + t + e[at:]
    T[k][i] = e; rec.append({"chapter": k, "ru_index": i, "type": "insert", "text": t.strip()})
empty = [(k, i) for k in T for i, x in enumerate(T[k]) if not x]
json.dump(T, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(rec, open("gaps_filled.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(P), "lines/paragraphs,", len(INS), "inserts, empty left:", empty)
