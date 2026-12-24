#!/usr/bin/env python3
"""Voice scripts, voices and scenes. The Russian text is only cut into speaker rows (asserted). Run after make_book_json.py, in this folder."""
import json, os
N = 'NARRATOR'
P = 'PAPA'
M = 'MISHA'
B = 'BELL_BOY'
H = 'HAMMERS'
R = 'ROLLER'
S = 'PRINCESS_SPRING'
TITLE_RU, TITLE_EN = 'Городок в табакерке. Сказка Владимира Одоевского.', 'The Little Town in the Snuffbox. A tale by Vladimir Odoevsky.'
VOICES = {N: 'Sulafat', P: 'Orus', M: 'Leda', B: 'Puck', H: 'Algenib', R: 'Charon', S: 'Zephyr'}
CUTS = {
 2: [('— Поди', P), ('— сказал он', N)],
 4: [('— Что это', M), ('— спросил', N)],
 5: [('— Это городок', P), ('— отвечал папенька', N)],
 6: [('— Папенька', M)],
 7: [('— Мудрено', P)],
 8: [('— Ничего', M)],
 9: [('— Право', P)],
 10: [('— Да кто', M)],
 11: [('— Кто там', P)],
 13: [('— Зачем', M), ('— спрашивал', N)],
 15: [('— Не скажу', P)],
 18: [('Да отчего', M), ('подумал', N), ('папенька сказал', M)],
 19: [('— Извольте', M)],
 21: [('— Позвольте', M), ('— сказал Миша', N), ('— с кем', M)],
 22: [('— Динь', B), ('— отвечал незнакомец', N), ('— Я', B)],
 24: [('— Я вам', M), ('— сказал ему', N), ('— но не знаю', M)],
 25: [('— Динь', B), ('— отвечал мальчик', N), ('— пройдём', B)],
 27: [('— Отчего', M), ('— спросил', N)],
 28: [('— Динь', B), ('— отвечал проводник', N), ('— издали', B)],
 29: [('— Да, это', M), ('— отвечал Миша', N), ('— я до сих', M)],
 31: [('— Динь', B)],
 33: [('— Позвольте', M)],
 34: [('— Уж у нас', B), ('— отвечал', N)],
 35: [('— Поговорка', M), ('— заметил', N), ('— А вот', M)],
 38: [('— Нет, теперь', M), ('— сказал Миша', N), ('— это так', M)],
 39: [('— Ан вот', B), ('— отвечал провожатый', N), ('— колокольчики не', B)],
 42: [('— Весело', M), ('— сказал Миша', N), ('— век бы', M)],
 43: [('— Динь', B), ('— закричали', N), ('— Уж нашёл', B)],
 44: [('— Да,', M), ('— отвечал Миша', N), ('— вы говорите', M)],
 45: [('— Да сверх', B)],
 46: [('— Какие', M), ('— спросил', N)],
 47: [('— Дядьки', B), ('— отвечали', N), ('— уж какие', B)],
 51: [('— Прочь', H)],
 52: [('— Какой', M), ('— спросил', N)],
 53: [('— А это', B), ('— зазвенели', N), ('— предобрый', B)],
 56: [('— Шуры', R)],
 57: [('— Это я', M), ('— храбро', N), ('— я\xa0— Миша', M)],
 58: [('— А что', R), ('— спросил', N)],
 59: [('— Да мне', M)],
 60: [('— А мне', R)],
 61: [('— Ну, многому', M), ('— сказал про себя', N), ('— Вот ещё', M)],
 63: [('— Сударыня', M)],
 64: [('— Зиц', S), ('— отвечала', N), ('— глупый', S)],
 66: [('— Что во', P), ('— спросил', N)],
 68: [('— Где же', M), ('— спрашивал', N), ('— Так это', M)],
 69: [('— Да, Миша', P)],
 70: [('— Да, видите', M), ('— сказал Миша', N), ('— мне всё', M), ('— Тут Миша', N)],
 71: [('— Ну, теперь', P), ('— сказал папенька', N), ('— что ты', P)],
}
SCENES = [(1, '1_snuffbox'), (5, '2_lid'), (10, '1_snuffbox'), (17, '3_door'), (23, '4_arches'), (29, '5_piano'), (31, '4_arches'), (37, '6_town'), (48, '7_hammers'), (54, '8_roller'), (62, '9_spring'), (66, '10_wake')]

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
