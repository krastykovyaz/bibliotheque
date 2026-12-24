#!/usr/bin/env python3
"""tr/01.txt … tr/36.txt (one line per paragraph, an optional speaker tag "[X] " in front) -> translation_en.json. Run in this folder."""
import json, re
S = json.load(open("source_clean.json", encoding="utf-8"))
T = {}
for i, x in enumerate(S, 1):
    lines = [re.sub(r"^\[[A-Z0-9]+\] ", "", l.strip()) for l in open(f"tr/{i:02d}.txt", encoding="utf-8").read().strip().split("\n")]
    assert len(lines) == len(x["paragraphs"]), (x["part"], len(lines), len(x["paragraphs"]))
    for n, (a, b) in enumerate(zip(x["paragraphs"], lines), 1):
        assert b and a.startswith("§ ") == b.startswith("§ "), (x["part"], n, a[:40], b[:40])
    T[x["part"]] = lines
json.dump(T, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(T), "parts,", sum(map(len, T.values())), "paragraphs,", sum(len(t.split()) for v in T.values() for t in v), "words")
