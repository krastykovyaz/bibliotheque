#!/usr/bin/env python3
"""Checks tr/*.txt against source_clean.json: one line per Russian paragraph (in order), speaker marks, anchors, length ratio, stray characters.
Usage: check_tr.py [file ...]      Line format: see notes/style_sheet.md"""
import glob, json, re, sys
CODES = set("NOVEMLUTDBZGCKWHP")
src = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
MARK = re.compile(r"\|(\w)(?:#([^|]*))?\|")
bad = 0
def err(*a):
    global bad; bad += 1; print("ERROR", *a)
for f in sorted(sys.argv[1:] or glob.glob("tr/*.txt")):
    part, n = None, 0
    for line in open(f, encoding="utf-8").read().split("\n"):
        if not line.strip(): continue
        if line.startswith("== "):
            if part and n != len(src[part]): err(f, part, "paragraphs", n, "!= source", len(src[part]))
            part, n = line[3:].strip(), 0
            if part not in src: err(f, "unknown part", part)
            continue
        n += 1
        if part not in src or n > len(src[part]): err(f, part, n, "more lines than the source"); continue
        ru = src[part][n - 1]
        ms = list(MARK.finditer(line))
        last = -1
        for i, m in enumerate(ms):
            if m.group(1) not in CODES: err(f, part, n, "bad speaker code", m.group(1))
            first = (i == 0 and m.start() == 0)
            if first:
                if m.group(2) is not None: err(f, part, n, "the first piece must not have an anchor")
                continue
            a = m.group(2)
            if not a: err(f, part, n, "mark without #anchor (not the first piece):", line[m.start():m.start() + 30]); continue
            c = ru.count(a)
            if c != 1: err(f, part, n, "anchor found", c, "times:", a[:40]); continue
            pos = ru.index(a)
            if pos <= last: err(f, part, n, "anchors out of order:", a[:30])
            last = pos
        body = MARK.sub(" ", line)
        if re.search("[А-Яа-яЁё]", body): err(f, part, n, "Cyrillic in English text:", re.findall("[А-Яа-яЁё]+", body)[:3])
        if re.search(r'["\']', body.replace("’", "")) : print("WARN straight quotes", f, part, n)
        en, ruw = len(re.findall(r"\w+", body)), len(ru.split())
        if ruw > 12 and not 0.75 <= en / ruw <= 1.9: print("WARN length ratio", f, part, n, "RU", ruw, "EN", en)
    if part and n != len(src[part]): err(f, part, "paragraphs", n, "!= source", len(src[part]))
    elif part: print(f, "last part", part, "ok", n)
sys.exit(1 if bad else 0)
