#!/usr/bin/env python3
"""alignment_machine.json -> review/in/chunk_NN.txt: the Russian paragraphs with the English sentences the aligner gave them, for the second readers (chunks of whole chapters, one Part at a time)."""
import json
al = json.load(open("alignment_machine.json", encoding="utf-8"))
ru = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
W = lambda s: len(s.split())
CTX = 25
chunks = []
for part in "1234":
    cur, curw = [], 0
    for k in [k for k in ru if k.startswith(part + ".")]:
        lo, hi = al[part]["windows"][k]
        w = sum(W(p) for p in ru[k]) * (1.0 if hi > lo else 0.3)
        if cur and curw + w > 9500: chunks.append((part, cur)); cur, curw = [], 0
        cur.append(k); curw += w
    chunks.append((part, cur))
meta = []
for n, (part, ks) in enumerate(chunks, 1):
    U = al[part]["en_units"]; out = []
    for k in ks:
        lo, hi = al[part]["windows"][k]
        out.append(f"=== CHAPTER {k}: {len(ru[k])} Russian paragraphs (numbered from 0), {sum(W(p) for p in ru[k])} words. English window (anchor readers): ids {lo}-{hi - 1}" if hi > lo else
                   f"=== CHAPTER {k}: {len(ru[k])} Russian paragraphs (numbered from 0), {sum(W(p) for p in ru[k])} words. The anchor reader found NO English for this chapter; check that (look in the context lines)")
        if hi > lo:
            out.append(f"  (context before the window, not assigned)")
            for j in range(max(0, lo - CTX), lo): out.append(f"  ctx [{j}] {U[j][0]}")
        for i, p in enumerate(ru[k]):
            out.append(f"--- RU {i}: {p}")
            sp = al[part]["spans"][k][i]
            if not sp: out.append("    (no English assigned)")
            for j in sp: out.append(f"    [{j}] {U[j][0]}")
        if hi > lo:
            out.append(f"  (context after the window, not assigned)")
            for j in range(hi, min(len(U), hi + CTX)): out.append(f"  ctx [{j}] {U[j][0]}")
    open(f"review/in/chunk_{n:02d}.txt", "w", encoding="utf-8").write("\n".join(out) + "\n")
    meta.append({"n": n, "part": part, "chapters": ks, "ru_words": sum(W(p) for k in ks for p in ru[k])})
    print(n, part, ks[0], ks[-1], meta[-1]["ru_words"], "RU words")
json.dump(meta, open("review/chunks.json", "w"), indent=1)
