#!/usr/bin/env python3
"""Writes book.json (site-only package: no voice scripts, no video scenes). Pictures and captions from make_art_storm.py; a framed picture is placed
after the paragraph that contains its anchor (the English and Russian texts are aligned, so the number is the same in both)."""
import json
from make_art_storm import PICS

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
ALT["cover"] = "The Storm: Katerina on the high bank of the Volga under a thunderstorm"
B = {
 "slug": "the-storm", "prefix": "The_Storm", "lang": "en", "title": "The Storm", "author": "Alexander Ostrovsky", "author_ru": "Александр Островский", "year": 1859, "title_original": "Гроза",
 "publication_note": "a drama in five acts, written 1859, first staged in November 1859, first printed in «Библиотека для чтения», January 1860",
 "source_note": ("Russian text from ru.wikisource.org (the page «Гроза (Островский)/ПСС 1950», after the Complete Works of Ostrovsky, vol. 2, 1950), unaltered. "
                 "English translation by Constance Garnett, Project Gutenberg ebook #7991, without its introduction. A few short stage directions and one sentence that her version leaves out "
                 "were translated for this edition, and her scene numbering follows the Russian."),
 "translated_from": "the Russian original (existing English translation by Constance Garnett, 1899; Project Gutenberg #7991)",
 "translation_credit": {"translator": "Constance Garnett", "year": 1899, "work": "The Storm", "gutenberg_id": 7991, "url": "https://www.gutenberg.org/ebooks/7991",
   "status": "public domain in the United States (Project Gutenberg lists it so; the translator died in 1946)",
   "unverified": "The Gutenberg file gives no year; the introduction is dated November 1898, and 1899 comes from the usual bibliographic record.",
   "additions": "Translated for this edition: the directions «Kuligin goes out», «Exeunt» before the last verse of Act III, «Caresses him», «Bows», «The end», and the sentence «We've run ourselves off our feet looking»."},
 "parts": ["I", "II", "III", "IV", "V"], "names": {"I": "Act One", "II": "Act Two", "III": "Act Three", "IV": "Act Four", "V": "Act Five"},
 "art": OPEN, "art_alt": ALT, "art_desc": ALT, "figures": FIG,
 "glossary": [["Volga", "the great river of European Russia; the town of Kalinov, which is invented, stands on its high bank."],
   ["patronymic", "Russians are addressed by first name and patronymic: Marfa Ignatievna is Marfa, daughter of Ignat. Katia and Tisha are the short forms of Katerina and Tihon."],
   ["Kabanikha", "the town’s name for Madame Kabanova, from «kaban», a wild boar."],
   ["Dikoy", "the merchant’s surname means “wild”."],
   ["merchant", "in Russia the merchants were a separate estate with their own customs; their households were often strictly patriarchal."],
   ["pilgrim woman", "a wanderer who goes from shrine to shrine and is fed in pious houses in return for her tales."],
   ["vespers", "the evening church service."],
   ["perpetual motion", "Kuligin’s dream of a machine that would run for ever; he hopes to win the prize of a million with it."],
   ["Lithuania", "the townsfolk, looking at the old wall paintings, recall the Polish-Lithuanian invasion of the early 1600s only as a legend."],
   ["rouble, kopeck", "a rouble is a hundred kopecks."]],
 "thumb_art": "o1", "thumb_position": "50% 50%", "thumb_sub": "A DRAMA IN FIVE ACTS", "cover_bg": ["#2a2f42", "#31402c"],
 "summary": "In a merchant town on the Volga, a young wife stifled by her mother-in-law falls in love with another man. Ostrovsky’s drama of conscience and tyranny, 1859.",
 "site_description": ("Katerina has married into the house of the Kabanovs, ruled by her mother-in-law, a rich merchant’s widow who calls her tyranny piety. When her husband leaves town, she meets Boris, "
                      "the nephew of the bully Dikoy, at night in the ravine below the garden. But she cannot lie, and a thunderstorm brings the truth out. First staged in 1859, «The Storm» is the best-known "
                      "play of Alexander Ostrovsky and a classic of the Russian school course. Five acts, in Constance Garnett’s English translation, with the Russian text."),
 "tags": ["Ostrovsky", "Alexander Ostrovsky", "The Storm", "Russian literature", "classic literature", "play", "drama", "Volga", "public domain"],
 "hashtags": "#Ostrovsky #TheStorm #classicliterature #russianliterature #publicdomain",
 "text_note": ("Constance Garnett’s English translation, aligned speech by speech with the Russian. A few short stage directions and one sentence that she leaves out were translated for this edition; "
               "her scene numbering follows the Russian."),
 "ru": {"title": "Гроза", "author": "Александр Островский", "names": {"I": "Действие первое", "II": "Действие второе", "III": "Действие третье", "IV": "Действие четвертое", "V": "Действие пятое"},
   "note": "Драма в пяти действиях в издании для чтения с оригинальными иллюстрациями.",
   "source_note": "Текст с ru.wikisource.org (страница «Гроза (Островский)/ПСС 1950», по Полному собранию сочинений Островского, т. 2, 1950), без изменений.",
   "contents": "Содержание", "back": "О тексте",
   "small": "Текст пьесы находится в общественном достоянии. Иллюстрации сделаны для этого издания; имя говорящего набрано заглавными. Набрано шрифтом Lora (SIL Open Font License).",
   "description": "Катерина замужем за сыном богатой купчихи Кабановой, которая прикрывает самодурство благочестием. Когда муж уезжает, она встречается с Борисом, племянником самодура Дикого. Но лгать Катерина не умеет, и гроза выводит правду наружу. Самая известная пьеса Островского, 1859."},
}
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(OPEN), "openers", len(FIG), "figures", [(f["part"], f["after"]) for f in FIG])
