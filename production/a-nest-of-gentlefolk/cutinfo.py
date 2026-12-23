#!/usr/bin/env python3
"""cutinfo.py PART PARA [PART PARA ...] : for each Russian paragraph prints the Russian text and the English rows (speaker, text) built from tr/ (¦ pieces are separate rows)
so that you can say where the Russian must be cut. The cuts go into cuts_<block>.json as {"PART PARA": ["start string of piece 2", "start string of piece 3", ...]}:
each start string is an exact substring of the Russian paragraph that occurs ONCE in it (long enough to be unique, e.g. 3-6 words), is the very first words of that piece (a dash of
speech and a quote mark belong to the piece they open), the pieces follow the English rows one for one, in order, and together they are the whole paragraph."""
import glob, json, re, sys
src = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
SP = {}
for f in ["speakers.txt"] + glob.glob("tr/new_speakers_*.txt"):
    for l in open(f, encoding="utf-8"):
        if l.count("|") >= 3:
            SP[l.split("|")[0].strip()] = l.split("|")[1].strip()
T, part = {}, None
for f in sorted(glob.glob("tr/0*.txt")):
    for line in open(f, encoding="utf-8").read().split("\n"):
        if line.startswith("== "): part = line[3:].strip(); T[part] = []
        elif line.strip(): T[part].append(line)
a = sys.argv[1:]
for p, n in zip(a[::2], a[1::2]):
    n = int(n)
    print(f"##### {p} {n}\nRU: {src[p][n-1]}\nEN rows:")
    bits = re.split(r"\|(\w+)\|", T[p][n - 1])
    segs = ([("N", bits[0])] if bits[0].strip() else []) + [(bits[i], bits[i + 1]) for i in range(1, len(bits) - 1, 2)]
    rows = []
    for c, t in segs:
        for j, piece in enumerate(t.split("¦")):
            if j == 0 and rows and rows[-1][0] == c and not rows[-1][2]:
                rows[-1][1] += " " + piece.strip()
            else:
                rows.append([c, piece.strip(), j > 0])
    for k, (c, t, _) in enumerate(rows, 1):
        print(f" {k}. [{SP[c]}] {t}")
    print()
