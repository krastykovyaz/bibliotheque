#!/usr/bin/env python3
"""Checks tr/*.txt against source_clean.json: one line per Russian paragraph ("§ " lines match), speaker marks, anchors, length ratio.
Marks: |C| at the very start of a line sets the first speaker (no anchor); every later mark is |C#anchor| where the anchor is the exact Russian text (copied from
source_clean.json, punctuation and dashes included) at which that piece starts, occurring exactly once in the Russian paragraph, in increasing order.
Usage: check_tr.py [file ...]"""
import glob, json, re, sys
CODES = set("NEGSTFZALOMX") | set("2345")
src = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
MARK = re.compile(r"\|(\w)(?:#([^|]*))?\|")
bad = 0
for f in sorted(sys.argv[1:] or glob.glob("tr/*.txt")):
    part, n = None, 0
    for line in open(f, encoding="utf-8").read().split("\n"):
        if not line.strip(): continue
        if line.startswith("== "):
            if part and n != len(src[part]): print(f, part, "paragraphs", n, "!= source", len(src[part])); bad += 1
            part, n = line[3:].strip(), 0
            if part not in src: print(f, "unknown part", part); bad += 1; part = None
            continue
        if part is None: continue
        n += 1
        if n > len(src[part]): print(f, part, "too many paragraphs"); bad += 1; continue
        ru = src[part][n - 1]
        if ru.startswith("§ ") != line.startswith("§ "): print(f, part, n, "§ mismatch"); bad += 1
        last = -1
        ms = list(MARK.finditer(line))
        for i, m in enumerate(ms):
            if m.group(1) not in CODES: print(f, part, n, "bad speaker", m.group(1)); bad += 1
            if m.start() == 0 and i == 0:
                if m.group(2) is not None: print(f, part, n, "first mark must not have an anchor"); bad += 1
                continue
            a = m.group(2)
            if not a or ru.count(a) != 1: print(f, part, n, "anchor not found exactly once:", repr(a)[:50], ru.count(a) if a else None); bad += 1; continue
            if ru.index(a) <= last: print(f, part, n, "anchors out of order", a[:30]); bad += 1
            last = ru.index(a)
        if "|" in MARK.sub("", line): print(f, part, n, "stray |"); bad += 1
        en, ruw = len(re.findall(r"\w+", MARK.sub(" ", line))), len(ru.split())
        if ruw > 10 and not 0.8 <= en / ruw <= 1.9: print(f, part, n, "length ratio RU", ruw, "EN", en)
    if part:
        if n != len(src[part]): print(f, part, "paragraphs", n, "!= source", len(src[part])); bad += 1
        else: print(f, part, "ok", n)
sys.exit(1 if bad else 0)
