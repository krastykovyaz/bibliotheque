#!/usr/bin/env python3
"""check_tr.py [tr/<file>.txt ...]: checks the English lines against raw/units.json (the Russian): one line per paragraph (numbers 1..N of the act), the speaker
codes, the speaker of every speech, the stage directions in parentheses (the same number as in the Russian paragraph), quote marks; lists length outliers."""
import glob, json, re, sys
U = json.load(open("raw/units.json", encoding="utf-8"))
PARTS = ["I", "II", "III", "IV"]
CODES = {"A": "Аркадина", "T": "Треплев", "S": "Сорин", "Z": "Нина", "H": "Шамраев", "P": "Полина Андреевна", "M": "Маша", "G": "Тригорин", "D": "Дорн", "E": "Медведенко",
         "Y": "Яков", "C": "Повар"}
NAME2CODE = {**{v: k for k, v in CODES.items()}, "Голос Аркадиной": "A"}
files = sys.argv[1:] or sorted(glob.glob("tr/0*.txt"))
got, part = {}, None
for f in files:
    for line in open(f, encoding="utf-8").read().split("\n"):
        if not line.strip():
            continue
        if line.startswith("== "):
            part = line[3:].strip(); got[part] = []; continue
        got[part].append(line)
ok = True
for p, lines in got.items():
    us = [u for u in U if u["part"] == p]
    if len(lines) != len(us):
        ok = False; print("COUNT", p, "ru", len(us), "en", len(lines))
    words = 0
    for n, (u, l) in enumerate(zip(us, lines), 1):
        m = re.match(r"(\d+) (.*)$", l)
        if not m or int(m.group(1)) != n:
            ok = False; print("NUMBER", p, n, l[:50]); continue
        e = m.group(2)
        bits = re.split(r"\|(\w)\|", e)
        segs = ([("N", bits[0])] if bits[0].strip() else []) + [(bits[i], bits[i + 1]) for i in range(1, len(bits) - 1, 2)]
        for c, t in segs:
            if c != "N" and c not in CODES:
                ok = False; print("BADCODE", p, n, c)
            if not t.strip():
                ok = False; print("EMPTY SEGMENT", p, n, l[:60])
        spk = {c for c, _ in segs if c != "N"}
        plain = " ".join(t.strip() for _, t in segs)
        words += len(plain.split())
        if u["k"] in ("head", "cast"):
            if not e.startswith("§ "):
                ok = False; print("HEADING", p, n, e[:40])
            continue
        if e.startswith("§ "):
            ok = False; print("UNEXPECTED HEADING", p, n); continue
        if u["k"] == "dir":
            if segs and (len(segs) != 1 or segs[0][0] != "N"):
                ok = False; print("DIR HAS MARKS", p, n, e[:50])
            continue
        want = NAME2CODE[u["name"]]
        if spk != {want}:
            ok = False; print("SPEAKER", p, n, "want", want, "got", spk, e[:50])
        # parentheses: Russian directions in the text, plus the remark
        ru_dirs = len(re.findall(r"\([^()]*\)", u["t"]))
        en_n = sum(1 for c, _ in segs if c == "N")
        if u["k"] == "sp" and u["rem"]:
            if segs[0][0] != "N":
                ok = False; print("REMARK MISSING", p, n, e[:50])
            en_n -= 1
        if en_n != ru_dirs:
            ok = False; print("DIRECTIONS", p, n, "ru", ru_dirs, "en", en_n, e[:60])
        for c, t in segs:
            if c == "N" and not (t.strip().startswith("(") and t.strip().endswith(")") or t.strip().endswith(").")):
                ok = False; print("N SEGMENT NOT IN PARENTHESES", p, n, t[:50])
        a = len(re.sub(r"\([^()]*\)", "", u["t"]).split()); b = len(re.sub(r"\([^()]*\)", "", re.sub(r"\|\w\|", " ", e)).split())
        if a > 12 and not 0.8 <= b / a <= 1.6:
            print("LEN", p, n, a, b, u["t"][:40], "|", e[:40])
        if plain.count("“") != plain.count("”"):
            print("QUOTES", p, n, plain[:60])
    print(p, len(lines), "lines; words", words)
print("OK" if ok else "PROBLEMS")
