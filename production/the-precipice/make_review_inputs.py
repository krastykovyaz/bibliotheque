#!/usr/bin/env python3
"""Writes review/in/chunk_NN.txt for the second readers: every English paragraph of the chunk with its Russian range (full Russian text), and the Russian paragraphs between
ranges shortened to 110 characters (so the reader sees what is omitted). The aligners' differences are listed under their English paragraph with ids."""
import json, os
ru = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
en = json.load(open("raw/en_paras_fixed.json", encoding="utf-8"))
RU = [(k, i) for k, ps in ru.items() for i in range(len(ps))]; EN = [(k, i) for k, ps in en.items() for i in range(len(ps))]
import glob
al = []
for f in sorted(glob.glob("work/align_*.json")): al += json.load(open(f, encoding="utf-8"))["alignment"]
D = json.load(open("review/differences_all.json", encoding="utf-8"))["differences"]
bye = {}
for n, d in enumerate(D):
    if d["en"]: bye.setdefault(d["en"], []).append((n, d))
CUT = [0, 90, 215, 430, 645, 860, 1075, 1290, 1505, 1720, 1935, 2150, 2365, 2580, 2795, 3008]
os.makedirs("review/in", exist_ok=True)
G = lambda s: f"R{s}[{RU[s][0]}.{RU[s][1]}]"
for c in range(len(CUT) - 1):
    out = [f"# CHUNK {c+1:02d}: English paragraphs E{CUT[c]}..E{CUT[c+1]-1}\n"]
    last_end = None
    for g in range(CUT[c], CUT[c + 1]):
        _, a, b, *_ = al[g]; k, i = EN[g]
        if a is not None:
            if last_end is not None and a > last_end + 1:
                out.append(f"  (omitted in English, shortened: R{last_end+1}..R{a-1}, {a-1-last_end} paragraphs)")
                for s in range(last_end + 1, a): out.append(f"    {G(s)} {ru[RU[s][0]][RU[s][1]][:110]}")
            last_end = max(last_end if last_end is not None else -1, b)
        out.append(f"\n## E{g} [{k}.{i}] range {'none' if a is None else f'R{a}..R{b}'}\nEN: {en[k][i]}")
        if a is not None:
            for s in range(a, b + 1): out.append(f"RU {G(s)}: {ru[RU[s][0]][RU[s][1]]}")
        for n, d in bye.get(f"{k}.{i}", []): out.append(f"  DIFF#{n} {d['kind']}: {d['note']} (ru: {d['ru_text']} | en: {d['en_text']})")
    open(f"review/in/chunk_{c+1:02d}.txt", "w", encoding="utf-8").write("\n".join(out) + "\n")
    print(c + 1, len("\n".join(out)))
