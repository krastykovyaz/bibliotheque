#!/usr/bin/env python3
"""Ward No. 6: from source_clean.json (the Russian) and tr/*.txt (the English: one paragraph a line, in the order of the Russian; "== I" opens a chapter,
"@name" before a line starts a picture there, "|X|" switches the speaker, text before the first mark is the narrator's) writes translation_en.json, scenes.json,
the English and the Russian voice scripts and (only when missing or incomplete) the Gemini voice tables.
The Russian text is only cut into rows, never changed. Hand-set voices in voices_gemini*.json are never overwritten: a speaker already there keeps its entry."""
import glob, json, os, re, sys
sys.path.insert(0, "../pipeline")
sys.dont_write_bytecode = True
import ru_split
# after a dash a piece that starts with a small letter and follows speech is the author's words (the stock list of verbs is too short for Chekhov)
SUBJ = re.compile(r"(\bон\b|\bона\b|\bони\b|Иван Дмитрич|Андрей Ефимыч|Михаил Аверьяныч|Никита|Хоботов|Дарьюшка|доктор|член управы|воинский|Мойсейка|сортировщик|почтмейстер)")


def _attr(piece):
    body = piece.lstrip(ru_split.DASHES + " ")
    first = " ".join(body.split()[:6])
    return body[:1].islower() and bool(ru_split.ATTR.search(first) or SUBJ.search(first))


ru_split._is_attr = _attr

P = "Ward_No_6"
SPK = {"N": "NARRATOR", "R": "DR RAGIN", "G": "GROMOV", "M": "MIKHAIL AVERYANICH", "K": "NIKITA", "H": "KHOBOTOV", "D": "DARIUSHKA", "S": "SERGEI SERGEICH",
       "J": "MOISEIKA", "P": "THE SORTER", "B": "BOARD MEMBER", "W": "FAIR-HAIRED DOCTOR", "C": "MILITARY COMMANDER"}
VOICES = {"NARRATOR": "Charon", "DR RAGIN": "Algieba", "GROMOV": "Orus", "MIKHAIL AVERYANICH": "Alnilam", "NIKITA": "Rasalgethi", "KHOBOTOV": "Puck",
          "DARIUSHKA": "Vindemiatrix", "SERGEI SERGEICH": "Achird", "MOISEIKA": "Zubenelgenubi", "THE SORTER": "Enceladus", "BOARD MEMBER": "Sadaltager",
          "FAIR-HAIRED DOCTOR": "Algenib", "MILITARY COMMANDER": "Gacrux"}
# paragraphs whose pieces ru_split cannot classify by itself (kind per piece: N the author's words, Q speech); filled in from the MISMATCH report
KINDS = {("V", 8): "NNNNNQNQN", ("XVI", 6): "QNQQNQ"}
source = json.load(open("source_clean.json", encoding="utf-8"))
KEYS = [x["part"] for x in source]

T, rows, scenes, part, art = {}, [], [], None, None
for f in sorted(glob.glob("tr/*.txt")):
    for line in open(f, encoding="utf-8").read().split("\n"):
        if not line.strip():
            continue
        if line.startswith("== "):
            part = line[3:].strip(); T[part] = []; continue
        if line.startswith("@"):
            art = line[1:].strip(); continue
        bits = re.split(r"\|(\w)\|", line)
        segs = ([("N", bits[0])] if bits[0].strip() else []) + [(bits[i], bits[i + 1]) for i in range(1, len(bits) - 1, 2)]
        T[part].append(" ".join(t.strip() for _, t in segs))
        merged = []
        for c, t in segs:
            if merged and merged[-1][0] == c:
                merged[-1][1] += " " + t.strip()
            else:
                merged.append([c, t.strip()])
        for c, t in merged:
            assert t.strip(), (part, line[:40])
            rows.append({"id": len(rows) + 1, "part": part, "paragraph": len(T[part]), "speaker": SPK[c], "text": t})
            if art:
                scenes.append({"id": rows[-1]["id"], "art": art}); art = None
assert list(T) == KEYS, list(T)
for x in source:
    assert len(T[x["part"]]) == len(x["paragraphs"]), (x["part"], len(x["paragraphs"]), len(T[x["part"]]))
    for n, (ru, en) in enumerate(zip(x["paragraphs"], T[x["part"]]), 1):
        a, b = len(ru.split()), len(en.split())
        if a > 8 and not 0.85 <= b / a <= 1.6:
            print("CHECK length", x["part"], n, a, b, ru[:50], "|", en[:50])

ru = ru_split.build(source, rows, kinds=KINDS)


def seq(rr):
    out = {}
    for r in rr:
        out.setdefault((r["part"], r["paragraph"]), []).append(r["speaker"])
    return out


a, b = seq(rows), seq(ru)
bad = [(k, a[k], b.get(k), [r["text"][:50] for r in ru if (r["part"], r["paragraph"]) == k]) for k in a if a[k] != b.get(k)]
for x in bad:
    print("MISMATCH", x)
assert not bad, len(bad)


def dump(o, f):
    json.dump(o, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


dump(T, "translation_en.json")
dump(scenes, "scenes.json")
dump(rows, f"{P}_voice_script.json")
dump(ru, f"{P}_voice_script_ru.json")
with open(f"{P}_voice_script.md", "w", encoding="utf-8") as f:
    cur = None
    for r in rows:
        if r["part"] != cur:
            cur = r["part"]; f.write(f"\n## {cur}\n\n")
        f.write(f"**{r['speaker']}**: {r['text']}\n\n")

# voice tables: made once, then kept; a new speaker is added, an existing entry is never touched
used = {r["speaker"] for r in rows + ru}
assert used <= set(VOICES), used - set(VOICES)
for fn in ("voices_gemini_en.json", "voices_gemini.json"):
    have = json.load(open(fn, encoding="utf-8")) if os.path.exists(fn) else {}
    new = {k: {"voice": VOICES[k], "style": ""} for k in VOICES if k in used and k not in have}
    if new or not have:
        dump({**have, **new}, fn)
        print(fn, "written" if not have else f"added {list(new)}")
    else:
        print(fn, "kept as it is")

W = r"[^\W\d_]+(?:[-’'][^\W\d_]+)*"
words = lambda s: len(re.findall(W, s))
we = {k: sum(words(p) for p in T[k]) for k in KEYS}
wr = {x["part"]: sum(words(p) for p in x["paragraphs"]) for x in source}
print("RU words", sum(wr.values()), "| EN words", sum(we.values()), "| about", round(sum(we.values()) / 150), "min at 150 wpm | paragraphs", sum(map(len, T.values())),
      "| rows", len(rows), len(ru), "| scenes", len(scenes), "| pictures", len({s["art"] for s in scenes}))
cum = 0
for k in KEYS:
    cum += we[k]
    print(f"  {k:>5}  RU {wr[k]:5}  EN {we[k]:5}  {we[k] / 150:5.1f} min   cumulative {cum / 150:6.1f} min")
cw, cumw = 0, {}
for r in rows:
    cumw[r["id"]] = cw; cw += words(r["text"])
marks = [cumw[s["id"]] for s in scenes] + [cw]
mins = [(s["art"], round((b - a) / 150, 1)) for s, a, b in zip(scenes, marks, marks[1:])]
print("scene minutes:", mins)
print("longest scene:", max(m for _, m in mins), "min; shortest:", min(m for _, m in mins))
