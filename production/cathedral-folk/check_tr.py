#!/usr/bin/env python3
"""check_tr.py tr/NN_<name>.txt ...: for the block NN of blocks.json counts the lines of every chapter against source_clean.json (a block that starts or ends inside a chapter covers only that
range of paragraphs; its header is "== I.5 @129"), checks the speaker codes and quote marks, lists length outliers and untagged dialogue.
Codes: the fixed ones of style_sheet.md plus those in tr/speakers_*.txt (code | NAME | voice description)."""
import glob, json, os, re, sys
src = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
KEYS = list(src)
BL = {b["n"]: b for b in json.load(open("blocks.json"))}
FIXED = set("N T Z A NN V X B TG BZ NA MA D PO DK M W".split())
codes = set(FIXED)
for f in glob.glob("tr/speakers_*.txt"):
    for l in open(f, encoding="utf-8").read().split("\n"):
        if l.count("|") >= 2:
            codes.add(l.split("|")[0].strip())
ok = True
for f in sys.argv[1:]:
    b = BL[int(os.path.basename(f)[:2])]
    a, z = b["from"][0], b["to"][0]
    want = {}
    for k in KEYS[KEYS.index(a):KEYS.index(z) + 1]:
        lo = b["from"][1] if k == a else 1
        hi = b["to"][1] if (k == z and b["to"][1]) else len(src[k])
        want[k] = (lo, hi)
    got, part, first = {}, None, {}
    for line in open(f, encoding="utf-8").read().split("\n"):
        if not line.strip():
            continue
        if line.startswith("== "):
            h = line[3:].split()
            part = h[0]; got[part] = []; first[part] = int(h[1][1:]) if len(h) > 1 else 1; continue
        got[part].append(line)
    if list(got) != list(want):
        ok = False; print("CHAPTERS", list(got), "expected", list(want))
    for p, lines in got.items():
        if p not in want: continue
        lo, hi = want[p]
        if first[p] != lo: ok = False; print("HEADER start", p, first[p], "expected", lo)
        if len(lines) != hi - lo + 1:
            ok = False; print("COUNT", p, "ru", hi - lo + 1, "en", len(lines))
        for n, e in enumerate(lines, lo):
            if n > len(src[p]): break
            r = src[p][n - 1]
            for c in re.findall(r"\|(\w+)\|", e):
                if c not in codes: ok = False; print("BADCODE", p, n, c)
            t = re.sub(r"\|\w+\|", "", e)
            x, y = len(r.split()), len(t.split())
            if x > 8 and not 0.75 <= y / x <= 1.8: print("LEN", p, n, x, y, r[:40], "|", t[:40])
            if r.lstrip().startswith("—") and not re.search(r"\|\w+\|", e) and "“" not in e: print("DIALOGUE-UNTAGGED", p, n, t[:60])
            if "“" in t and not re.search(r"\|\w+\|", e) and r.lstrip().startswith("—"): print("QUOTE-NO-SPEAKER", p, n, t[:60])
            if t.count("“") != t.count("”") and not (r.count("«") != r.count("»")): print("QUOTES", p, n, t[:60])
        print(p, len(lines), "lines; words", sum(len(re.sub(r"\|\w+\|", "", l).split()) for l in lines))
print("OK" if ok else "PROBLEMS")
