#!/usr/bin/env python3
"""Notes from Underground: from source_clean.json (the Russian) and tr/*.txt (the English: one paragraph a line in the order of the Russian; "== I.1" opens a chapter;
"|C|" at the start of a line sets the first speaker, "|C#RUSSIAN WORDS|" later in the line starts a new piece where the Russian is cut; "|2#..|" ... "|5#..|" cut a long
narrator paragraph (NARRATOR 2 ... 5, same voice); "§ " lines are headings, read by the AUTHOR) writes translation_en.json, the English and Russian voice scripts,
scenes.json (from scenes_plan.json: [{"part","paragraph","piece","art"}]) and, only when missing or incomplete, the Gemini voice tables.
The Russian text is only cut into rows, never changed. Hand-set voices in voices_gemini*.json are never overwritten."""
import glob, json, os, re, sys

P = "Notes_from_Underground"
SPK = {"N": "NARRATOR", "2": "NARRATOR 2", "3": "NARRATOR 3", "4": "NARRATOR 4", "5": "NARRATOR 5", "E": "AUTHOR", "G": "THE GENTLEMEN", "S": "SIMONOV", "T": "TRUDOLYUBOV",
       "F": "FERFICHKIN", "Z": "ZVERKOV", "A": "APOLLON", "L": "LIZA", "O": "THE OFFICER", "M": "MADAME", "X": "OTHER VOICE"}
VOICES = {"NARRATOR": ("Charon", "the underground man: bitter, feverish, sarcastic and self-lacerating; confiding, fast when he is carried away, then suddenly small and ashamed"),
          "AUTHOR": ("Sadaltager", "calm, measured, a little formal; reads headings, the note and the epigraph"),
          "THE GENTLEMEN": ("Fenrir", "the imagined readers: smug, jeering, impatient, speaking all at once"),
          "SIMONOV": ("Achird", "an easy, careless acquaintance, embarrassed"), "TRUDOLYUBOV": ("Iapetus", "stolid, matter-of-fact, a little bored"),
          "FERFICHKIN": ("Puck", "a shrill, spiteful little man, sniggering"), "ZVERKOV": ("Orus", "smooth, patronising, an officer sure of himself, drawling"),
          "APOLLON": ("Algenib", "slow, majestic, contemptuous servant"), "LIZA": ("Leda", "a young woman: shy and flat at first, then warm and direct, at the end broken"),
          "THE OFFICER": ("Alnilam", "stolid"), "MADAME": ("Gacrux", ""), "OTHER VOICE": ("Umbriel", "")}
for k in list(SPK.values()):
    if k.startswith("NARRATOR "):
        VOICES[k] = VOICES["NARRATOR"]
source = json.load(open("source_clean.json", encoding="utf-8"))
KEYS = [x["part"] for x in source]
MARK = re.compile(r"\|(\w)(?:#([^|]*))?\|")
srcmap = {x["part"]: x["paragraphs"] for x in source}

T, rows, ru, part = {}, [], [], None
index = {}                                         # (part, paragraph, piece) -> row id
for f in sorted(glob.glob("tr/*.txt")):
    for line in open(f, encoding="utf-8").read().split("\n"):
        if not line.strip():
            continue
        if line.startswith("== "):
            part = line[3:].strip(); T[part] = []; continue
        n = len(T[part]) + 1
        ruText = srcmap[part][n - 1]
        if line.startswith("§ "):
            pieces = [("E", line[2:], None)]
            T[part].append(line.strip())
            ruPieces = [ruText[2:]]
        else:
            ms = list(MARK.finditer(line))
            pieces = []
            if not ms or ms[0].start() > 0:
                pieces.append(("N", line[:ms[0].start()] if ms else line, None))
            for i, m in enumerate(ms):
                end = ms[i + 1].start() if i + 1 < len(ms) else len(line)
                pieces.append((m.group(1), line[m.end():end], m.group(2)))
            T[part].append(" ".join(t.strip() for _, t, _ in pieces if t.strip()))
            at = [0]
            for k, (code, text, anc) in enumerate(pieces):
                if k:
                    assert anc is not None and ruText.count(anc) == 1, (part, n, anc)
                    at.append(ruText.index(anc))
            assert at == sorted(at), (part, n)
            ruPieces = [ruText[a:b].strip() for a, b in zip(at, at[1:] + [len(ruText)])]
            assert "".join("".join(ruPieces).split()) == "".join(ruText.split()), (part, n)
        for k, ((code, text, anc), rt) in enumerate(zip(pieces, ruPieces)):
            assert text.strip() and rt, (part, n, k)
            rows.append({"id": len(rows) + 1, "part": part, "paragraph": n, "speaker": SPK[code], "text": text.strip()})
            ru.append({"id": len(rows), "part": part, "paragraph": n, "speaker": SPK[code], "text": rt})
            index[(part, n, k)] = len(rows)
assert list(T) == KEYS, list(T)
for x in source:
    assert len(T[x["part"]]) == len(x["paragraphs"]), x["part"]

scenes = []
if os.path.exists("scenes_plan.json"):
    for s in json.load(open("scenes_plan.json", encoding="utf-8")):
        scenes.append({"id": index[(s["part"], s["paragraph"], s.get("piece", 0))], "art": s["art"]})
    assert [s["id"] for s in scenes] == sorted(s["id"] for s in scenes), "scenes_plan.json out of order"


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
used = {r["speaker"] for r in rows + ru}
assert used <= set(VOICES), used - set(VOICES)
for fn in ("voices_gemini_en.json", "voices_gemini.json"):
    have = json.load(open(fn, encoding="utf-8")) if os.path.exists(fn) else {}
    new = {k: {"voice": VOICES[k][0], "style": VOICES[k][1]} for k in VOICES if k in used and k not in have}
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
if scenes:
    marks = [cumw[s["id"]] for s in scenes] + [cw]
    mins = [(s["art"], round((b - a) / 150, 1)) for s, a, b in zip(scenes, marks, marks[1:])]
    print("longest scene:", max(m for _, m in mins), "min; shortest:", min(m for _, m in mins), "| scenes over 4.5 min:", [x for x in mins if x[1] > 4.5])
    print("first scene starts at minute", round(cumw[scenes[0]["id"]] / 150, 1))
if "--plan" in sys.argv:         # a listing to plan the scenes: row id, part, paragraph, piece, minute, first words
    with open("plan_listing.txt", "w", encoding="utf-8") as f:
        for r in rows:
            f.write(f"{r['id']}\t{r['part']}\t{r['paragraph']}\t{r['speaker'][:6]}\t{cumw[r['id']] / 150:6.1f}\t{words(r['text'])}\t{r['text'][:110]}\n")
