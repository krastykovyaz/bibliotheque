#!/usr/bin/env python3
"""Splits the Gutenberg #2637 text (Hogarth) into raw/pg/clean.json and prints the length of each chapter against the Russian."""
import re, json
t = open("raw/pg/hogarth.txt", encoding="utf-8-sig").read().replace("\r", "")
t = t.split("*** START OF THE PROJECT GUTENBERG EBOOK YOUTH ***")[1].split("*** END OF THE PROJECT GUTENBERG")[0]
heads = list(re.finditer(r"^([IVXL]+)\. (.+)$", t, flags=re.M))
assert len(heads) == 45, len(heads)
ru = json.load(open("raw/clean.json", encoding="utf-8"))
out = []
for i, h in enumerate(heads):
    body = t[h.end(): heads[i + 1].start() if i < 44 else len(t)]
    paras = [re.sub(r"\s+", " ", p).strip() for p in re.split(r"\n\s*\n", body)]
    paras = [p for p in paras if p]
    out.append({"num": i + 1, "title": h.group(2), "paras": paras})
    a, b = sum(len(p.split()) for p in ru[i]["paras"]), sum(len(p.split()) for p in paras)
    print(i + 1, f"ru {len(ru[i]['paras'])}p {a}w | en {len(paras)}p {b}w | {b / a:.2f}")
    open(f"raw/pg/ch{i + 1:02d}.txt", "w", encoding="utf-8").write("".join(f"[{j}] {p}\n\n" for j, p in enumerate(paras)))
json.dump(out, open("raw/pg/clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
