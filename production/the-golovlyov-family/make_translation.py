#!/usr/bin/env python3
"""tr/NN.en.txt ("[n] paragraph" blocks, matching tr/NN.ru.txt) -> translation_en.json (same length as source_clean.json), with a check that nothing is missing."""
import json, re

src = json.load(open("source_clean.json", encoding="utf-8"))


def blocks(path):
    s = open(path, encoding="utf-8").read().rstrip("\n")
    return {int(m.group(1)): m.group(2).strip() for m in re.finditer(r"^\[(\d+)\] ?(.*?)(?=\n\s*\n\[\d+\]|\Z)", s, re.M | re.S)}


out = {}
for i, d in enumerate(src, 1):
    ru, en = blocks(f"tr/{i:02d}.ru.txt"), blocks(f"tr/{i:02d}.en.txt")
    assert list(ru) == list(en) == list(range(1, len(ru) + 1)), (d["part"], len(ru), len(en))
    keep = [n for n in ru if ru[n]]                     # empty spacer lines are dropped on both sides
    assert len(keep) == len(d["paragraphs"]), d["part"]
    for n, r in zip(keep, d["paragraphs"]):
        e = en[n]
        assert e, (d["part"], n, "empty")
        for mark in ("* ", "§ "):
            assert r.startswith(mark) == e.startswith(mark), (d["part"], n, mark)
        assert r.count("\n") == e.count("\n") and r.count("*") == e.count("*") and not re.search("[а-яёА-ЯЁ«»]", e), (d["part"], n, e[:80])
        if len(r) > 200 and not 0.8 < len(e) / len(r) < 1.7:
            print("check length", d["part"], n, len(r), len(e))
    out[d["part"]] = [en[n] for n in keep]
json.dump(out, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("translation_en.json:", sum(len(v) for v in out.values()), "paragraphs,", sum(len(p.split()) for v in out.values() for p in v), "words")
