#!/usr/bin/env python3
"""Checks tr/*.txt against source_clean.json: python3 tr_check.py tr/01_x.txt [more files]  (no args: all tr files, and a report of missing parts)."""
import glob, json, re, sys
src = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
files = sys.argv[1:] or sorted(glob.glob("tr/[0-9]*.txt"))
seen, bad = [], 0
W = lambda s: len(re.findall(r"[^\W\d_]+(?:[-’'][^\W\d_]+)*", s))
for f in files:
    part, T, titles = None, {}, {}
    for ln, line in enumerate(open(f, encoding="utf-8").read().split("\n"), 1):
        if not line.strip():
            continue
        if line.startswith("== "):
            bits = [b.strip() for b in line[3:].split("|")]
            if len(bits) != 3 or not all(bits):
                print(f, ln, "bad part line", line); bad += 1; continue
            part = bits[0]; T[part] = []; titles[part] = bits[1:]
            continue
        if part is None:
            print(f, ln, "text before the first part"); bad += 1; continue
        if "|" in line or "<<" in line or "*" in line.replace("§ * * *", "") or "[" in line or "  " in line:
            print(f, ln, "forbidden character or double space:", line[:60]); bad += 1
        if re.search(r"[А-Яа-яЁё]", line):
            print(f, ln, "Cyrillic in the English:", line[:60]); bad += 1
        T[part].append(line.strip())
    n_en = 0
    for p, ps in T.items():
        if p not in src:
            print(f, "unknown part", p); bad += 1; continue
        seen.append(p)
        if len(ps) != len(src[p]):
            print(f, p, "paragraph count", len(ps), "!= source", len(src[p])); bad += 1; continue
        for n, (ru, en) in enumerate(zip(src[p], ps), 1):
            if ru.startswith("§ ") != en.startswith("§ "):
                print(f, p, n, "§ mismatch"); bad += 1
            a, b = W(ru), W(en)
            n_en += b
            if a > 10 and not 0.8 <= b / a <= 1.45:
                print(f, p, n, "length ratio", a, b, "|", ru[:40], "|", en[:40]); bad += 1
            if re.search(r'^"|\s"|"\s|"$', en):
                print(f, p, n, "straight quotes"); bad += 1
    print(f, ":", len(T), "parts,", n_en, "EN words")
if not sys.argv[1:]:
    miss = [p for p in src if p not in seen]
    print("missing parts:", len(miss), miss[:10])
print("PROBLEMS:", bad)
