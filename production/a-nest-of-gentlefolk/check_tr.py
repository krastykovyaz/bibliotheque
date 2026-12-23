#!/usr/bin/env python3
"""check_tr.py tr/<file>.txt [...]: counts lines per chapter against source_clean.json, checks the speaker codes (speakers.txt and tr/new_speakers_*.txt) and quote marks, lists length outliers."""
import glob, json, re, sys
src = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
CODES = {l.split("|")[0].strip() for f in ["speakers.txt"] + glob.glob("tr/new_speakers_*.txt") for l in open(f, encoding="utf-8") if "|" in l}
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
        for c in re.findall(r"\|(\w+)\|", e):
            if c not in CODES: ok = False; print("BADCODE", p, n, c)
        if re.search(r"\|[^|\s]*\s[^|]*\|", re.sub(r"\|\w+\|", "", e)) and False: pass
        t = re.sub(r"\|\w+\|", "", e).replace("¦", "")
        a, b = len(r.split()), len(t.split())
        if a > 8 and not 0.8 <= b / a <= 1.7: print("LEN", p, n, a, b, r[:40], "|", t[:40])
        if r.lstrip().startswith("—") and not re.search(r"\|\w+\|", e) and "“" not in e: print("DIALOGUE-UNTAGGED", p, n, t[:60])
        if "“" in t and not re.search(r"\|\w+\|", e) and "—" in r[:3]: print("QUOTE-NO-SPEAKER", p, n, t[:60])
        # a quote inside a paragraph that has marks, but the quote sits in a narrator piece
        for m in re.finditer(r"(?:^|\|\w+\|)([^|]*)", e):
            pass
        pieces = re.split(r"\|(\w+)\|", e)
        segs = ([("N", pieces[0])] if pieces[0].strip() else []) + [(pieces[i], pieces[i + 1]) for i in range(1, len(pieces) - 1, 2)]
        for c, tx in segs:
            if c == "N" and "“" in tx and re.search(r"“[^”]{12,}”", tx) and "|" in e: print("QUOTE-IN-NARRATOR", p, n, tx[:70])
        if t.count("“") != t.count("”"): print("QUOTES", p, n, t[:60])
        if len(r) > 0 and not t.strip(): ok = False; print("EMPTY", p, n)
    print(p, len(lines), "lines; words", sum(len(re.sub(r"\|\w+\|", "", l).split()) for l in lines))
print("OK" if ok else "PROBLEMS")
