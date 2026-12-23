#!/usr/bin/env python3
"""Checks tr/*.txt against source_clean.json: one line per Russian paragraph, speaker marks, length ratio. Usage: check_tr.py [file ...]"""
import glob, json, re, sys
CODES = set("NGPSBDWTMCXY")
src = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
MARK = re.compile(r"\|(\w)\|")
bad = 0
for f in sorted(sys.argv[1:] or glob.glob("tr/*.txt")):
    part, n = None, 0
    for line in open(f, encoding="utf-8").read().split("\n"):
        if not line.strip(): continue
        if line.startswith("== "):
            if part and n != len(src[part]): print(f, part, "paragraphs", n, "!= source", len(src[part])); bad += 1
            part, n = line[3:].strip(), 0; assert part in src, part; continue
        n += 1
        ru = src[part][n - 1] if n <= len(src[part]) else ""
        for m in MARK.finditer(line):
            if m.group(1) not in CODES: print(f, part, n, "bad speaker", m.group(1)); bad += 1
        if re.search(r"[А-Яа-яЁё]", line): print(f, part, n, "Cyrillic left"); bad += 1
        if re.search(r'(?<![\w])"|--', line): print(f, part, n, "straight quote or double hyphen"); bad += 1
        en, ruw = len(re.findall(r"\w+", MARK.sub(" ", line))), len(ru.split())
        if ruw > 12 and not 0.8 <= en / ruw <= 1.6: print(f, part, n, "length ratio", ruw, en)
    if part:
        if n != len(src[part]): print(f, part, "paragraphs", n, "!= source", len(src[part])); bad += 1
        else: print(f, part, "ok", n)
print("PROBLEMS" if bad else "all ok")
