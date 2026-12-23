#!/usr/bin/env python3
"""alignment_machine.json -> review/in/chunk_NN.txt: the Russian paragraphs with the English sentences the aligner gave them, for the second readers."""
import json, re
al = json.load(open("alignment_machine.json", encoding="utf-8"))
ru = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
W = lambda s: len(s.split())
chunks, cur, curw = [], [], 0
for k in ru:
    w = sum(W(p) for p in ru[k])
    if cur and curw + w > 16000: chunks.append(cur); cur, curw = [], 0
    cur.append(k); curw += w
chunks.append(cur)
for n, ks in enumerate(chunks, 1):
    out = []
    for k in ks:
        out.append(f"=== CHAPTER {k}: {len(ru[k])} Russian paragraphs (numbered from 0), {len(al[k]['en_units'])} English sentences (ids [j], from 0)")
        for i, p in enumerate(ru[k]):
            out.append(f"--- RU {i}: {p}")
            sp = al[k]["spans"][i]
            if not sp: out.append("    (no English assigned)")
            for j in sp: out.append(f"    [{j}] {al[k]['en_units'][j][0]}")
    open(f"review/in/chunk_{n:02d}.txt", "w", encoding="utf-8").write("\n".join(out) + "\n")
    print(n, ks[0], ks[-1], sum(W(p) for k in ks for p in ru[k]), "RU words")
json.dump(chunks, open("review/chunks.json", "w"))
