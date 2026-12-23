#!/usr/bin/env python3
"""The Kreutzer Sonata: from source_clean.json (the Russian) and tr/*.txt (the English: one paragraph a line, in the order of the Russian; "== I" opens a part,
"|X|" switches the speaker, text before the first mark is the frame narrator's; "§ " marks a heading line (the epigraph)) and scenes_plan.json (where a picture starts)
writes translation_en.json, scenes.json, the English and the Russian voice scripts and (only when missing or incomplete) the Gemini voice tables.
The Russian text is only cut into rows, never changed. Hand-set voices in voices_gemini*.json are never overwritten: a speaker already there keeps its entry."""
import glob, json, os, re, sys
sys.path.insert(0, "../pipeline")
sys.dont_write_bytecode = True
import ru_split

P = "The_Kreutzer_Sonata"
SPK = {"N": "NARRATOR", "P": "POZDNYSHEV", "L": "LAWYER", "D": "LADY", "M": "MERCHANT", "C": "CLERK", "W": "WIFE", "T": "TRUKHACHEVSKY", "K": "DOCTOR", "X": "OTHER"}
VOICES = {"NARRATOR": "Charon", "POZDNYSHEV": "Algenib", "LAWYER": "Puck", "LADY": "Gacrux", "MERCHANT": "Zubenelgenubi", "CLERK": "Achird", "WIFE": "Vindemiatrix",
          "TRUKHACHEVSKY": "Sadaltager", "DOCTOR": "Rasalgethi", "OTHER": "Laomedeia"}
# Russian paragraphs the automatic cut cannot place: the strings at which a new piece starts (the speakers come from the English rows)
CUTS = json.load(open("cuts.json", encoding="utf-8")) if os.path.exists("cuts.json") else {}
CUTS = {tuple([k.split("|")[0], int(k.split("|")[1])]): v for k, v in CUTS.items()}
source = json.load(open("source_clean.json", encoding="utf-8"))
KEYS = [x["part"] for x in source]

T, rows, part = {}, [], None
for f in sorted(glob.glob("tr/*.txt")):
    for line in open(f, encoding="utf-8").read().split("\n"):
        if not line.strip():
            continue
        if line.startswith("== "):
            part = line[3:].strip(); T[part] = []; continue
        if line.startswith("§ "):
            T[part].append(line); segs = [("N", line[2:])]
        else:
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
            rows.append({"id": len(rows) + 1, "part": part, "paragraph": len(T[part]), "speaker": SPK[c], "text": t})
assert list(T) == KEYS, list(T)
for x in source:
    assert len(T[x["part"]]) == len(x["paragraphs"]), (x["part"], len(x["paragraphs"]), len(T[x["part"]]))
    for n, (ru, en) in enumerate(zip(x["paragraphs"], T[x["part"]]), 1):
        assert ru.startswith("§ ") == en.startswith("§ "), (x["part"], n)

# ---- scenes: scenes_plan.json = [[part, paragraph, art], ...] -> the first row of that paragraph starts the picture
first = {}
for r in rows:
    first.setdefault((r["part"], r["paragraph"]), r["id"])
plan = json.load(open("scenes_plan.json", encoding="utf-8")) if os.path.exists("scenes_plan.json") else []
scenes = [{"id": first[(p, n)], "art": a} for p, n, a in plan]
assert [s["id"] for s in scenes] == sorted(s["id"] for s in scenes), "scenes_plan.json must be in text order"

# ---- Russian: cut where the speaker changes; the speakers are those of the English rows of the same paragraph
by = {}
for r in rows:
    by.setdefault((r["part"], r["paragraph"]), []).append(r["speaker"])
norm = ru_split.norm
ru, warn, todo = [], [], []
for x in source:
    for n, text in enumerate(x["paragraphs"], 1):
        key = (x["part"], n)
        spk = by[key]
        if text.startswith("§ "):
            pieces = [text[2:]]
        elif len(spk) == 1:
            pieces = [text]
        elif key in CUTS:
            at = [0] + [text.index(w) for w in CUTS[key]]
            assert all(text.count(w) == 1 for w in CUTS[key]), key
            pieces = [text[a:b] for a, b in zip(at, at[1:] + [len(text)])]
        else:
            pk = ru_split.cut(text)
            fixed = []
            for k, t in pk:                      # a piece without a letter goes to the previous one
                if fixed and not any(c.isalnum() for c in t):
                    fixed[-1] = (fixed[-1][0], fixed[-1][1] + t)
                else:
                    fixed.append((k, t))
            if len(fixed) == len(spk):
                pieces = [t for _, t in fixed]
            else:
                m = []
                for k, t in fixed:
                    if m and m[-1][0] == k:
                        m[-1] = (k, m[-1][1] + t)
                    else:
                        m.append((k, t))
                dash = text.startswith("—")
                want = ["N" if (s == "NARRATOR" or (not dash and s == "POZDNYSHEV")) else "Q" for s in spk]
                if [k for k, _ in m] != want:
                    todo.append(key); print("ADD CUTS", key, spk, [(k, t[:30]) for k, t in fixed]); continue
                pieces = [t for _, t in m]
        assert len(pieces) == len(spk), (key, spk, [p[:30] for p in pieces])
        assert norm("".join(pieces)) == norm(text[2:] if text.startswith("§ ") else text), key
        for s, p in zip(spk, pieces):
            ru.append({"id": len(ru) + 1, "part": x["part"], "paragraph": n, "speaker": s, "text": p.strip()})
if todo:
    sys.exit(f"{len(todo)} paragraphs need entries in cuts.json")
assert len(ru) == len(rows)
assert [(r["part"], r["paragraph"], r["speaker"]) for r in ru] == [(r["part"], r["paragraph"], r["speaker"]) for r in rows]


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
    print(f"  {k:>6}  RU {wr[k]:5}  EN {we[k]:5}  {we[k] / 150:5.1f} min   cumulative {cum / 150:6.1f} min")
if scenes:
    cw, cumw = 0, {}
    for r in rows:
        cumw[r["id"]] = cw; cw += words(r["text"])
    marks = [cumw[s["id"]] for s in scenes] + [cw]
    mins = [(s["art"], round((b - a) / 150, 1)) for s, a, b in zip(scenes, marks, marks[1:])]
    print("scene minutes:", mins)
    print("longest scene:", max(m for _, m in mins), "min; shortest:", min(m for _, m in mins))
