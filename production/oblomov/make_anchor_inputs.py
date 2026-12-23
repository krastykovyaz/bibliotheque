#!/usr/bin/env python3
"""review/anchor/part_N_en.txt (Hogarth's English of Part N as numbered sentences, paragraph starts marked) + part_N_ru.txt (the Russian chapters: size, first 3 and last 2 paragraphs) for the anchor readers."""
import json
from oblib import sentences
ru = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
en = json.load(open("raw/en_paras.json", encoding="utf-8"))
for part in "1234":
    out, j = [], 0
    for pi, p in enumerate(en[part]):
        for si, s in enumerate(sentences(p)):
            out.append(("¶ " if si == 0 else "  ") + f"[{j}] {s}"); j += 1
    open(f"review/anchor/part_{part}_en.txt", "w", encoding="utf-8").write("\n".join(out) + "\n")
    o = []
    for k in [k for k in ru if k.startswith(part + ".")]:
        ps = ru[k]; w = sum(len(p.split()) for p in ps)
        o.append(f"=== CHAPTER {k}: {len(ps)} paragraphs, {w} words")
        for i in list(range(min(3, len(ps)))): o.append(f"--- first {i}: {ps[i][:420]}")
        for i in range(max(3, len(ps) - 2), len(ps)): o.append(f"--- last {i}: {ps[i][:420]}")
    open(f"review/anchor/part_{part}_ru.txt", "w", encoding="utf-8").write("\n".join(o) + "\n")
    print(part, j, "sentences")
