#!/usr/bin/env python3
"""check_tr.py tr/<file>.txt: counts lines per chapter against source_clean.json, checks the speaker codes and quote marks, lists length outliers."""
import json, re, sys
from speakers import SPK
src = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
CODES = set(SPK)
part, got, ok = None, {}, True
for f in sys.argv[1:]:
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
            if c not in CODES: ok = False; print("BADCODE", p, n, c)
        t = re.sub(r"\|\w\|", "", e)
        a, b = len(r.split()), len(t.split())
        if a > 8 and not 0.8 <= b / a <= 1.7: print("LEN", p, n, a, b, r[:40], "|", t[:40])
        if r.lstrip().startswith("—") and not re.search(r"\|\w\|", e) and "“" not in e: print("DIALOGUE-UNTAGGED", p, n, t[:60])
        if "“" in t and not re.search(r"\|[A-Z]\|", e) and re.search(r"[—«]", r): print("QUOTE-NO-SPEAKER", p, n, t[:60])
        if t.count("“") != t.count("”"): print("QUOTES", p, n, t[:60])
        # a quotation after |N| (narrator) that is clearly speech: a quoted stretch of 6+ words sitting in a narrator segment
        segs = re.split(r"\|(\w)\|", e)
        pieces = [("N", segs[0])] + [(segs[i], segs[i + 1]) for i in range(1, len(segs) - 1, 2)]
        for c, txt in pieces:
            if c == "N" and re.search(r"“[^”]{40,}”", txt): print("NARRATOR-QUOTE", p, n, re.search(r"“[^”]{40,}”", txt).group(0)[:70])
    print(p, len(lines), "lines; words", sum(len(re.sub(r"\|\w\|", "", l).split()) for l in lines))
missing = [k for k in src if k not in got]
print("OK" if ok else "PROBLEMS")
