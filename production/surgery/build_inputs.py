#!/usr/bin/env python3
"""Voice scripts, voices and scenes. The Russian text is only cut into speaker rows (asserted). Run after make_book_json.py, in this folder."""
import json, os
N = 'NARRATOR'
F = 'KURYATIN'
S = 'VONMIGLASOV'
TITLE_RU, TITLE_EN = 'Хирургия. Сценка Антона Чехова.', 'Surgery. A sketch by Anton Chekhov.'
VOICES = {N: 'Charon', F: 'Orus', S: 'Algenib'}
CUTS = {
 3: [('— А-а', F), ('— зевает', N), ('— С чем', F)],
 4: [('— С воскресным', S)],
 5: [('— М-да', F)],
 8: [('— Отец диакон', S)],
 9: [('— Предрассудок', F)],
 10: [('— Вам лучше', S)],
 11: [('— Пустяки', F), ('— скромничает', N), ('— Хирургия', F)],
 13: [('— Ну-с', F), ('— говорит он', N), ('— Сейчас', F)],
 14: [('— Благодетели', S)],
 15: [('— Не рассуждайте', F)],
 16: [('Этот легко', F)],
 17: [('— Отцы наши', S)],
 18: [('— Не тово', F)],
 19: [('— Отцы', S)],
 20: [('— Дело-то', F)],
 22: [('— Тянул', S), ('— говорит он', N), ('— Чтоб тебя', S)],
 23: [('— А ты зачем', F), ('— сердится', N), ('— Я тяну', F)],
 24: [('— Сам ты', S)],
 25: [('— Ты думаешь', F)],
 26: [('— Света', S)],
 27: [('— Учи', F)],
 28: [('Не шевелись', F)],
 30: [('— Было б', F), ('— бормочет', N), ('— Этакая', F)],
 32: [('— Парршивый', S), ('— выговаривает', N), ('— Насажали', S)],
 33: [('— Поругайся', F), ('— бормочет', N), ('— Невежа', F)],
}
SCENES = [(1, '1_room'), (6, '2_mouth'), (11, '1_room'), (13, '2_mouth'), (16, '3_pull'), (24, '2_mouth'), (27, '3_pull'), (34, '4_leaving')]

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
