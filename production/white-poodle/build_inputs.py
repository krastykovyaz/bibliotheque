#!/usr/bin/env python3
"""White Poodle (Alexander Kuprin, 1904): source_clean.json (the Russian text of ru.wikisource.org, cut into parts and paragraphs only), the English text
(a simple translation written by hand for children, paragraph for paragraph: en_text.py), both voice scripts, the scene list and the voices.
The Russian voice script is made ONLY by cutting the source paragraphs into speaker rows (cuts in ru_cuts.py); the script asserts that every paragraph,
and the whole text put back together, equals the source. Reads raw/clean.json (made by clean_src.py)."""
import json, re
from en_text import EN
from ru_cuts import RC
raw = json.load(open("raw/clean.json", encoding="utf-8"))
def norm(s): return "".join(s.split())
ROMAN = {"1": "I", "2": "II", "3": "III", "4": "IV", "5": "V", "6": "VI"}
KEYS = list(ROMAN.values())
NAMES = {"I": "The Little Troupe", "II": "A Hot Day on the Shore", "III": "The Villa “Friendship”", "IV": "Not Everything Is for Sale", "V": "Arto Is Gone", "VI": "The Night in the Garden"}
NAMES_RU = {"I": "Бродячая труппа", "II": "Жаркий день у моря", "III": "Дача «Дружба»", "IV": "Не всё продаётся", "V": "Арто пропал", "VI": "Ночью в саду"}
S_ = [{"part": ROMAN[k], "paragraphs": raw[k], "other_blocks": []} for k in raw]
SPK = {"N": "NARRATOR", "G": "GRANDPA", "S": "SERGEY", "T": "TRILLY", "L": "LADY", "D": "DOCTOR", "F": "FOOTMAN", "Y": "YARDKEEPER", "I": "IBRAHIM"}

# scenes: the first paragraph of a scene -> picture (every part start also starts a scene; it keeps the previous picture if none is listed)
SCENES = [("1.1", "01_path"), ("1.2", "02_organ"), ("1.6", "03_trio"),
 ("2.1", "04_olive_path"), ("2.13", "05_fountain"), ("2.15", "06_south_dreams"), ("2.24", "07_coppers"), ("2.26", "08_lady_balcony"), ("2.30", "07_coppers"), ("2.32", "09_gate"),
 ("3.1", "10_garden"), ("3.3", "11_tantrum"), ("3.7", "12_lady_kneels"), ("3.11", "13_whisper"), ("3.17", "10_garden"), ("3.19", "14_footman"), ("3.27", "15_called_back"),
 ("3.34", "16_audience"), ("3.35", "17_acrobat"), ("3.37", "18_arto_tricks"), ("3.44", "19_wants_dog"), ("3.53", "20_bargain"), ("3.62", "21_not_for_sale"), ("3.63", "22_uproar"),
 ("3.70", "23_chased_out"), ("3.72", "24_laughing_walk"), ("3.77", "25_shore"), ("3.79", "26_swim"), ("3.92", "27_arto_shakes"), ("3.93", "28_yk_comes"),
 ("4.1", "28_yk_comes"), ("4.6", "29_shore_talk"), ("4.15", "30_sausage"), ("4.24", "31_friend"), ("4.32", "32_yk_thinks"),
 ("5.1", "33_lunch"), ("5.7", "34_nap"), ("5.12", "35_search"), ("5.22", "36_sausage_clue"), ("5.32", "37_passport"), ("5.47", "38_gate_dusk"),
 ("6.1", "39_coffeehouse"), ("6.5", "40_night_road"), ("6.8", "41_gate_night"), ("6.11", "42_climb"), ("6.13", "43_night_garden"), ("6.17", "44_dark_house"), ("6.21", "45_cellar"),
 ("6.28", "46_arto_out"), ("6.31", "47_run"), ("6.35", "48_rest_tree"), ("6.36", "49_wall"), ("6.38", "50_run_home"), ("6.39", "51_spring_drink"), ("6.40", "52_reunion")]

def pieces(text, cuts):
    idx, at = [0], 0
    for b in cuts:
        at = text.index(b, at + 1); idx.append(at)
    assert idx == sorted(idx)
    return [text[a:z].strip() for a, z in zip(idx, idx[1:] + [len(text)])]

