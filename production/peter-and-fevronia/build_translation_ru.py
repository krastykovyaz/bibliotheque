#!/usr/bin/env python3
"""translation_ru.json (our modern Russian translation from the Old Russian) -> source_clean.json, the file the pipeline reads as the Russian
text (PDFs, site). The original stays in source_old_russian.json. Paragraphs are checked to match one for one. Run in this folder."""
import json
old = json.load(open("source_old_russian.json", encoding="utf-8"))
new = json.load(open("translation_ru.json", encoding="utf-8"))
assert [q["part"] for q in old] == list(new)
for q in old:
    a, b = q["paragraphs"], new[q["part"]]
    assert len(a) == len(b), (q["part"], len(a), len(b))
    for n, (x, y) in enumerate(zip(a, b)):
        assert x.startswith("§ ") == y.startswith("§ "), (q["part"], n)
        assert y.count("«") == y.count("»"), (q["part"], n)
json.dump([{"part": p, "paragraphs": v} for p, v in new.items()], open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("source_clean.json:", sum(len(p.split()) for v in new.values() for p in v), "words")
