#!/usr/bin/env python3
"""Checks a translation file against its source assignment.   check_tr.py A1      (reads tr/A1.txt, tr/jobs.json, source_clean.json)
Format of tr/<job>.txt (see tr/SPEC.md): "== KEY" opens a part; "@name" before a line starts a picture there; every other line is ONE paragraph of the Russian
(heading lines "§ " too), beginning with |X| (the speaker); more |X| marks inside switch the speaker; lines starting with "#" are notes (ignored)."""
import json, re, sys
job = sys.argv[1]
SPK = set("NMPGWYLVBKAUSJOHXEZD")
jobs = json.load(open("tr/jobs.json"))[job]
src = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json"))}
W = r"[^\W\d_]+(?:[-’'][^\W\d_]+)*"
words = lambda s: len(re.findall(W, s))
cur, got, art, bad = None, {}, {}, 0
for ln, line in enumerate(open(f"tr/{job}.txt", encoding="utf-8").read().split("\n"), 1):
    if not line.strip() or line.startswith("#"):
        continue
    if line.startswith("== "):
        cur = line[3:].strip(); got.setdefault(cur, []); art[cur] = art.get(cur, {}); continue
    if line.startswith("@"):
        if not re.fullmatch(r"@[a-z0-9_]+", line.strip()):
            print("BAD marker", ln, line); bad += 1
        art[cur][len(got[cur]) + 1] = line.strip()[1:]; continue
    got[cur].append((ln, line))
for key, a, b in jobs:
    paras = got.get(key, [])
    want = src[key][a - 1:b]
    if len(paras) != len(want):
        print(f"COUNT {key}: translation {len(paras)} paragraphs, source {len(want)}")
        bad += 1
    scene_words, last, scenes = 0, None, []
    marks = art.get(key, {})
    if 1 not in marks:
        print(f"{key}: no @marker before the first paragraph"); bad += 1
    acc = 0
    for i, ((ln, t), ru) in enumerate(zip(paras, want), 1):
        if i in marks:
            if last is not None: scenes.append((last, acc))
            last, acc = marks[i], 0
        if ru.startswith("§ ") != t.startswith("§ "):
            print(f"HEADING mismatch {key} para {i} line {ln}"); bad += 1
        body = t[2:] if t.startswith("§ ") else t
        if not body.lstrip().startswith("|") and not t.startswith("§ "):
            print(f"NO SPEAKER at start: {key} para {i} line {ln}: {t[:50]}"); bad += 1
        for m in re.finditer(r"\|(.)\|", t):
            if m.group(1) not in SPK:
                print(f"BAD speaker {m.group(0)} line {ln}"); bad += 1
        if re.search(r"\|(?!.\|)", re.sub(r"\|.\|", "", t)):
            print(f"stray | line {ln}"); bad += 1
        plain = re.sub(r"\|.\|", " ", t)
        a_, b_ = words(ru), words(plain)
        if a_ > 6 and not 0.8 <= b_ / a_ <= 1.7:
            print(f"LENGTH {key} para {i} line {ln}: RU {a_} EN {b_}")
        # quotes inside a segment that are not the segment's own speech: list for the translator to check
        for seg in re.split(r"\|(.)\|", t)[1:][1::2] if False else []:
            pass
        acc += b_
        segs = re.split(r"\|(.)\|", t)
        for sp, tx in zip(segs[1::2], segs[2::2]):
            if re.search(r"[“\"][^”\"]{25,}[”\"]", tx) and sp in "NMP" and not re.search(r"[“][^”]*[”]\s*$", tx) is None and False:
                pass
            if re.search(r"“[^”]{20,}”", tx):
                print(f"CHECK-QUOTE {key} para {i} line {ln}: quoted speech inside a |{sp}| segment: {tx[:70]}")
    if last is not None: scenes.append((last, acc))
    print(f"{key}: {len(paras)} paragraphs, EN {sum(words(re.sub(r'[|].[|]', ' ', t)) for _, t in paras)} words (RU {sum(words(p) for p in want)}); {len(scenes)} pictures; scene words: {[s[1] for s in scenes]}")
    for name, w in scenes:
        if w > 600: print(f"  LONG scene {name}: {w} words (limit 600)")
        if w < 120: print(f"  short scene {name}: {w} words")
print("OK" if not bad else f"{bad} PROBLEMS")
