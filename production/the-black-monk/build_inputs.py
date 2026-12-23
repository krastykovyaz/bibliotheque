#!/usr/bin/env python3
"""The Black Monk: from source_clean.json (the Russian) and tr/*.txt (the English, one paragraph a line, speaker marks |K| |T| |E| |M| |N|;
unmarked text is the narrator's) writes translation_en.json, scenes.json, the English and Russian voice scripts and the Gemini voices.
The Russian is cut into the same speakers in the same order, only at the dashes of the dialogue; not a letter of it is changed."""
import glob, json, re

P = "The_Black_Monk"
KEYS = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX"]
SPK = {"N": "NARRATOR", "K": "KOVRIN", "T": "TANYA", "E": "YEGOR SEMYONYCH", "M": "MONK"}
# a picture starts at the first row of this paragraph: (part, paragraph)
SCENES = [("I", 1, "01_road_to_borisovka"), ("I", 3, "02_house_and_park"), ("I", 4, "03_whimsical_garden"), ("I", 6, "04_smoke_orchard"), ("I", 12, "04b_two_in_smoke"),
          ("I", 21, "05_dawn_walk"), ("I", 33, "06_horse_apple_tree"), ("I", 39, "07_morning_tea"),
          ("II", 2, "08_music_evening"), ("II", 4, "09_legend_mirages"), ("II", 7, "10_evening_rye"), ("II", 10, "11_black_column"),
          ("III", 2, "12_pamphlets"), ("III", 10, "13_old_gardener"), ("III", 15, "13b_fiddler"), ("III", 20, "14_reading_night"), ("III", 25, "14b_wine_at_dawn"),
          ("IV", 2, "15_locked_door"), ("IV", 8, "15b_comforting"), ("IV", 14, "16_bread_and_salt"),
          ("V", 2, "17_monk_on_bench"), ("V", 12, "18_eternal_truth"), ("V", 20, "19_monk_close"), ("V", 27, "20_tanya_in_park"),
          ("VI", 2, "21_peaches"), ("VI", 3, "22_trousseau"), ("VI", 4, "22b_two_yegors"), ("VI", 10, "23_monk_at_dinner"), ("VI", 12, "24_wedding"),
          ("VII", 1, "25_winter_bedroom"), ("VII", 10, "26_ring_of_polycrates"), ("VII", 13, "27_empty_armchair"), ("VII", 27, "28_winter_carriage"),
          ("VIII", 1, "29_summer_milk"), ("VIII", 3, "30_reaped_field"), ("VIII", 9, "31_terrace_quarrel"), ("VIII", 14, "32_moonlit_hall"),
          ("VIII", 20, "33_two_apart"), ("IX", 1, "34_empty_lecture_hall"), ("IX", 5, "35_torn_pages"), ("IX", 6, "36_sevastopol_bay"),
          ("IX", 11, "37_table_and_letter"), ("IX", 14, "38_column_over_bay"), ("IX", 20, "39_garden_in_memory")]
VERSE = {("I", 22), ("I", 23)}          # the two sung lines
GLUE = {("I", 20): [5]}

source = json.load(open("source_clean.json", encoding="utf-8"))
T, rows, part, segs_of = {}, [], None, {}
for line in "\n".join(open(f, encoding="utf-8").read() for f in sorted(glob.glob("tr/*.txt"))).split("\n"):
    if not line.strip():
        continue
    if line.startswith("== "):
        part = line[3:].strip(); T[part] = []; continue
    bits = re.split(r"\|([A-Z])\|", line)
    segs = ([("N", bits[0])] if bits[0] else []) + list(zip(bits[1::2], bits[2::2]))
    segs = [(SPK[s], t.strip()) for s, t in segs if t.strip()]
    T[part].append(" ".join(t for _, t in segs))
    segs_of[(part, len(T[part]))] = segs
    for s, t in segs:
        rows.append({"id": len(rows) + 1, "part": part, "paragraph": len(T[part]), "speaker": s, "text": t})

assert list(T) == KEYS
ru = []
for x in source:
    assert len(T[x["part"]]) == len(x["paragraphs"]), (x["part"], len(x["paragraphs"]), len(T[x["part"]]))
    for n, p in enumerate(x["paragraphs"], 1):
        key = (x["part"], n)
        e = T[x["part"]][n - 1]
        a, b = len(p.split()), len(e.split())
        if a > 6 and not (1.0 <= b / a <= 1.9):
            print("CHECK length", key, a, b, p[:60], "|", e[:60])
        speakers = [s for s, _ in segs_of[key]]
        if len(speakers) == 1:
            pieces = [p]
        else:
            pieces = re.split(r"(?<=[,.!?…:»]) (?=— )", p)
            for i in sorted(GLUE.get(key, []), reverse=True):      # a dash inside one voice: join with the piece before
                pieces[i - 1:i + 1] = [pieces[i - 1] + " " + pieces[i]]
        if len(pieces) != len(speakers):
            print("MISMATCH", key, speakers, list(enumerate(pieces))); continue
        assert " ".join(pieces) == p
        ru += [{"id": len(ru) + i, "part": x["part"], "paragraph": n, "speaker": s, "text": t} for i, (s, t) in enumerate(zip(speakers, pieces), 1)]

# the same speakers in the same order in both languages
assert [(r["part"], r["paragraph"], r["speaker"]) for r in rows] == [(r["part"], r["paragraph"], r["speaker"]) for r in ru]

scenes = []
for part_, n, art in SCENES:
    scenes.append({"id": next(r["id"] for r in rows if (r["part"], r["paragraph"]) == (part_, n)), "art": art})
assert [s["id"] for s in scenes] == sorted(s["id"] for s in scenes) and scenes[0]["id"] == 1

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

V = {"NARRATOR": "Sulafat", "KOVRIN": "Iapetus", "TANYA": "Leda", "YEGOR SEMYONYCH": "Algenib", "MONK": "Charon"}
assert {r["speaker"] for r in rows + ru} == set(V)
voices = {k: {"voice": v, "style": ""} for k, v in V.items()}
dump(voices, "voices_gemini_en.json")
dump(voices, "voices_gemini.json")

we = sum(len(t.split()) for k in KEYS for t in T[k])
wr = sum(len(p.split()) for x in source for p in x["paragraphs"])
print("paragraphs", sum(map(len, T.values())), "| RU words", wr, "| EN words", we, "| about", round(we / 150), "min | rows", len(rows), len(ru), "| scenes", len(scenes))
cum, cw = {}, 0
for r in rows:
    cum[r["id"]] = cw; cw += len(r["text"].split())
cuts = [cum[s["id"]] for s in scenes] + [cw]
print("scene minutes:", [(s["art"][:2], round((b - a) / 150, 1)) for s, a, b in zip(scenes, cuts, cuts[1:])])
print("words per part:", {k: sum(len(t.split()) for t in T[k]) for k in KEYS})
