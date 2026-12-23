#!/usr/bin/env python3
"""The Diary of a Superfluous Man: from source_clean.json (the Russian) and tr/*.txt (the English: one paragraph a line, in the order of the Russian;
"== I" opens a part, "@name" before a line starts a picture there, "|X|" marks a speaker change, "|2@name|" is a speaker mark that also starts a picture)
writes translation_en.json, scenes.json, the English and the Russian voice scripts and (only when missing or incomplete) the Gemini voice tables.
The Russian text is only cut into rows, never changed. Hand-set voices in voices_gemini*.json are never overwritten: a speaker that is already there keeps its entry."""
import glob, json, os, re

P = "The_Diary_of_a_Superfluous_Man"
SPK = {"C": "CHULKATURIN", "2": "CHULKATURIN 2", "3": "CHULKATURIN 3", "4": "CHULKATURIN 4", "N": "NARRATOR", "T": "TERENTYEVNA", "L": "LIZA",
       "P": "PRINCE", "O": "OZHOGIN", "B": "BIZMYONKOV", "K": "KOLOBERDYAEV"}      # 2, 3, 4: the same man, so that a long paragraph can change picture inside
VOICES = {"NARRATOR": "Sulafat", "CHULKATURIN": "Charon", "CHULKATURIN 2": "Charon", "CHULKATURIN 3": "Charon", "CHULKATURIN 4": "Charon",
          "TERENTYEVNA": "Gacrux", "LIZA": "Kore", "PRINCE": "Orus", "OZHOGIN": "Zubenelgenubi", "BIZMYONKOV": "Achird", "KOLOBERDYAEV": "Alnilam"}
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
        if line.startswith("§ "):
            T[part].append(line); segs = [("N", line[2:], None)]
        else:
            bits = re.split(r"\|(\w)(?:@(\w+))?\|", line)       # text, code, art, text, code, art, text ...
            segs = ([("C", bits[0], None)] if bits[0].strip() else []) + [(bits[i], bits[i + 2], bits[i + 1]) for i in range(1, len(bits) - 2, 3)]
            T[part].append(" ".join(t.strip() for _, t, _ in segs))
        for code, text, a in segs:
            rows.append({"id": len(rows) + 1, "part": part, "paragraph": len(T[part]), "speaker": SPK[code], "text": text.strip()})
            a = a or art
            if a:
                scenes.append({"id": rows[-1]["id"], "art": a}); art = None
assert list(T) == KEYS, list(T)
for x in source:
    assert len(T[x["part"]]) == len(x["paragraphs"]), (x["part"], len(x["paragraphs"]), len(T[x["part"]]))
    for n, (ru, en) in enumerate(zip(x["paragraphs"], T[x["part"]]), 1):
        assert ru.startswith("§ ") == en.startswith("§ "), (x["part"], n)
        a, b = len(ru.split()), len(en.split())
        if a > 8 and not 0.8 <= b / a <= 1.7:
            print("CHECK length", x["part"], n, a, b, ru[:50], "|", en[:50])

# Russian: a paragraph with several speakers is cut where the speaker changes (the first words of each next piece)
CUTS = {("VIII", 2): ["Потерянный в толпе", "Когда загремели первые призывные звуки мазурки", "Начали делать фигуру, называемую"],
        ("X", 25): ["«Я согласна"], ("VII", 9): ["Я даже однажды заговорил с ним"],
        ("VI", 17): ["Я помолчал."], ("X", 11): ["Она молчала."], ("X", 14): ["(Меня покоробило", "Впрочем, — прибавила она"], ("VIII", 5): ["Бледненький чиновничек"]}
LABELS = {("IV", n) for n in (10, 12, 14, 16, 18)}          # «Терентьевна. …» «Она. …»: the label, then her words
ru = []
for x in source:
    for n, text in enumerate(x["paragraphs"], 1):
        spk = [r["speaker"] for r in rows if (r["part"], r["paragraph"]) == (x["part"], n)]
        if text.startswith("§ "):
            pieces = [text[2:]]
        else:
            at = [0]
            if (x["part"], n) in LABELS:
                at.append(text.index(". ") + 2)
            for w in CUTS.get((x["part"], n), []):
                assert text.count(w) == 1, (x["part"], n, w)
                at.append(text.index(w))
            pieces = [text[a:b].strip() for a, b in zip(at, at[1:] + [len(text)])]
        assert len(pieces) == len(spk), (x["part"], n, spk, [p[:30] for p in pieces])
        assert "".join("".join(pieces).split()) == "".join(text[2:].split() if text.startswith("§ ") else text.split())
        ru += [{"id": len(ru) + i, "part": x["part"], "paragraph": n, "speaker": s, "text": t} for i, (s, t) in enumerate(zip(spk, pieces), 1)]
assert len(ru) == len(rows)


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
    print(f"  {k:>4}  RU {wr[k]:5}  EN {we[k]:5}  {we[k] / 150:5.1f} min   cumulative {cum / 150:6.1f} min")
cw, cumw = 0, {}
for r in rows:
    cumw[r["id"]] = cw; cw += words(r["text"])
marks = [cumw[s["id"]] for s in scenes] + [cw]
mins = [(s["art"], round((b - a) / 150, 1)) for s, a, b in zip(scenes, marks, marks[1:])]
print("scene minutes:", mins)
print("longest scene:", max(m for _, m in mins), "min; shortest:", min(m for _, m in mins))
