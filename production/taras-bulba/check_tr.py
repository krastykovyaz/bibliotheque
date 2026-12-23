#!/usr/bin/env python3
"""check_tr.py: checks tr/*.txt against source_clean.json: each chapter ("== I") has exactly as many lines as the Russian has paragraphs; speaker tags |NAME|;
quotes balanced; length ratio EN/RU. Usage: check_tr.py [chapter ...]"""
import glob, json, re, sys
src = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
T, part = {}, None
for f in sorted(glob.glob("tr/*.txt")):
    for line in open(f, encoding="utf-8").read().split("\n"):
        if not line.strip():
            continue
        if line.startswith("== "):
            part = line[3:].strip(); T[part] = []; continue
        T[part].append(line)
tags = {}
only = sys.argv[1:]
for k, ps in T.items():
    if only and k not in only:
        continue
    ru = src[k]
    if len(ps) != len(ru):
        print(f"{k}: LINES {len(ps)} != RU paragraphs {len(ru)}"); continue
    ew = 0
    for n, (en, r) in enumerate(zip(ps, ru), 1):
        for t in re.findall(r"\|([^|]*)\|", en):
            tags[t] = tags.get(t, 0) + 1
            if not re.fullmatch(r"[A-Z][A-Z_]*", t): print(f"{k} {n}: bad tag |{t}|")
        body = re.sub(r"\|[A-Z_]+\|", " ", en)
        if en.count("|") % 2: print(f"{k} {n}: odd number of |")
        if body.count("“") != body.count("”"): print(f"{k} {n}: unbalanced “ ”")
        if r.lstrip().startswith("—") and "“" not in body: print(f"{k} {n}: RU speech but no quotes")
        a, b = len(r.split()), len(body.split()); ew += b
        if a > 12 and not 0.8 <= b / a <= 1.6: print(f"{k} {n}: ratio {b/a:.2f} ({a} ru, {b} en)")
        if re.search(r"[А-Яа-я]", body): print(f"{k} {n}: Cyrillic left")
    print(f"{k}: ok {len(ps)} paragraphs, RU {sum(len(p.split()) for p in ru)} words, EN {ew} words")
print("tags:", tags)