rows, rrows, T, first_row = [], [], {p: [] for p in KEYS}, {}
title_en = "White Poodle. A story for children, by Alexander Kuprin, 1904."
title_ru = "Белый пудель. Рассказ Александра Куприна."
rows.append({"id": 1, "part": "I", "paragraph": 0, "speaker": "NARRATOR", "text": title_en})
rrows.append({"id": 1, "part": "I", "paragraph": 0, "speaker": "NARRATOR", "text": title_ru})
for k, paras in raw.items():
    part = ROMAN[k]
    for n, src in enumerate(paras, 1):
        pid = f"{k}.{n}"
        parts_ = [x for x in re.split(r"(\[[A-Z]\])", EN[pid]) if x]
        seq = []                                   # (speaker, text)
        if not parts_[0].startswith("["): seq.append(("NARRATOR", parts_[0].strip())); parts_ = parts_[1:]
        for tag, txt in zip(parts_[::2], parts_[1::2]): seq.append((SPK[tag[1]], txt.strip()))
        pcs = pieces(src, RC.get(pid, []))
        assert len(pcs) == len(seq), (pid, len(pcs), len(seq))
        assert norm("".join(pcs)) == norm(src), pid
        T[part].append(" ".join(t for s, t in seq))
        for (s, t), rt in zip(seq, pcs):
            rows.append({"id": len(rows) + 1, "part": part, "paragraph": n, "speaker": s, "text": t})
            rrows.append({"id": len(rrows) + 1, "part": part, "paragraph": n, "speaker": s, "text": rt})
        first_row[pid] = len(rows) - len(seq) + 1
assert len(rows) == len(rrows)
body = rrows[1:]
assert norm("".join(r["text"] for r in body)) == norm("".join(x for v in raw.values() for x in v)), "the Russian voice script is not the source text"
assert all(any(c.isalnum() for c in r["text"]) for r in rows + rrows)
sc = []
for pid, art in SCENES:
    sc.append({"id": first_row[pid], "art": art})
assert [s["id"] for s in sc] == sorted(s["id"] for s in sc)
dump = lambda o, f: json.dump(o, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
dump(T, "translation_en.json"); dump(S_, "source_clean.json"); dump(rows, "White_Poodle_voice_script.json"); dump(rrows, "White_Poodle_voice_script_ru.json"); dump(sc, "scenes.json")
with open("White_Poodle_voice_script.md", "w", encoding="utf-8") as f:
    cur = None
    for r in rows:
        if r["part"] != cur: cur = r["part"]; f.write(f"\n## {cur} · {NAMES[cur]}\n\n")
        f.write(f"**{r['speaker']}**: {r['text']}\n\n")
dump({"NARRATOR": {"voice": "bm_george", "speed": 0.9, "lang": "en-gb"},
      "GRANDPA": {"voice": "bm_lewis", "speed": 0.88, "lang": "en-gb"},
      "SERGEY": {"voice": "bf_lily", "speed": 1.0, "lang": "en-gb"},
      "TRILLY": {"voice": "bf_alice", "speed": 1.12, "lang": "en-gb"},
      "LADY": {"voice": "bf_isabella", "speed": 0.95, "lang": "en-gb"},
      "DOCTOR": {"voice": "bm_fable", "speed": 0.85, "lang": "en-gb"},
      "FOOTMAN": {"voice": "bm_daniel", "speed": 1.0, "lang": "en-gb"},
      "YARDKEEPER": {"voice": "am_onyx", "speed": 0.85, "lang": "en-us"},
      "IBRAHIM": {"voice": "am_puck", "speed": 0.95, "lang": "en-us"}}, "voices_kokoro.json")
G = {"NARRATOR": "Sulafat", "GRANDPA": "Algenib", "SERGEY": "Achird", "TRILLY": "Zephyr", "LADY": "Despina", "DOCTOR": "Orus", "FOOTMAN": "Puck", "YARDKEEPER": "Alnilam", "IBRAHIM": "Fenrir"}
dump({k: {"voice": v, "style": ""} for k, v in G.items()}, "voices_gemini.json")
w = sum(len(r["text"].split()) for r in rows); wr = sum(len(r["text"].split()) for r in rrows)
print(len(rows), "EN rows,", w, "English words, about", round(w / 140, 1), "min;", len(rrows), "RU rows,", wr, "Russian words;", len(sc), "scenes")
