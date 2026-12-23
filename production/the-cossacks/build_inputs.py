#!/usr/bin/env python3
"""The Double: from source_clean.json (the Russian) and tr/*.txt (the English: one paragraph a line, in the order of the Russian; "== I" opens a chapter,
"@name" before a line starts a picture there, "|X|" is a speaker mark, "|2@name#RUSSIAN WORDS|" cuts a long narrator paragraph: the Russian words are where the
Russian text is cut) writes translation_en.json, scenes.json, the English and the Russian voice scripts and (only when missing or incomplete) the Gemini voice tables.
The Russian text is only cut into rows, never changed. Hand-set voices in voices_gemini*.json are never overwritten: a speaker that is already there keeps its entry."""
import glob, json, os, re

P = "The_Cossacks"
SPK = {"N": "NARRATOR", "O": "OLENIN", "V": "VANYUSHA", "E": "UNCLE EROSHKA", "M": "MARYANKA", "L": "LUKASHKA", "U": "USTENKA", "T": "MOTHER ULITA",
       "D": "DADDY ILYA VASILYEVICH", "B": "BELETSKY", "Z": "NAZARKA", "G": "GIRCHIK", "C": "COSSACK OFFICERS", "K": "COSSACKS", "W": "WOMEN AND GIRLS",
       "H": "HIGHLANDERS", "P": "RUSSIAN SOLDIERS AND OFFICERS"}
VOICES = {"NARRATOR": ("Sulafat", "warm, unhurried epic storyteller; calm, clear, with quiet wonder at the mountains and the forest"),
          "OLENIN": ("Orus", "a young, thoughtful, restless Moscow gentleman; earnest, dreamy, hesitant in love"),
          "VANYUSHA": ("Puck", "a cheerful, grumbling, devoted young servant; comic, a little cowardly, loyal"),
          "UNCLE EROSHKA": ("Algenib", "a huge old Cossack hunter, hoarse and boastful, drunken tenderness, rambling, laughing; full of life"),
          "MARYANKA": ("Vindemiatrix", "a proud, strong young Cossack woman; low, calm, scornful, rarely smiling"),
          "LUKASHKA": ("Alnilam", "a handsome young Cossack djigit; confident, laconic, cool, daring"),
          "USTENKA": ("Leda", "a bright, merry, talkative young Cossack girl; quick and teasing"),
          "MOTHER ULITA": ("Gacrux", "a hard, weathered old Cossack mother; sharp, coarse, but warm in hospitality"),
          "DADDY ILYA VASILYEVICH": ("Zubenelgenubi", "a fussy, self-important Cossack cornet; pompous, clerkish, slightly absurd"),
          "BELETSKY": ("Charon", "a worldly Petersburg officer; easy, ironic, charming, a little vain; slips into French"),
          "NAZARKA": ("Fenrir", "a young, simple, rather slow Cossack lad; unsure, boyish"),
          "GIRCHIK": ("Sadaltager", "an old Nogai friend of Eroshka; calm and gruff"),
          "COSSACK OFFICERS": ("Rasalgethi", "a stern Cossack officer, curt, commanding"),
          "COSSACKS": ("Iapetus", "a Cossack man of the stanitsa; plain, rough, matter-of-fact"),
          "WOMEN AND GIRLS": ("Callirrhoe", "a Cossack woman or girl of the village; lively, sing-song"),
          "HIGHLANDERS": ("Umbriel", "a man of another people, a Tatar or Chechen; foreign, guarded"),
          "RUSSIAN SOLDIERS AND OFFICERS": ("Achird", "a Russian soldier or officer of the army; plain and brisk")}
source = json.load(open("source_clean.json", encoding="utf-8"))
KEYS = [x["part"] for x in source]
MARK = re.compile(r"\|(\w)(?:#([^|]*))?\|")

plan = {}
if os.path.exists("scenes_plan.json"):
    for e in json.load(open("scenes_plan.json", encoding="utf-8")):
        plan[(e["part"], e["paragraph"])] = e["art"]
T, rows, ru, scenes, part, art = {}, [], [], [], None, None
srcmap = {x["part"]: x["paragraphs"] for x in source}
for f in sorted(glob.glob("tr/*.txt")):
    for line in open(f, encoding="utf-8").read().split("\n"):
        if not line.strip():
            continue
        if line.startswith("== "):
            part = line[3:].strip(); T[part] = []; continue
        if line.startswith("@"):
            art = line[1:].strip(); continue
        n = len(T[part]) + 1
        ruText = srcmap[part][n - 1]
        ms = list(MARK.finditer(line))
        pieces = []                                   # (code, text, art, anchor)
        if not ms or ms[0].start() > 0:
            pieces.append(("N", line[:ms[0].start()] if ms else line, None, None))
        for i, m in enumerate(ms):
            end = ms[i + 1].start() if i + 1 < len(ms) else len(line)
            pieces.append((m.group(1), line[m.end():end], None, m.group(2)))
        T[part].append(" ".join(t.strip() for _, t, _, _ in pieces if t.strip()))
        at = [0]
        for k, (code, text, a, anc) in enumerate(pieces):
            if k:
                assert anc is not None and ruText.count(anc) == 1, (part, n, anc)
                at.append(ruText.index(anc))
        assert at == sorted(at), (part, n)
        ruPieces = [ruText[a:b].strip() for a, b in zip(at, at[1:] + [len(ruText)])]
        assert "".join("".join(ruPieces).split()) == "".join(ruText.split())
        for k, ((code, text, a, anc), rt) in enumerate(zip(pieces, ruPieces)):
            spk = SPK[code]
            rows.append({"id": len(rows) + 1, "part": part, "paragraph": n, "speaker": spk, "text": text.strip()})
            ru.append({"id": len(rows), "part": part, "paragraph": n, "speaker": spk, "text": rt})
            if k == 0 and (part, n) in plan:
                scenes.append({"id": len(rows), "art": plan[(part, n)]})
assert list(T) == KEYS, list(T)
for x in source:
    assert len(T[x["part"]]) == len(x["paragraphs"]), x["part"]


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
marks = [cumw[s["id"]] for s in scenes] + [cw]
mins = [(s["art"], round((b - a) / 150, 1)) for s, a, b in zip(scenes, marks, marks[1:])]
print("longest scene:", max(m for _, m in mins), "min; shortest:", min(m for _, m in mins), "| scenes over 6 min:", [x for x in mins if x[1] > 6])
