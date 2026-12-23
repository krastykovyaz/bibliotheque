#!/usr/bin/env python3
"""Cuts Juliet Soskice's translation (raw/pg9619.txt) into the 23 parts: en/NN.soskice.txt, one numbered line per line of text,
blank lines kept (stanza breaks), printed line numbers and footnote marks removed, rows of asterisks as "* * *".  Run in this folder."""
import re

L = open("raw/pg9619.txt", encoding="utf-8").read().split("\n")
# 1-based line numbers of the headings that open each part in the e-text
STARTS = [432, 928, 1478, 2030, 2639, 3593, 4414, 4789, 5607, 6322, 6897, 7209, 7561, 8177, 8706, 9182, 9476, 9883, 10036, 10278, 10671, 11097, 11695]
ENDS = STARTS[1:] + [next(i + 1 for i, l in enumerate(L) if l.strip() == "FOOTNOTES:")]
CUT = {4409, 6317, 10029}          # "PART II." etc. stand before the next heading
NOTES = {}
for k, (a, e) in enumerate(zip(STARTS, ENDS), 1):
    stop = min([e - 1] + [c - 1 for c in CUT if a < c < e])
    out = []
    for l in L[a - 1:stop]:
        s = l.rstrip()
        if s.startswith("PART "):
            continue
        s = re.sub(r" {4,}\d+$", "", s)
        s = re.sub(r"\[\d+\]", "", s)
        if re.fullmatch(r"\s*(\*\s*){3,}", s):
            s = "* * *"
        out.append(s)
    # drop the heading lines
    i = 0
    while not out[i].strip() or re.fullmatch(r"\s*(PROLOGUE|EPILOGUE|CHAPTER [IVX]+\.?|[IVX]+)", out[i]) or (i < 8 and out[i] == out[i].upper() and re.search("[A-Z]{3}", out[i])):
        i += 1
    out = out[i:]
    while out and not out[-1].strip():
        out.pop()
    clean = []
    for s in out:
        if s or (clean and clean[-1]):
            clean.append(s)
    open(f"en/{k:02d}.soskice.txt", "w", encoding="utf-8").write("".join(f"{n}\t{s}\n" for n, s in enumerate(clean, 1)))
    print(k, sum(1 for s in clean if s), "|", clean[0], "|", clean[-1])
