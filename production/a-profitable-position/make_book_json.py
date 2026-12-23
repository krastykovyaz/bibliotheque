#!/usr/bin/env python3
"""Writes book.json (reading edition: no voice scripts, no video scenes). Pictures and captions from make_art.py; a framed picture is placed
after the paragraph that contains its anchor (the English and Russian texts are aligned, so the number is the same in both)."""
import json, sys
sys.dont_write_bytecode = True
from make_art import PICS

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
ALT = {n: p[6] for n, p in PICS.items()}
ALT["cover"] = "A Profitable Position: Zhadov and Polina in the great room of a rich official's house"
B = {
 "slug": "a-profitable-position", "prefix": "A_Profitable_Position", "lang": "en", "title": "A Profitable Position", "author": "Alexander Ostrovsky", "author_ru": "Александр Островский", "year": 1857,
 "title_original": "Доходное место",
 "publication_note": "a comedy in five acts, written in 1856 and first printed in the magazine «Русская беседа» in 1857",
 "source_note": ("Russian text from ru.wikisource.org (the page «Доходное место (Островский)», taken from az.lib.ru, which names the edition: Москва, «ЭКСМО», 2004), its words unaltered. "
                 "English translation made with AI (Claude) for this edition."),
 "translated_from": "the Russian original",
 "translation_credit": {"translator": "made with AI (Claude)", "year": 2026, "work": "A Profitable Position", "status": "a new translation made for this edition",
   "unverified": "Not revised by a human translator."},
 "parts": ["I", "II", "III", "IV", "V"], "names": {"I": "Act One", "II": "Act Two", "III": "Act Three", "IV": "Act Four", "V": "Act Five"},
 "art": OPEN, "art_alt": ALT, "art_desc": ALT, "figures": FIG,
 "glossary": [["patronymic", "Russians are addressed by first name and patronymic: Vasily Nikolaich is Vasily, son of Nikolai. Vasya is the short form of Vasily."],
   ["-s, sir, ma’am", "in the Russian, clerks and servants tack a little «-с» (short for «sir») on to their words; here it is given as “sir” or “ma’am”."],
   ["head of a desk", "a middle rank in a government office, the clerk in charge of one section of its business."],
   ["collegiate assessor", "a civil rank, the eighth of fourteen in the Table of Ranks."],
   ["our general", "a high civil official was addressed as a general."],
   ["cupped", "Yusov had cupping glasses set on him, a common remedy."],
   ["packed off for a soldier", "in Russian, «under the red cap»: sent into the army as a punishment."],
   ["the organ", "a mechanical organ, which taverns kept to play popular tunes."],
   ["Marina Grove", "a place of popular outings on the edge of Moscow."],
   ["Luchinushka", "a folk song about a splinter of birch burnt for light."],
   ["rouble", "a hundred kopecks."]],
 "thumb_art": "o1", "thumb_position": "50% 50%", "thumb_sub": "A COMEDY IN FIVE ACTS", "cover_bg": ["#3a1820", "#8a5a34"],
 "summary": "A young graduate who will not take bribes marries for love on a clerk’s salary, and his pretty wife wants to live like other people. Ostrovsky’s comedy of officialdom, 1857.",
 "site_description": ("Zhadov, fresh from the university, despises bribes and breaks with his rich uncle, a high official. He marries Polina, a poor widow’s daughter, and tries to live on honest work. "
                      "But Polina’s mother and sister know what a husband is for, and at last he is pushed to go and ask for a profitable position. "
                      "Alexander Ostrovsky’s comedy of 1857, five acts, in a new English translation made with AI (Claude), with the Russian text."),
 "tags": ["Ostrovsky", "Alexander Ostrovsky", "A Profitable Position", "Russian literature", "classic literature", "play", "comedy", "public domain"],
 "hashtags": "#Ostrovsky #AProfitablePosition #classicliterature #russianliterature #publicdomain",
 "text_note": "A new English translation made with AI (Claude) for this edition, aligned speech by speech with the Russian.",
 "ru": {"title": "Доходное место", "author": "Александр Островский", "names": {"I": "Действие первое", "II": "Действие второе", "III": "Действие третье", "IV": "Действие четвертое", "V": "Действие пятое"},
   "note": "Комедия в пяти действиях в издании для чтения с оригинальными иллюстрациями.",
   "source_note": "Текст с ru.wikisource.org (страница «Доходное место (Островский)», по az.lib.ru; там указано издание: Москва, «ЭКСМО», 2004); слова не изменены.",
   "contents": "Содержание", "back": "О тексте",
   "small": "Текст пьесы находится в общественном достоянии. Иллюстрации сделаны для этого издания; имя говорящего набрано заглавными. Набрано шрифтом Lora (SIL Open Font License).",
   "description": "Жадов, недавний студент, презирает взятки и порывает с богатым дядей, важным чиновником. Он женится на Полине, дочери бедной вдовы, и пытается жить честным трудом. Но мать и сестра Полины знают, для чего нужен муж, и наконец его толкают идти просить доходного места. Комедия Островского, 1857."},
}
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(OPEN), "openers", len(FIG), "figures", [(f["part"], f["after"]) for f in FIG])
