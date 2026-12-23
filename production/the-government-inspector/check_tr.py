#!/usr/bin/env python3
"""check_tr.py tr/<file>.txt ...: every paragraph of the Russian (raw/units.json) must have exactly one English line, in the same order.
Format of a tr file: "== I" opens an act; then one line per paragraph. Headings and direction paragraphs are plain text (no brackets, no marks;
the epigraph has " // " where the line breaks). A speech or a continued speech starts with the mark of its speaker, |MA| ...; every stage direction in
brackets in the Russian (and the one after the speaker's name) is its own |N| (...) piece in the English, in the same place, and nothing else is
marked |N|. Checks: line counts, the codes, the order of narrator and speaker pieces, the brackets, quotes, length outliers."""
import re, sys
from playlib import *

U = units()
ROM = ["I", "II", "III", "IV", "V"]
by = {a: [u for u in U if u["part"] == a] for a in ROM}
part, got, ok = None, {}, True
for f in sys.argv[1:]:
    for line in open(f, encoding="utf-8").read().split("\n"):
        if not line.strip():
            continue
        if line.startswith("== "):
            part = line[3:].strip(); got[part] = []; continue
        got[part].append(line.rstrip())
for p, lines in got.items():
    us = by[p]
    if len(lines) != len(us):
        ok = False; print("COUNT", p, "ru", len(us), "en", len(lines))
    words = 0
    for n, (u, e) in enumerate(zip(us, lines), 1):
        k = u["k"]
        words += len(re.sub(r"\|[A-Z][A-Z0-9]?\|", "", e).split())
        if e != e.strip() or "  " in e:
            print("SPACES", p, n, e[:50])
        if k in ("speech", "cont"):
            code = LABELS[u["label"]][0]
            segs = parse_en(e)
            if not segs or segs[0][0] is None:
                ok = False; print("NOMARK", p, n, e[:60]); continue
            for c, t in segs:
                if c not in SPK:
                    ok = False; print("BADCODE", p, n, c)
                if c == "N" and not (t.startswith("(") and t.endswith(")") or t.startswith("(") and re.search(r"\)\W*$", t)):
                    ok = False; print("N-NOT-BRACKET", p, n, t[:60])
                if c not in ("N", code):
                    ok = False; print("WRONG-SPEAKER", p, n, "expected", code, "got", c)
            if sum(1 for c, _ in segs if c not in ("N",)) == 0:
                ok = False; print("NO-SPEECH", p, n)
            a, b = [x for x, _ in pieces_ru(u)], [x for x, _ in pieces_en(e, code)]
            if a != b:
                ok = False; print("PIECES", p, n, "ru", "".join(a), "en", "".join(b), "|", e[:70])
            ru_words = len(u["text"].split())
            t = re.sub(r"\|[A-Z][A-Z0-9]?\|", "", e)
            if ru_words > 8 and not 0.8 <= len(t.split()) / (ru_words + len(u.get("rem", "").split())) <= 1.9:
                print("LEN", p, n, ru_words, len(t.split()), u["text"][:40], "|", t[:40])
            if t.count("“") != t.count("”"):
                print("QUOTES", p, n, t[:60])
        else:
            if re.search(r"\|[A-Z][A-Z0-9]?\|", e):
                ok = False; print("MARK-IN-PLAIN", p, n, e[:50])
            if k == "epi" and " // " not in e:
                ok = False; print("EPI-NO-//", p, n)
            if k in ("dir",) and e.startswith("("):
                print("BRACKETS-IN-DIR", p, n, e[:50])
    print(p, len(lines), "lines; words", words)
print("OK" if ok else "PROBLEMS")
