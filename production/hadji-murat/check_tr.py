#!/usr/bin/env python3
"""check_tr.py tr/<file>.txt ...: counts lines per chapter against source_clean.json, checks the speaker codes (tr/speakers.txt = global, tr/speakers_<block>.txt = the file's own)
and quote marks, lists length outliers and dialogue lines without a speaker mark."""
import glob, json, os, re, sys
src = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}


def load_spk(f):
    d = {}
    if os.path.exists(f):
        for l in open(f, encoding="utf-8").read().split("\n"):
            if "|" in l and not l.startswith("#"):
                c, name = [x.strip() for x in l.split("|")[:2]]
                d[c] = name
    return d


G = load_spk("tr/speakers.txt")
ok = True
for f in sys.argv[1:]:
    local = {**G, **load_spk(f.replace("tr/0", "tr/speakers_0").replace(".txt", ".txt")) } if False else None
    m = re.match(r"tr/(\d\d)_", f)
    spk = {**G, **(load_spk(f"tr/speakers_{m.group(1)}.txt") if m else {})}
    part, got = None, {}
    for line in open(f, encoding="utf-8").read().split("\n"):
        if not line.strip():
            continue
        if line.startswith("== "):
            part = line[3:].strip(); got[part] = []; continue
        got[part].append(line)
    for p, lines in got.items():
        ru = src[p]
        if len(lines) != len(ru):
            ok = False; print("COUNT", p, "ru", len(ru), "en", len(lines))
        for n, (r, e) in enumerate(zip(ru, lines), 1):
            for c in re.findall(r"\|(\w)\|", e):
                if c not in spk: ok = False; print("BADCODE", p, n, c)
            t = re.sub(r"\|\w\|", "", e)
            a, b = len(r.split()), len(t.split())
            if a > 8 and not 0.8 <= b / a <= 1.7: print("LEN", p, n, a, b, r[:40], "|", t[:40])
            if r.lstrip().startswith("—") and not re.search(r"\|\w\|", e): print("DIALOGUE-UNTAGGED", p, n, t[:60])
            if "“" in t and not re.search(r"\|\w\|", e): print("QUOTE-UNTAGGED", p, n, t[:60])
            if re.search(r"\|N\|\s*[“]", e) and False: pass
            if t.count("“") != t.count("”"): ok = False; print("QUOTES", p, n, t[:60])
            if "|" in re.sub(r"\|\w\|", "", e): ok = False; print("BADBAR", p, n)
        print(p, len(lines), "lines; words", sum(len(re.sub(r"\|\w\|", "", l).split()) for l in lines))
print("OK" if ok else "PROBLEMS")
