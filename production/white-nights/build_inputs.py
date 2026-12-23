#!/usr/bin/env python3
"""White Nights: from source_clean.json (the Russian) and tr/*.txt (the English: one paragraph a line, in the order of the Russian;
"== I" opens a part, "@name" on its own line starts a picture at the next paragraph, "§ " opens a line spoken by the narrator (the epigraph),
a line that begins with "|2@name|" (or |3|, |4| ...) goes on the paragraph before it: the paragraph is cut there, the same speaker goes on and a new picture starts)
writes translation_en.json, scenes.json, the English and the Russian voice scripts and (only when missing or incomplete) the Gemini voice tables.
The Russian text is only cut into rows, never changed. Hand-set voices in voices_gemini*.json are never overwritten: a speaker that is already there keeps its entry.
Who speaks: the Dreamer (the narrator of the story) unless the paragraph is listed below as Nastenka's (her words, and her own story in part III), the lodger's or Matryona's."""
import glob, json, os, re

P = "White_Nights"
BASE = {"D": "DREAMER", "N": "NASTENKA", "L": "LODGER", "M": "MATRYONA"}
VOICES = {"NARRATOR": "Sulafat", "DREAMER": "Achird", "NASTENKA": "Kore", "LODGER": "Orus", "MATRYONA": "Gacrux"}
for b in ("DREAMER", "NASTENKA"):
    for k in range(2, 8):
        VOICES[f"{b} {k}"] = VOICES[b]
# paragraphs spoken by someone other than the Dreamer
NAST = {"I": {*range(14, 53, 2)},
        "II": {*range(1, 34, 2), 37, 39, 41, 43, 45, 48, 50, 52, 54, 56, 58, 60},
        "III": set(range(1, 88)) - {2, 5, 8, 50, 52, 53, 54, 56, 57, 59, 61, 63, 65, 67, 69, 71, 72, 73, 74, 76, 78, 80, 82, 83, 84, 86, 87},
        "IV": {3, 9, 11, 13, 16, 18, 23, 25, 27, 29, 31, 33, 36, 40, 42, 44, 46, 48, 50, 52},
        "V": {5, 7, 10, 13, 15, 17, 19, 21, 24, 26, 29, 31, 33, 35, 38, 40, 42, 44, 46, 48, 50, 52, 56, 58, 60, 62, 65, 67, 69, 71, 73, 75, 78, 80, 82, 84, 86, 92},
        "VI": {6, 7, 9, 10, 11, 12, 13, 14}}
WHO = {"L": {"V": {93}}, "M": {"VI": {2, 4, 16, 18}}}
source = json.load(open("source_clean.json", encoding="utf-8"))
KEYS = [x["part"] for x in source]


def who(part, n):
    for c, d in WHO.items():
        if n in d.get(part, ()):
            return c
    return "N" if n in NAST[part] else "D"


T, rows, scenes, part, art, last = {}, [], [], None, None, None
for f in sorted(glob.glob("tr/*.txt")):
    for line in open(f, encoding="utf-8").read().split("\n"):
        if not line.strip():
            continue
        if line.startswith("== "):
            part = line[3:].strip(); T[part] = []; continue
        if line.startswith("@"):
            art = line[1:].strip(); continue
        if re.match(r"\|\d", line):                     # goes on the paragraph before
            assert last is not None
            last["text"] += line
            continue
        T[part].append(None)
        last = {"part": part, "n": len(T[part]), "text": line}
        rows.append(last)
        last["art"] = art; art = None
out, scenes = [], []
for r in rows:
    line, n, part = r["text"], r["n"], r["part"]
    if line.startswith("§ "):
        segs = [("NARRATOR", line[2:], None)]
        T[part][n - 1] = line
    else:
        base = BASE[who(part, n)]
        bits = re.split(r"\|(\d)(?:@(\w+))?\|", line)       # text, digit, art, text, digit, art, text ...
        segs = [(base, bits[0], None)] + [(f"{base} {bits[i]}", bits[i + 2], bits[i + 1]) for i in range(1, len(bits) - 2, 3)]
        T[part][n - 1] = " ".join(t.strip() for _, t, _ in segs)
    for k, (sp, text, a) in enumerate(segs):
        out.append({"id": len(out) + 1, "part": part, "paragraph": n, "speaker": sp, "text": text.strip()})
        a = r["art"] if k == 0 else a
        if a:
            scenes.append({"id": out[-1]["id"], "art": a})
rows = out
assert list(T) == KEYS, list(T)
for x in source:
    assert len(T[x["part"]]) == len(x["paragraphs"]), (x["part"], len(x["paragraphs"]), len(T[x["part"]]))
    for n, (ru, en) in enumerate(zip(x["paragraphs"], T[x["part"]]), 1):
        assert ru.startswith("§ ") == en.startswith("§ "), (x["part"], n)
        a, b = len(ru.split()), len(en.split())
        if a > 8 and not 0.7 <= b / a <= 1.35:
            print("CHECK length", x["part"], n, a, b, ru[:50], "|", en[:50])

# Russian: a paragraph that was cut in the English is cut where the first words of the next piece stand
CUTS = {("I", 2): ["Мне тоже и дома знакомы"], ("I", 4): ["Отворялось ли окно"],
        ("II", 38): ["Отчего, наконец, гость вдруг хватается за шляпу"],
        ("II", 46): ["Вот почему он так вздрогнул", "В комнате потемнело", "Вы спросите, может быть, о чем он мечтает", "Неужели и впрямь не прошли они рука в руку",
                     "И, боже мой, неужели не ее встретил он потом", "О, согласитесь, Настенька, что вспорхнешься"],
        ("II", 53): ["Знаете ли, Настенька, до чего я дошел"]}
ru = []
for x in source:
    for n, text in enumerate(x["paragraphs"], 1):
        spk = [r["speaker"] for r in rows if (r["part"], r["paragraph"]) == (x["part"], n)]
        if text.startswith("§ "):
            pieces = [text[2:]]
        else:
            at = [0]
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
