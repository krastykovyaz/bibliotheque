#!/usr/bin/env python3
"""tr/NN.en.txt ("[n] paragraph" blocks, one per paragraph of source_clean.json) -> translation_en.json, with a check that nothing is missing."""
import json, re

src = json.load(open("source_clean.json", encoding="utf-8"))
out = {}
for i, d in enumerate(src, 1):
    s = open(f"tr/{i:02d}.en.txt", encoding="utf-8").read().strip()
    got = [(int(m.group(1)), m.group(2).strip()) for m in re.finditer(r"^\[(\d+)\] (.*?)(?=\n\s*\n\[\d+\] |\Z)", s, re.M | re.S)]
    assert [n for n, _ in got] == list(range(1, len(d["paragraphs"]) + 1)), (d["part"], len(got), len(d["paragraphs"]))
    for (n, e), r in zip(got, d["paragraphs"]):
        for mark in ("* ", "§ "):
            assert r.startswith(mark) == e.startswith(mark), (d["part"], n, mark)
        assert r.count("\n") == e.count("\n") and r.count("*") == e.count("*") and not re.search("[а-яёА-ЯЁ«»]", e), (d["part"], n, e[:80])
    out[d["part"]] = [e for _, e in got]
json.dump(out, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("translation_en.json:", sum(len(v) for v in out.values()), "paragraphs,", sum(len(p.split()) for v in out.values() for p in v), "words")
