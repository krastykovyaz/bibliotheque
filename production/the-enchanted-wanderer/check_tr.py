#!/usr/bin/env python3
"""check_tr.py tr/FILE.txt ...  checks the English translation files against source_clean.json.
File format: "== I" opens a chapter; then one line per Russian paragraph, in order. A line is a row of tagged segments:
  |NARRATOR| text |FLYAGIN| text |COUNT| text     (every line starts with a tag; tags are UPPERCASE words, A-Z and _ only; no two adjacent segments with the same tag)
A line with more than one segment is followed by a line  #RU anchor2 ¦ anchor3 ...  : the exact opening words (copied letter for letter from the Russian paragraph,
at least 3 words or up to the punctuation, unique in the paragraph) of the Russian piece that corresponds to segment 2, 3, ...  (segment 1 starts at the beginning).
A line with one segment needs no #RU line."""
import json, re, sys, os
here = os.path.dirname(os.path.abspath(__file__))
src = {x["part"]: x["paragraphs"] for x in json.load(open(os.path.join(here, "source_clean.json"), encoding="utf-8"))}
TAG = re.compile(r"\|([A-Z][A-Z_]*)\|")
bad = 0
def err(*a):
    global bad; bad += 1; print("ERROR", *a)
for fn in sys.argv[1:]:
    part, n, lines = None, 0, []
    cur = {}
    for ln, line in enumerate(open(fn, encoding="utf-8").read().split("\n"), 1):
        if not line.strip():
            continue
        if line.startswith("== "):
            part = line[3:].strip(); cur[part] = []; assert part in src, part; continue
        cur[part].append((ln, line))
    for part, items in cur.items():
        paras, i = [], 0
        for ln, line in items:
            if line.startswith("#RU "):
                if not paras: err(fn, ln, "#RU before text"); continue
                paras[-1]["ru"] = line[4:]; continue
            paras.append({"ln": ln, "line": line})
        ru = src[part]
        if len(paras) != len(ru):
            err(fn, part, f"{len(paras)} English paragraphs, Russian has {len(ru)}")
        for k, (p, r) in enumerate(zip(paras, ru), 1):
            line = p["line"]
            if not line.startswith("|"):
                err(fn, part, k, "line does not start with a tag"); continue
            bits = TAG.split(line)
            tags, texts = bits[1::2], [t.strip() for t in bits[2::2]]
            if bits[0].strip(): err(fn, part, k, "text before first tag")
            if any(not t for t in texts): err(fn, part, k, "empty segment")
            if any(a == b for a, b in zip(tags, tags[1:])): err(fn, part, k, "adjacent same tags")
            if len(tags) > 1:
                anchors = [a.strip() for a in p.get("ru", "").split("¦")] if p.get("ru") else []
                if len(anchors) != len(tags) - 1: err(fn, part, k, f"{len(tags)} segments need {len(tags)-1} anchors, got {len(anchors)}"); continue
                pos = 0
                for a in anchors:
                    c = r.count(a)
                    if c != 1 or not a: err(fn, part, k, f"anchor found {c}x: {a[:40]!r}"); break
                    j = r.index(a)
                    if j <= pos: err(fn, part, k, f"anchor out of order: {a[:40]!r}"); break
                    pos = j
            elif "ru" in p:
                err(fn, part, k, "#RU line for a one-segment paragraph")
            a, b = len(r.split()), len(re.sub(r"\|[A-Z_]+\|", " ", line).split())
            if a > 12 and not 0.8 <= b / a <= 1.7:
                print("CHECK length", part, k, a, b, "ratio %.2f" % (b / a))
    print(fn, {k: len(v) for k, v in cur.items()}, "checked")
print("ERRORS:", bad)
sys.exit(1 if bad else 0)
