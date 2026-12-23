#!/usr/bin/env python3
"""The Seven Who Were Hanged: from source_clean.json (the Russian) and tr/*.txt (the English: one paragraph a line, in the order of the Russian; "== I" opens a part,
"@name" before a line starts a picture there, "|X|" switches the speaker, text before the first mark is the narrator's; "§ " marks a heading line)
writes translation_en.json, scenes.json, the English and the Russian voice scripts and (only when missing or incomplete) the Gemini voice tables.
The Russian text is only cut into rows, never changed. Hand-set voices in voices_gemini*.json are never overwritten: a speaker already there keeps its entry."""
import glob, json, os, re, sys
sys.path.insert(0, "../pipeline")
sys.dont_write_bytecode = True
import ru_split

P = "The_Seven_Who_Were_Hanged"
SPK = {"N": "NARRATOR", "M": "MINISTER", "W": "WERNER", "U": "MUSYA", "S": "SERGEI", "V": "VASILY", "T": "TANYA", "J": "YANSON", "Z": "TSIGANOK",
       "X": "OFFICIAL", "F": "VISITOR", "R": "MOTHER"}
VOICES = {"NARRATOR": "Sulafat", "MINISTER": "Alnilam", "WERNER": "Charon", "MUSYA": "Leda", "SERGEI": "Puck", "VASILY": "Sadachbia", "TANYA": "Callirrhoe",
          "YANSON": "Zubenelgenubi", "TSIGANOK": "Fenrir", "OFFICIAL": "Schedar", "VISITOR": "Achird", "MOTHER": "Gacrux"}
# Russian paragraphs the automatic cut cannot place: the strings at which a new piece starts (the speakers come from the English rows)
CUTS = {("I", 27): ["— сказали ему"], ("III", 43): ["— смеялся Янсон"], ("V", 12): ["— учил он", "— Потом можешь"], ("VII", 46): ["— просит она"],
        ("VIII", 32): ["— вдруг громко", "— Ах ты, Мюллер"], ("VIII", 36): ["— рассуждал Сергей", "— дело в том, Мюллер, что есть"],
        ("X", 18): ["— вдруг неожиданно улыбнулся"], ("XI", 73): ["— сказал Вернер любопытно"]}
# scene starts: (part, paragraph) -> picture; the same picture may come back later
SCENES = [("I", 2, "01_minister_report"), ("I", 7, "02_minister_bedroom"), ("I", 11, "03_gramophones"), ("I", 20, "04_minister_armchair"), ("I", 26, "05_minister_window"),
          ("I", 32, "06_palace_shadows"), ("II", 1, "07_courtroom_window"), ("II", 5, "08_five_on_bench"), ("II", 8, "09_kashirin_tanya"), ("II", 16, "10_courtroom_dusk"),
          ("III", 2, "11_janson_sleigh"), ("III", 4, "12_janson_gallop"), ("III", 11, "13_farm_night"), ("III", 12, "14_janson_court"), ("III", 31, "15_janson_cell"),
          ("III", 41, "16_warder_laughs"), ("III", 55, "15_janson_cell"), ("III", 69, "17_janson_night"), ("III", 75, "18_janson_soup"),
          ("IV", 1, "19_tsiganok_court"), ("IV", 14, "20_tsiganok_whistle"), ("IV", 24, "21_tsiganok_cell"), ("IV", 41, "22_tsiganok_market"), ("IV", 50, "23_tsiganok_howl"),
          ("V", 1, "24_golovin_cell"), ("V", 6, "25_parents_visit"), ("V", 19, "26_parents_silence"), ("V", 49, "27_parents_parting"), ("V", 72, "28_kashirin_mother"),
          ("V", 96, "29_mother_garden"), ("VI", 1, "30_belltower"), ("VII", 1, "31_tanya_cell"), ("VII", 7, "32_musya_pacing"), ("VII", 19, "33_musya_immortal"),
          ("VII", 36, "34_musya_werner_road"), ("VII", 41, "35_musya_music"), ("VII", 46, "36_musya_birds"), ("VIII", 1, "37_sergei_breakfast"),
          ("VIII", 13, "38_sergei_gymnastics"), ("VIII", 23, "39_sergei_night"), ("VIII", 31, "40_sergei_shadow"), ("IX", 1, "41_vasily_pacing"),
          ("IX", 4, "42_vasily_furniture"), ("IX", 11, "43_vasily_prayer"), ("IX", 25, "41_vasily_pacing"), ("X", 1, "44_werner_cell"), ("X", 5, "45_werner_chess"),
          ("X", 9, "46_werner_vision"), ("X", 16, "44_werner_cell"), ("XI", 1, "47_waiting_room"), ("XI", 19, "48_werner_musya"), ("XI", 39, "49_courtyard_thaw"),
          ("XI", 49, "50_carriage_two"), ("XI", 73, "51_station_platform"), ("XI", 97, "52_railcar_tsiganok"), ("XI", 121, "53_train_night"),
          ("XII", 1, "54_railcar_cigarette"), ("XII", 25, "52_railcar_tsiganok"), ("XII", 38, "55_forest_road"), ("XII", 53, "56_clearing_sea"), ("XII", 79, "57_dark_lantern"),
          ("XII", 101, "58_musya_tsiganok"), ("XII", 116, "59_dawn_soldiers"), ("XII", 131, "60_sunrise_galosh")]
