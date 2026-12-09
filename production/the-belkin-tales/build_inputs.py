#!/usr/bin/env python3
"""The Belkin Tales: from source_clean.json (the Russian) and tr/*.txt (the English: one paragraph a line, in the order of the Russian; "== I" opens a part;
an optional "|X|" at the start of a line is the speaker of that paragraph (default: the teller of the tale); "|+|" inside a line cuts the paragraph into
another row of the same speaker, so that a picture can change inside a long paragraph) writes translation_en.json, scenes.json, the English and the Russian
voice scripts and (only when missing or incomplete) the Gemini voice tables. The Russian text is only cut into rows (CUTS), never changed; the only
voice-only change: the section numerals «§ I», «§ II» of «Выстрел» are spoken «Part one», «Part two» / «Часть первая», «Часть вторая».
Hand-set voices in voices_gemini*.json are never overwritten: a speaker that is already there keeps its entry."""
import glob, json, os, re
from scenes_plan import SCENES

P = "The_Belkin_Tales"
SPK = {"ED": "EDITOR", "W": "NEIGHBOUR", "PR": "MRS PROSTAKOVA", "SK": "SKOTININ", "O": "OFFICER", "SI": "SILVIO", "CO": "COUNT", "CS": "COUNTESS",
       "MA": "MASHA", "BU": "BURMIN", "AK": "AKSINYA", "AD": "ADRIAN", "SA": "SAMSON VYRIN", "VA": "VANKA", "NA": "NASTYA", "LI": "LIZA",
       "AL": "ALEXEY", "IV": "IVAN PETROVICH", "MU": "MUROMSKY"}
DEFAULT = {"I": "EDITOR", "II": "OFFICER", "III": "MISS K. I. T.", "IV": "CLERK B. V.", "V": "COUNCILLOR A. G. N.", "VI": "MISS K. I. T."}
VOICES = {"EDITOR": "Sulafat", "NEIGHBOUR": "Schedar", "MRS PROSTAKOVA": "Despina", "SKOTININ": "Alnilam", "OFFICER": "Fenrir", "SILVIO": "Charon", "COUNT": "Orus",
          "COUNTESS": "Kore", "MISS K. I. T.": "Leda", "MASHA": "Aoede", "BURMIN": "Rasalgethi", "CLERK B. V.": "Achird", "AKSINYA": "Gacrux", "ADRIAN": "Algieba",
          "COUNCILLOR A. G. N.": "Sadaltager", "SAMSON VYRIN": "Zubenelgenubi", "VANKA": "Puck", "NASTYA": "Callirrhoe", "LIZA": "Vindemiatrix",
          "ALEXEY": "Iapetus", "IVAN PETROVICH": "Umbriel", "MUROMSKY": "Enceladus", "NARRATOR": "Sulafat"}
SPOKEN = {"§ I": ("Part one.", "Часть первая."), "§ II": ("Part two.", "Часть вторая.")}
source = json.load(open("source_clean.json", encoding="utf-8"))
KEYS = [x["part"] for x in source]
# Russian: a paragraph cut into several rows (the same cuts as the "|+|" of the English): first words of each next piece
from ru_cuts import CUTS

T, rows, part = {}, [], None
for f in sorted(glob.glob("tr/*.txt")):
    for line in open(f, encoding="utf-8").read().split("\n"):
        if not line.strip():
            continue
        if line.startswith("== "):
            part = line[3:].strip(); T[part] = []; continue
        if line.startswith("§ "):
            T[part].append(line); spk = "NARRATOR"; pieces = [SPOKEN[line][0]]
        else:
            m = re.match(r"^\|(\w+)\|", line)
            spk = SPK[m.group(1)] if m else DEFAULT[part]
            text = line[m.end():] if m else line
            T[part].append(re.sub(r"\s*\|\+\|\s*", " ", text).strip())
            pieces = [t.strip() for t in text.split("|+|")]
        for k, t in enumerate(pieces, 1):
            rows.append({"id": len(rows) + 1, "part": part, "paragraph": len(T[part]), "speaker": spk if k == 1 else f"{spk} {k}", "text": t})
assert list(T) == KEYS, list(T)
for x in source:
    assert len(T[x["part"]]) == len(x["paragraphs"]), (x["part"], len(x["paragraphs"]), len(T[x["part"]]))
    for n, (ru, en) in enumerate(zip(x["paragraphs"], T[x["part"]]), 1):
        assert ru.startswith("§ ") == en.startswith("§ "), (x["part"], n)
        a, b = len(ru.split()), len(en.split())
        if a > 8 and not 0.8 <= b / a <= 1.75:
            print("CHECK length", x["part"], n, a, b, ru[:50], "|", en[:50])

ru = []
for x in source:
    for n, text in enumerate(x["paragraphs"], 1):
        spk = [r["speaker"] for r in rows if (r["part"], r["paragraph"]) == (x["part"], n)]
        if text.startswith("§ "):
            pieces = [SPOKEN[text][1]]
        else:
            at = [0]
            for w in CUTS.get((x["part"], n), []):
                assert text.count(w) == 1, (x["part"], n, w)
                at.append(text.index(w))
            assert at == sorted(at), (x["part"], n)
            pieces = [text[a:b].strip() for a, b in zip(at, at[1:] + [len(text)])]
            assert "".join("".join(pieces).split()) == "".join(text.split())
        assert len(pieces) == len(spk), (x["part"], n, len(pieces), len(spk))
        ru += [{"id": len(ru) + i, "part": x["part"], "paragraph": n, "speaker": s, "text": t} for i, (s, t) in enumerate(zip(spk, pieces), 1)]
assert len(ru) == len(rows)

# scenes: (part, paragraph[, row inside the paragraph], art)
first = {}
for r in rows:
    first.setdefault((r["part"], r["paragraph"]), r["id"])
scenes = []
for s in SCENES:
    part_, par, art = s[0], s[1], s[-1]
    k = s[2] if len(s) == 4 else 1
    scenes.append({"id": first[(part_, par)] + k - 1, "art": art})
assert [s["id"] for s in scenes] == sorted(s["id"] for s in scenes), "scenes out of order"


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
base = lambda s: re.sub(r" \d$", "", s)
assert {base(s) for s in used} <= set(VOICES), {base(s) for s in used} - set(VOICES)
for fn in ("voices_gemini_en.json", "voices_gemini.json"):
    have = json.load(open(fn, encoding="utf-8")) if os.path.exists(fn) else {}
    new = {k: {"voice": VOICES[base(k)], "style": ""} for k in sorted(used, key=lambda s: (list(VOICES).index(base(s)), s)) if k not in have}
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
    print(f"  {k:>4}  RU {wr[k]:5}  EN {we[k]:5}  {we[k] / 150:5.1f} min   cumulative {cum / 150:6.1f} min")
cw, cumw = 0, {}
for r in rows:
    cumw[r["id"]] = cw; cw += words(r["text"])
marks = [cumw[s["id"]] for s in scenes] + [cw]
mins = [(s["art"], round((b - a) / 150, 1)) for s, a, b in zip(scenes, marks, marks[1:])]
print("scene minutes:", mins)
print("longest scene:", max(m for _, m in mins), "min; shortest:", min(m for _, m in mins))
