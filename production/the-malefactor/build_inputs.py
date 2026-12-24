#!/usr/bin/env python3
"""Voice scripts, voices and scenes. The Russian text is only cut into speaker rows (asserted). Run after make_book_json.py, in this folder."""
import json, os
N = 'NARRATOR'
D = 'DENIS'
S = 'MAGISTRATE'
TITLE_RU, TITLE_EN = 'Злоумышленник. Сценка Антона Чехова.', 'The Malefactor. A sketch by Anton Chekhov.'
VOICES = {N: 'Charon', D: 'Fenrir', S: 'Orus'}
CUTS = {
 2: [('— Денис', S), ('— начинает', N), ('— Подойди', S)],
 3: [('—', D)],
 4: [('—', S)],
 5: [('—', D)],
 6: [('— Хорошо', S)],
 7: [('—', D)],
 8: [('— Ты это', S)],
 9: [('— Коли', D), ('— хрипит', N)],
 10: [('—', S)],
 11: [('—', D)],
 12: [('—', S)],
 13: [('—', D)],
 14: [('—', S)],
 15: [('— Отродясь', D), ('— бормочет', N), ('— Да нешто', D), ('— усмехается', N), ('— Чёрт', D)],
 16: [('—', S)],
 17: [('— Чаво', D)],
 18: [('— Так ты', S)],
 19: [('—', D)],
 20: [('—', S)],
 21: [('—', D)],
 22: [('— Дураком', S)],
 23: [('—', D)],
 24: [('—', S)],
 26: [('—', D)],
 27: [('—', S)],
 28: [('—', D)],
 30: [('— В прошлом', S), ('— говорит следователь', N), ('— Теперь понятно', S)],
 31: [('—', D)],
 32: [('—', S)],
 33: [('— На то', D)],
 34: [('— Когда', S)],
 35: [('—', D)],
 36: [('—', S)],
 37: [('—', D)],
 38: [('—', S)],
 39: [('—', D)],
 40: [('—', S)],
 41: [('—', D)],
 42: [('—', S)],
 43: [('—', D)],
 44: [('— Ты ещё', S), ('— улыбается', N)],
 45: [('—', D)],
 46: [('— Ну, молчи', S)],
 48: [('— Мне идтить', D), ('— спрашивает', N)],
 49: [('—', S)],
 51: [('— То есть', D)],
 52: [('—', S)],
 53: [('— В тюрьму', D)],
 54: [('—', S)],
 55: [('— Я и так', D), ('— бормочет', N), ('— А что', D)],
 56: [('— Ты мне', S), ('— кричит', N), ('— Увести', S)],
 57: [('— Нас три', D), ('— бормочет', N), ('— Брат за', D)],
}
SCENES = [(1, '1_office'), (3, '2_rails'), (6, '1_office'), (11, '3_fishing'), (22, '1_office'), (26, '2_rails'), (29, '1_office'), (43, '3_fishing'), (47, '1_office'), (56, '4_away')]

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
