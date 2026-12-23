#!/usr/bin/env python3
"""Writes book.json (reading edition only: no voice scripts, no video scenes). Pictures and captions from make_art_wit.py; a framed picture is placed
after the paragraph that contains its anchor (the English and Russian texts are aligned, so the number is the same in both).
Run:  python parse.py && python build_inputs.py && python make_art_wit.py && python make_book_json.py"""
import json, sys
sys.dont_write_bytecode = True
from make_art_wit import PICS

S = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
OPEN = {p[0]: n for n, p in PICS.items() if p[3] is None}
FIG = []
for n, (act, _, _, anchor, cap, cap_ru, _) in PICS.items():
    if anchor is None:
        continue
    plain = [x for x in S[act] if not x.startswith("§ ")]
    hits = [i + 1 for i, x in enumerate(plain) if anchor in x]
    assert hits, (n, anchor)
    FIG.append({"part": act, "after": hits[0], "art": n, "caption": cap, "caption_ru": cap_ru})
FIG.sort(key=lambda f: (["I", "II", "III", "IV"].index(f["part"]), f["after"]))
ALT = {n: p[6] for n, p in PICS.items()}
ALT["cover"] = "Woe from Wit: Chatsky, Sophia, Molchalin and Famusov in the entrance hall of Famusov's house at night"
B = {
 "slug": "woe-from-wit", "prefix": "Woe_from_Wit", "lang": "en", "title": "Woe from Wit", "author": "Alexander Griboedov", "author_ru": "Александр Грибоедов",
 "year": 1824, "title_original": "Горе от ума",
 "publication_note": "a comedy in verse in four acts, written 1822-1824; parts were printed in 1825, the whole play in a censored edition in 1833",
 "note": "A comedy in verse in four acts, in a new English verse translation, speech for speech, made by AI (Claude) for this edition.",
 "source_note": ("Russian text from ru.wikisource.org (the page «Горе от ума (Грибоедов)/ПСС 1911 (ВТ)»), its words unaltered. "
                 "The English verse translation was made for this edition by AI (Claude, by Anthropic) from the Russian; it keeps the speeches and the lines "
                 "one for one, with its own rhymes."),
 "translated_from": "the Russian original",
 "translation_credit": {"translator": "AI (Claude)", "year": 2026, "work": "Woe from Wit",
   "status": "made for this edition; no earlier English translation was used",
   "unverified": "The translation has not been reviewed line by line by a human reader."},
 "parts": ["I", "II", "III", "IV"], "names": {"I": "Act One", "II": "Act Two", "III": "Act Three", "IV": "Act Four"},
 "art": OPEN, "art_alt": ALT, "art_desc": ALT, "figures": FIG,
 "glossary": [["patronymic", "Russians are addressed by first name and father’s name: Sofya Pavlovna is Sophia, daughter of Pavel."],
   ["English Club", "an exclusive gentlemen’s club in Moscow."],
   ["Kuznetsky Bridge", "a Moscow street of French fashion shops."],
   ["carbonari", "members of a secret revolutionary society in Italy; to Famusov’s circle, any dangerous freethinker."],
   ["Voltairian", "a follower of Voltaire, that is, a sceptic and a freethinker."],
   ["chamberlain’s key", "a golden key worn on the coat as the badge of a court rank."],
   ["assessor", "a middle rank in the civil service."],
   ["Lancasterian schools", "schools where older pupils taught the younger; thought suspiciously liberal."],
   ["Jacobin, freemason", "words used here for any enemy of order."],
   ["Princess Marya Alexevna", "never appears; her opinion is what Famusov fears most."]],
 "thumb_art": "o3", "thumb_position": "50% 50%", "thumb_sub": "A COMEDY IN VERSE", "cover_bg": ["#1d2038", "#544a48"],
 "summary": "Chatsky returns to Moscow after three years abroad and finds his beloved in love with a toady. Griboyedov’s comedy in verse, 1824.",
 "site_description": ("Chatsky comes back to Moscow after three years away and hurries to Sophia, the daughter of the official Famusov. She has grown cold: she loves "
                      "her father’s meek secretary, Molchalin. In one day Chatsky quarrels with all of Famusov’s world, and by night that world has declared him mad. "
                      "Alexander Griboedov’s «Woe from Wit» (1824) gave the Russian language dozens of sayings and is a classic of the school course. Four acts, in a "
                      "new English verse translation made by AI (Claude), with the Russian text."),
 "tags": ["Griboedov", "Alexander Griboedov", "Woe from Wit", "Russian literature", "classic literature", "play", "comedy", "verse", "public domain"],
 "hashtags": "#Griboedov #WoeFromWit #classicliterature #russianliterature #publicdomain",
 "text_note": "A new English verse translation made by AI (Claude) for this edition, aligned speech by speech and line by line with the Russian.",
 "ru": {"title": "Горе от ума", "author": "Александр Грибоедов", "names": {"I": "Действие первое", "II": "Действие второе", "III": "Действие третье", "IV": "Действие четвертое"},
   "note": "Комедия в четырех действиях в стихах в издании для чтения с оригинальными иллюстрациями.",
   "source_note": "Текст с ru.wikisource.org (страница «Горе от ума (Грибоедов)/ПСС 1911 (ВТ)»), слова не изменялись.",
   "contents": "Содержание", "back": "О тексте",
   "small": "Текст пьесы находится в общественном достоянии. Иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
   "description": "Чацкий после трех лет отсутствия возвращается в Москву и спешит к Софии, дочери чиновника Фамусова. Но она полюбила тихого секретаря отца, Молчалина. За один день Чацкий ссорится со всем фамусовским обществом, и к ночи оно объявляет его сумасшедшим. Знаменитая комедия Александра Грибоедова в стихах, 1824."},
}
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(OPEN), "openers", len(FIG), "figures", [(f["part"], f["after"], f["art"]) for f in FIG])
