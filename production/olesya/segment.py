#!/usr/bin/env python3
"""chapters_ru.json -> segs_ru.json: [{"part","paragraphs"}] with the author's very long paragraphs cut at sentence ends (~130 words)."""
import json, re
ch = json.load(open("chapters_ru.json", encoding="utf-8"))
res, g = [], 0
for c, ps in ch.items():
    out = []
    for p in ps:
        if len(p.split()) <= 140: out.append(p); continue
        sents = re.split(r"(?<=[.!?…»])\s+(?=[«А-ЯЁ—])", p)
        cur, n = [], 0
        for s in sents:
            w = len(s.split())
            if cur and (n + w > 130 or (s.startswith("«") and n > 60)):
                out.append(" ".join(cur)); cur, n = [], 0
            cur.append(s); n += w
        if cur: out.append(" ".join(cur))
    res.append({"part": c, "paragraphs": out})
json.dump(res, open("segs_ru.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for r in res: print(r["part"], len(r["paragraphs"]))
