#!/usr/bin/env python3
"""Inputs of the Russian video. The Russian text is only cut into speaker rows (asserted). Run after make_book_json.py, in this folder."""
import json, os
N, CH, G, W = "NARRATOR", "CHERVYAKOV", "GENERAL", "WIFE"
TITLE_RU, TITLE_EN = "Смерть чиновника. Рассказ Антона Чехова.", "The Death of a Government Clerk. A story by Anton Chekhov."
VOICES = {N: "Charon", CH: "Achird", G: "Algenib", W: "Despina"}
CUTS = {
 2: [("«Я его", CH), ("— подумал Червяков.", N), ("— Не мой", CH)],
 4: [("— Извините", CH)],
 5: [("— Ничего", G)],
 6: [("— Ради бога", CH)],
 7: [("— Ах, сидите", G)],
 10: [("— Я вас", CH)],
 11: [("— Ах, полноте", G), ("— сказал генерал", N)],
 12: [("«Забыл", CH), ("— подумал Червяков", N), ("— И говорить", CH)],
 14: [("— А все-таки", W), ("— сказала она.", N), ("— Подумает", W)],
 15: [("— То-то", CH)],
 17: [("— Вчера", CH), ("— начал докладывать", N), ("— я чихнул-с", CH)],
 18: [("— Какие пустяки", G), ("— обратился генерал", N)],
 19: [("«Говорить", CH), ("— подумал Червяков", N), ("— Сердится", CH)],
 21: [("— Ваше", CH)],
 23: [("— Да вы", G), ("— сказал он", N)],
 24: [("«Какие же", CH), ("— подумал Червяков.", N), ("— Вовсе", CH)],
 26: [("— Я вчера", CH), ("— забормотал он", N), ("— не для того", CH)],
 27: [("— Пошел", G), ("— гаркнул", N)],
 28: [("— Что-с?", CH), ("— спросил шёпотом", N)],
 29: [("— Пошел", G), ("— повторил", N)],
}
SCENES = [(1, "1_sneeze"), (9, "5_interval"), (13, "6_home"), (16, "2_reception"), (24, "7_street"), (26, "3_be_off"), (30, "4_sofa")]
FOCUS = {"1_sneeze": [[0.42, 0.55], [0.55, 0.55], [0.84, 0.35]], "5_interval": [[0.53, 0.6], [0.65, 0.5], [0.15, 0.65]],
         "6_home": [[0.28, 0.65], [0.68, 0.65], [0.5, 0.7]], "2_reception": [[0.53, 0.65], [0.17, 0.65], [0.65, 0.55]],
         "7_street": [[0.52, 0.65], [0.6, 0.3], [0.25, 0.5]], "3_be_off": [[0.45, 0.55], [0.22, 0.65], [0.68, 0.6]],
         "4_sofa": [[0.38, 0.72], [0.78, 0.4], [0.82, 0.8]]}
FX = {"1_sneeze": "flicker", "5_interval": "flicker", "6_home": "flicker", "4_sofa": "flicker"}
ALT = {"5_interval": "In the interval the clerk approaches the general in the theatre foyer", "6_home": "At home the clerk tells his wife about the sneeze",
       "7_street": "The clerk walks home in the evening, thinking about a letter"}
RU = {"publication_note": "Впервые напечатано в журнале «Осколки» в 1883 году с подзаголовком «Случай»", "thumb_sub": "РАССКАЗ<br>АУДИОКНИГА", "hashtags": "#Чехов #аудиокнига #русскаяклассика",
      "tags": ["Чехов", "Антон Чехов", "Смерть чиновника", "рассказы Чехова", "аудиокнига", "школьная программа", "русская литература"]}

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
B["thumb_position"] = "24% 50%"
B["art_alt"].update(ALT)
B["ru"].update(RU)
dump(B, "book.json")

words = sum(len(r["text"].split()) for r in rows)
chars = sum(len(r["text"]) for r in rows)
print(B["slug"], len(rows), "RU rows,", words, "words,", chars, "characters,", len(SCENES), "scenes")