source = json.load(open("source_clean.json", encoding="utf-8"))
KEYS = [x["part"] for x in source]

T, rows, scenes, part, art = {}, [], [], None, None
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
first = {}
for r in rows:
    first.setdefault((r["part"], r["paragraph"]), r["id"])
scenes = [{"id": first[(p, n)], "art": a} for p, n, a in SCENES]
assert [s["id"] for s in scenes] == sorted(s["id"] for s in scenes)
for x in source:
    assert len(T[x["part"]]) == len(x["paragraphs"]), (x["part"], len(x["paragraphs"]), len(T[x["part"]]))
    for n, (ru, en) in enumerate(zip(x["paragraphs"], T[x["part"]]), 1):
        assert ru.startswith("§ ") == en.startswith("§ "), (x["part"], n)
        a, b = len(ru.split()), len(en.split())
        if a > 8 and not 0.85 <= b / a <= 1.6:
            print("CHECK length", x["part"], n, a, b, ru[:50], "|", en[:50])

# ---- Russian: cut where the speaker changes; the speakers are those of the English rows of the same paragraph
by = {}
for r in rows:
    by.setdefault((r["part"], r["paragraph"]), []).append(r["speaker"])
norm = ru_split.norm
ru, warn = [], []
for x in source:
    for n, text in enumerate(x["paragraphs"], 1):
        key = (x["part"], n)
        spk = by[key]
        if text.startswith("§ "):
            pieces = [text[2:]]
        elif set(spk) == {"NARRATOR"}:
            pieces = [text]; spk = ["NARRATOR"]
        elif len(spk) == 1:
            pieces = [text]
        elif key in CUTS:
            at = [0] + [text.index(w) for w in CUTS[key]]
            assert all(text.count(w) == 1 for w in CUTS[key]), key
            pieces = [text[a:b] for a, b in zip(at, at[1:] + [len(text)])]
        else:
            raw = [t for _, t in ru_split.cut(text)]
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
                want = ["N" if s == "NARRATOR" else "Q" for s in spk]
                if [k for k, _ in m] != want:
                    print("ADD CUTS", key, want, [t[:40] for _, t in fixed]); continue
                pieces = [t for _, t in m]
        assert len(pieces) == len(spk), (key, spk, [p[:30] for p in pieces])
        assert norm("".join(pieces)) == norm(text[2:] if text.startswith("§ ") else text), key
        for s, p in zip(spk, pieces):
            body = p.lstrip("— ").strip()
            attr = body[:1].islower() and bool(ru_split.ATTR.search(" ".join(body.split()[:6])))
            if len(spk) > 1 and s != "NARRATOR" and attr:
                warn.append((key, s, p[:60]))
            ru.append({"id": len(ru) + 1, "part": x["part"], "paragraph": n, "speaker": s, "text": p.strip()})
for w in warn:
    print("CHECK cut", w)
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
    print(f"  {k:>5}  RU {wr[k]:5}  EN {we[k]:5}  {we[k] / 150:5.1f} min   cumulative {cum / 150:6.1f} min")
cw, cumw = 0, {}
for r in rows:
    cumw[r["id"]] = cw; cw += words(r["text"])
marks = [cumw[s["id"]] for s in scenes] + [cw]
mins = [(s["art"], round((b - a) / 150, 1)) for s, a, b in zip(scenes, marks, marks[1:])]
print("scene minutes:", mins)
print("longest scene:", max(m for _, m in mins), "min; shortest:", min(m for _, m in mins))
