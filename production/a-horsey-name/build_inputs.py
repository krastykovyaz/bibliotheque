#!/usr/bin/env python3
"""Voice scripts, voices and scenes. The Russian text is only cut into speaker rows (asserted). Run after make_book_json.py, in this folder."""
import json, os
N = 'NARRATOR'
I = 'IVAN_YEVSEICH'
G = 'GENERAL'
W = 'WIFE'
D = 'DOCTOR'
C = 'HOUSEHOLD'
TITLE_RU, TITLE_EN = 'Лошадиная фамилия. Сценка Антона Чехова.', 'A Horsey Name. A sketch by Anton Chekhov.'
VOICES = {N: 'Charon', I: 'Umbriel', G: 'Fenrir', W: 'Kore', C: 'Puck', D: 'Iapetus'}
CUTS = {
 2: [('— Тут', I), ('— сказал', N), ('— лет десять', I)],
 3: [('— Где', G)],
 4: [('— А после', I)],
 5: [('— Ерунда', G)],
 6: [('— А вы', I)],
 7: [('— Пошли', W), ('— взмолилась', N), ('— Ты вот', W)],
 8: [('— Ну, ладно', G), ('— согласился', N), ('— Тут не только', G)],
 10: [('— Его в', I), ('— сказал приказчик', N), ('— Извольте', I)],
 11: [('— Ну?', G)],
 12: [('— Васильичу', I)],
 14: [('— Ну, что', G)],
 15: [('— Сейчас', I)],
 16: [('— Жеребятников', G)],
 17: [('— Никак', I)],
 18: [('— Это уж', G)],
 19: [('— Нет', I)],
 20: [('— Ну, так', G)],
 21: [('— Сейчас', I)],
 22: [('— Коренников', W), ('— спросила', N)],
 23: [('— Никак', I)],
 24: [('— Так зачем', G), ('— рассердился', N), ('— Ступай', G)],
 26: [('— Ой', G), ('— вопил', N), ('— Ой, матушки', G)],
 28: [('— Жеребчиков', I)],
 30: [('— Вспомнил', G), ('— спросил', N)],
 31: [('— Никак', I)],
 32: [('— Может', G)],
 35: [('— Табунов', C), ('— спрашивали', N), ('— Копытин', C)],
 36: [('— Никак', I), ('— отвечал', N), ('— Коненко', I)],
 37: [('— Папа', C), ('— кричали', N), ('— Тройкин', C)],
 39: [('— Гнедов', C), ('— говорили', N), ('— Рысистый', C)],
 42: [('— Не Меринов', G), ('— спросил', N)],
 43: [('— Нет, не', I), ('— ответил', N)],
 44: [('— Да может', G)],
 45: [('— Истинно', I)],
 46: [('— Экий', G)],
 48: [('— Пускай', G), ('— решил', N), ('— Нет больше', G)],
 50: [('— Буланов', I), ('— бормотал', N), ('— Засупонин', I)],
 51: [('— Иван', D), ('— обратился', N), ('— Не могу', D)],
 53: [('— Надумал', I), ('— закричал', N), ('— Надумал, дай', I)],
 54: [('— На-кося', G), ('— сказал', N), ('— Не нужно', G)],
}
SCENES = [(1, '1_advice'), (9, '2_telegram'), (25, '1_advice'), (27, '3_household'), (41, '4_night'), (47, '1_advice'), (49, '5_oats'), (53, '1_advice')]

# ---- shared part: voice scripts, voices, scenes ----
B = json.load(open("book.json", encoding="utf-8"))
P = B["prefix"]
src = json.load(open("source_clean.json", encoding="utf-8"))
T = json.load(open("translation_en.json", encoding="utf-8"))
dump = lambda o, f: json.dump(o, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
norm = lambda s: "".join(s.split())
rows = [{"id": 1, "part": src[0]["part"], "paragraph": 0, "speaker": "NARRATOR", "text": TITLE_RU}]
en = [dict(rows[0], text=TITLE_EN)]
g = 0
for p in src:
    assert len(T[p["part"]]) == len(p["paragraphs"])
    for n, (text, tr) in enumerate(zip(p["paragraphs"], T[p["part"]]), 1):
        g += 1                                                # CUTS is keyed by the paragraph's number through the whole text
        assert g in CUTS or not text.startswith("—"), (g, text[:40])
        cuts = CUTS.get(g, [(text[:6], "NARRATOR")])
        flat = text.replace("\xa0", " ")                      # same length: markers are searched here, pieces cut from the original
        assert flat.startswith(cuts[0][0].replace("\xa0", " ")), (g, cuts[0][0], flat[:30])
        idx = [0]
        for m, _ in cuts[1:]:
            idx.append(flat.index(m.replace("\xa0", " "), idx[-1] + 1))
        pieces = [text[a:z] for a, z in zip(idx, idx[1:] + [len(text)])]
        assert "".join(pieces) == text, g
        for (_, spk), piece in zip(cuts, pieces):
            rows.append({"id": len(rows) + 1, "part": p["part"], "paragraph": n, "speaker": spk, "text": piece.strip()})
        # English script: one row per paragraph, only to place the scenes; split by speaker before any English voicing
        en.append({"id": len(en) + 1, "part": p["part"], "paragraph": n, "speaker": "NARRATOR", "text": tr})
assert norm("".join(r["text"] for r in rows[1:])) == norm("".join(x for p in src for x in p["paragraphs"]))
dump(rows, f"{P}_voice_script_ru.json")
dump(en, f"{P}_voice_script.json")
assert {r["speaker"] for r in rows} == set(VOICES), {r["speaker"] for r in rows} ^ set(VOICES)
dump({k: {"voice": v, "style": ""} for k, v in VOICES.items()}, "voices_gemini.json")
B["scenes"] = [{"id": n + 1, "art": a} for n, a in SCENES]           # n: paragraph number through the whole text
assert all(os.path.exists(f"art/{s['art']}.svg") for s in B["scenes"])
dump(B["scenes"], "scenes.json")
B["focus"] = {a: [[0.5, 0.6], [0.28, 0.62], [0.72, 0.62]] for a in dict.fromkeys(a for _, a in SCENES)}
B["fx"] = {}
B["music"] = "calm"
dump(B, "book.json")
words = sum(len(r["text"].split()) for r in rows)
print(B["slug"], len(rows), "RU rows,", words, "words,", len(SCENES), "scenes, about", round(words / 150), "minutes")
