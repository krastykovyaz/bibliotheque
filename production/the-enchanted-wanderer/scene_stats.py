#!/usr/bin/env python3
"""scene_stats.py art_meta_XX.json  : audio minutes (150 words a minute of English) of every scene of that meta file; warns for scenes over 4.5 or under 1.2 minutes,
for a chapter whose first scene does not start at paragraph 1, and for missing svg files.
art_meta file: [{"name": "07a_slug", "part": "VII", "para": 1, "alt": "...", "focus": [[x,y],[x,y],[x,y]], "fx": "", "caption": "...", "caption_ru": "..."}, ...] in story order."""
import glob, json, os, re, sys
here = os.path.dirname(os.path.abspath(__file__))
words, order = {}, []
for f in sorted(glob.glob(os.path.join(here, "tr/0*.txt"))):
    part, n = None, 0
    for l in open(f, encoding="utf-8"):
        l = l.rstrip("\n")
        if l.startswith("== "):
            part, n = l[3:].strip(), 0; continue
        if not l.strip() or l.startswith("#RU"):
            continue
        n += 1
        words[(part, n)] = len(re.sub(r"\|[A-Z_]+\|", " ", l).split()); order.append((part, n))
idx = {k: i for i, k in enumerate(order)}
for fn in sys.argv[1:]:
    meta = json.load(open(fn, encoding="utf-8"))
    parts = list(dict.fromkeys(m["part"] for m in meta))
    last = max(i for k, i in idx.items() if k[0] == parts[-1])
    marks = [idx[(m["part"], m["para"])] for m in meta] + [last + 1]
    seen = set()
    for m, a, b in zip(meta, marks, marks[1:]):
        w = sum(words[order[i]] for i in range(a, b))
        mins = w / 150
        flag = "  <-- TOO LONG" if mins > 4.5 else ("  <-- very short" if mins < 1.2 else "")
        if m["part"] not in seen and m["para"] != 1: flag += "  <-- first scene of a chapter must start at para 1"
        seen.add(m["part"])
        if not os.path.exists(os.path.join(here, "art", m["name"] + ".svg")): flag += "  (svg missing)"
        for k in ("alt", "focus", "caption", "caption_ru"):
            if k not in m: flag += f"  (no {k})"
        print(f'{m["name"]:34} {m["part"]:>5} p{m["para"]:<4} {mins:4.1f} min{flag}')
    print(len(meta), "scenes;", round(sum(words[order[i]] for i in range(marks[0], marks[-1])) / 150, 1), "min")
