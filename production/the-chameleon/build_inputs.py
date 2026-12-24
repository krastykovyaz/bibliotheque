#!/usr/bin/env python3
"""Inputs of the Russian video. The Russian text is only cut into speaker rows (asserted). Run after make_book_json.py, in this folder."""
import json, os
N, O, Y, H, C, PR = "NARRATOR", "OCHUMELOV", "YELDYRIN", "KHRYUKIN", "CROWD", "PROKHOR"
TITLE_RU, TITLE_EN = "Хамелеон. Сценка Антона Чехова.", "A Chameleon. A sketch by Anton Chekhov."
VOICES = {N: "Charon", O: "Orus", Y: "Umbriel", H: "Fenrir", C: "Puck", PR: "Algenib"}
CUTS = {
 2: [("— Так ты кусаться", H), ("— слышит вдруг", N), ("— Ребята", H)],
 4: [("— Никак", Y), ("— говорит городовой", N)],
 6: [("— По какому", O), ("— спрашивает Очумелов", N), ("— Почему тут?", O)],
 7: [("— Иду я", H), ("— начинает Хрюкин", N), ("— Насчёт дров", H)],
 8: [("— Гм!", O), ("— говорит Очумелов строго", N), ("— Хорошо… Чья", O), ("— обращается надзиратель", N), ("— узнай", O)],
 9: [("— Это, кажись", C), ("— кричит кто-то", N)],
 10: [("— Генерала Жигалова?", O), ("— обращается Очумелов к Хрюкину", N), ("— Нешто", O)],
 11: [("— Он, ваше", C)],
 12: [("— Врёшь", H)],
 13: [("— Не рассуждать", O)],
 14: [("— Нет, это", Y), ("— глубокомысленно", N), ("— У генерала", Y)],
 15: [("— Ты это", O)],
 16: [("— Верно", Y)],
 17: [("— Я и сам", O)],
 18: [("— А может", Y), ("— думает вслух", N), ("— На морде", Y)],
 19: [("— Вестимо", C), ("— говорит голос", N)],
 20: [("— Гм!", O)],
 21: [("— Повар", Y)],
 22: [("— Выдумал", PR)],
 23: [("— И спрашивать", O), ("— говорит Очумелов", N), ("— Она бродячая", O)],
 24: [("— Это не наша", PR), ("— продолжает Прохор", N), ("— Это генералова", PR)],
 25: [("— Да разве", O), ("— спрашивает Очумелов", N), ("— Ишь ты", O)],
 26: [("— В гости", PR)],
 27: [("— Ишь ты", O)],
 29: [("— Я ещё", O), ("— грозит ему", N)],
}
SCENES = [(1, "1_square"), (2, "5_chase"), (5, "2_finger"), (10, "3_coat"), (20, "2_finger"), (21, "4_cook"), (28, "6_leaving")]
FOCUS = {"1_square": [[0.38, 0.6], [0.2, 0.6], [0.85, 0.65]], "5_chase": [[0.36, 0.75], [0.7, 0.7], [0.14, 0.45]],
         "2_finger": [[0.62, 0.55], [0.33, 0.6], [0.48, 0.75]], "3_coat": [[0.48, 0.55], [0.27, 0.6], [0.66, 0.75]],
         "4_cook": [[0.62, 0.55], [0.36, 0.6], [0.78, 0.8]], "6_leaving": [[0.3, 0.7], [0.82, 0.6], [0.55, 0.6]]}
FX = {}
ALT = {"5_chase": "The goldsmith sprawls on the ground by the woodyard after the running puppy", "6_leaving": "The cook leads the puppy away while the superintendent walks off across the square"}
RU = {"publication_note": "Впервые напечатано в журнале «Осколки» в 1884 году", "thumb_sub": "СЦЕНКА<br>АУДИОКНИГА", "hashtags": "#Чехов #аудиокнига #русскаяклассика",
      "tags": ["Чехов", "Антон Чехов", "Хамелеон", "рассказы Чехова", "аудиокнига", "школьная программа", "русская литература"]}

# ---- shared part: voice scripts, scenes, voices, video fields of book.json ----
B = json.load(open("book.json", encoding="utf-8"))
P = B["prefix"]
S_ = json.load(open("source_clean.json", encoding="utf-8"))
par = S_[0]["paragraphs"]
T = json.load(open("translation_en.json", encoding="utf-8"))["I"]
assert len(S_) == 1 and len(T) == len(par), (len(T), len(par))
assert all(1 <= n <= len(par) for n in CUTS)
dump = lambda o, f: json.dump(o, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
norm = lambda s: "".join(s.split())

rows = [{"id": 1, "part": "I", "paragraph": 0, "speaker": "NARRATOR", "text": TITLE_RU}]
for n, text in enumerate(par, 1):
    cuts = CUTS.get(n, [(text[:6].replace("\xa0", " "), "NARRATOR")])
    flat = text.replace("\xa0", " ")               # same length: the markers are searched here, the pieces cut from the original
    assert flat.startswith(cuts[0][0].replace("\xa0", " ")), (n, cuts[0][0])
    idx = [0]
    for b, _ in cuts[1:]:
        idx.append(flat.index(b, idx[-1] + 1))
    raw = [text[a:z] for a, z in zip(idx, idx[1:] + [len(text)])]
    assert "".join(raw) == text, n                       # the pieces join back to the paragraph exactly
    for (b, spk), piece in zip(cuts, raw):
        rows.append({"id": len(rows) + 1, "part": "I", "paragraph": n, "speaker": spk, "text": piece.strip()})
    mine = [r["text"] for r in rows if r["paragraph"] == n]
    assert norm("".join(mine)) == norm(text) and all(any(c.isalnum() for c in t) for t in mine), (n, mine)
assert norm("".join(r["text"] for r in rows[1:])) == norm("".join(par))
dump(rows, f"{P}_voice_script_ru.json")

# English script: one row per paragraph. Only used to place the scenes (make_video.py and make_audio_gemini.py map book.json
# scene ids from it to the Russian rows by paragraph). Not split by speaker: do that before any English voicing.
en = [{"id": 1, "part": "I", "paragraph": 0, "speaker": "NARRATOR", "text": TITLE_EN}]
en += [{"id": n + 1, "part": "I", "paragraph": n, "speaker": "NARRATOR", "text": t} for n, t in enumerate(T, 1)]
dump(en, f"{P}_voice_script.json")

assert {r["speaker"] for r in rows} == set(VOICES), {r["speaker"] for r in rows} ^ set(VOICES)
dump({k: {"voice": v, "style": ""} for k, v in VOICES.items()}, "voices_gemini.json")

B["scenes"] = [{"id": n + 1, "art": a} for n, a in SCENES]
assert all(os.path.exists(f"art/{s['art']}.svg") and s["art"] in FOCUS for s in B["scenes"])
dump(B["scenes"], "scenes.json")
B["focus"] = FOCUS
B["fx"] = FX
B["music"] = "calm"
B["thumb_position"] = "26% 50%"
B["art_alt"].update(ALT)
B["ru"].update(RU)
dump(B, "book.json")

words = sum(len(r["text"].split()) for r in rows)
chars = sum(len(r["text"]) for r in rows)
print(B["slug"], len(rows), "RU rows,", words, "words,", chars, "characters,", len(SCENES), "scenes")
