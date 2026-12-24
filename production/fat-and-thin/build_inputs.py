#!/usr/bin/env python3
"""Inputs of the Russian video. The Russian text is only cut into speaker rows (asserted). Run after make_book_json.py, in this folder."""
import json, os
N, F, T_ = "NARRATOR", "FAT", "THIN"
TITLE_RU, TITLE_EN = "Толстый и тонкий. Рассказ Антона Чехова.", "Fat and Thin. A story by Anton Chekhov."
VOICES = {N: "Charon", F: "Orus", T_: "Puck"}
CUTS = {
 2: [("— Порфирий", F), ("— воскликнул", N), ("— Ты ли это?", F)],
 3: [("— Батюшки", T_), ("— изумился", N), ("— Миша!", T_)],
 5: [("— Милый мой", T_), ("— начал тонкий", N), ("— Вот не ожидал", T_)],
 7: [("— В гимназии", T_), ("— продолжал тонкий", N), ("— Помнишь", T_)],
 9: [("— Ну, как", F), ("— спросил толстый", N), ("— Служишь где?", F)],
 10: [("— Служу", T_)],
 11: [("— Нет, милый", F), ("— сказал толстый", N), ("— Я уже", F)],
 13: [("— Я, ваше", T_)],
 14: [("— Ну, полно", F), ("— поморщился", N), ("— Для чего", F)],
 15: [("— Помилуйте", T_), ("— захихикал", N), ("— Милостивое", T_)],
}
SCENES = [(1, "1_meeting"), (5, "2_family"), (9, "1_meeting"), (12, "3_bow"), (16, "4_farewell")]
FOCUS = {"1_meeting": [[0.45, 0.6], [0.33, 0.55], [0.8, 0.7]], "2_family": [[0.72, 0.6], [0.33, 0.6], [0.55, 0.55]],
         "3_bow": [[0.45, 0.6], [0.25, 0.55], [0.75, 0.65]], "4_farewell": [[0.4, 0.65], [0.27, 0.55], [0.72, 0.65]]}
FX = {}
ALT = {"4_farewell": "The fat man turns away and gives his hand behind him; the thin man bows and takes it"}
RU = {"publication_note": "Впервые напечатано в 1883 году", "thumb_sub": "РАССКАЗ<br>АУДИОКНИГА", "hashtags": "#Чехов #аудиокнига #русскаяклассика",
      "tags": ["Чехов", "Антон Чехов", "Толстый и тонкий", "рассказы Чехова", "аудиокнига", "школьная программа", "русская литература"]}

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
B["art_alt"].update(ALT)
B["ru"].update(RU)
dump(B, "book.json")

words = sum(len(r["text"].split()) for r in rows)
chars = sum(len(r["text"]) for r in rows)
print(B["slug"], len(rows), "RU rows,", words, "words,", chars, "characters,", len(SCENES), "scenes")
