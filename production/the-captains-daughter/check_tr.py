#!/usr/bin/env python3
"""check_tr.py tr/<file>.txt: counts lines per chapter against source_clean.json, checks the speaker codes and quote marks, lists length outliers
and quoted lines that carry no speaker mark (to be looked at: Grinyov's own quoted words are the narrator's and need none)."""
import json, re, sys
src = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
CODES = set("NSMCVWIPZKGFRBYHDXLAEQUO")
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
        if t.count("“") != t.count("”"): print("QUOTES", p, n, t[:60])
        if re.search(r"\|\w\|\s*\|\w\|", e): print("EMPTYMARK", p, n)
        if n > 4 and r.lstrip().startswith("—") and not re.search(r"\|[A-Z]\|", e): print("DIALOGUE-UNTAGGED", p, n, t[:60])
        if n > 4 and "“" in e and "«" in r and not re.search(r"\|[A-Z]\|", e): print("QUOTE-NO-MARK(check)", p, n, t[:70])
    print(p, len(lines), "lines; words", sum(len(re.sub(r"\|\w\|", "", l).split()) for l in lines))
print("OK" if ok else "PROBLEMS")
