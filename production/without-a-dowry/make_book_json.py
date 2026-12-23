#!/usr/bin/env python3
"""Writes book.json (site-only package: no voice scripts, no video scenes). Pictures and captions from make_art_dowry.py; a framed picture is placed
after the paragraph that contains its anchor (the English and Russian texts are aligned, so the number is the same in both)."""
import json
from make_art_dowry import PICS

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
ALT["cover"] = "Without a Dowry: Larisa on the high bank of the Volga at dusk, a steamer on the river"
B = {
 "slug": "without-a-dowry", "prefix": "Without_a_Dowry", "lang": "en", "title": "Without a Dowry", "author": "Alexander Ostrovsky", "author_ru": "Александр Островский", "year": 1878,
 "title_original": "Бесприданница",
 "publication_note": "a drama in four acts, finished in 1878, first staged at the Maly Theatre in Moscow in November 1878, first printed in «Отечественные записки», 1879",
 "source_note": ("Russian text from ru.wikisource.org (the page «Бесприданница (Островский)/Версия 2», after the Complete Works of Ostrovsky, vol. 8, 1950), its words unaltered. "
                 "English translation made with AI (Claude) for this edition."),
 "translated_from": "the Russian original",
 "translation_credit": {"translator": "made with AI (Claude)", "year": 2026, "work": "Without a Dowry", "status": "a new translation made for this edition",
   "unverified": "Not revised by a human translator."},
 "parts": ["I", "II", "III", "IV"], "names": {"I": "Act One", "II": "Act Two", "III": "Act Three", "IV": "Act Four"},
 "art": OPEN, "art_alt": ALT, "art_desc": ALT, "figures": FIG,
 "glossary": [["Volga", "the great river of European Russia; the town of Bryakhimov, which is invented, stands on its high bank."],
   ["patronymic", "Russians are addressed by first name and patronymic: Larisa Dmitrievna is Larisa, daughter of Dmitry. Vasya is the short form of Vasily."],
   ["dowry", "the money and goods a bride brought with her; without one a girl of good family found it hard to marry."],
   ["merchant", "in Russia the merchants were a separate estate; by the 1870s the richest of them were taking over the fortunes of the gentry."],
   ["gypsies", "gypsy choirs were the fashionable entertainment of merchants and gentlemen. Ilya’s Romani words are followed by the author’s own translation."],
   ["verst", "about 1.07 kilometres."],
   ["rouble, kopeck", "a rouble is a hundred kopecks."],
   ["justice of the peace", "an elected local judge; Karandyshev hopes to be elected in a remote district."],
   ["Robert", "Meyerbeer’s opera «Robert le diable», in which the tempter is called Bertram."],
   ["The Songbirds", "the Russian title of Offenbach’s operetta «La Périchole»."]],
 "thumb_art": "o1", "thumb_position": "50% 50%", "thumb_sub": "A DRAMA IN FOUR ACTS", "cover_bg": ["#232848", "#2b3a30"],
 "summary": "On the eve of her marriage to a petty clerk, a girl with no dowry meets again the brilliant gentleman who once abandoned her. Ostrovsky’s drama of love and money, 1878.",
 "site_description": ("Larisa Ogudalova is beautiful, sings to the guitar and has no dowry. Tired of her mother’s open house and its paying suitors, she agrees to marry Karandyshev, a poor and vain clerk. "
                      "Then Paratov, the shipowner who left her a year before, steps ashore. First staged in 1878, «Without a Dowry» is one of Alexander Ostrovsky’s finest plays. "
                      "Four acts, in a new English translation made with AI (Claude), with the Russian text."),
 "tags": ["Ostrovsky", "Alexander Ostrovsky", "Without a Dowry", "Russian literature", "classic literature", "play", "drama", "Volga", "public domain"],
 "hashtags": "#Ostrovsky #WithoutaDowry #classicliterature #russianliterature #publicdomain",
 "text_note": "A new English translation made with AI (Claude) for this edition, aligned speech by speech with the Russian.",
 "ru": {"title": "Бесприданница", "author": "Александр Островский", "names": {"I": "Действие первое", "II": "Действие второе", "III": "Действие третье", "IV": "Действие четвертое"},
   "note": "Драма в четырех действиях в издании для чтения с оригинальными иллюстрациями.",
   "source_note": "Текст с ru.wikisource.org (страница «Бесприданница (Островский)/Версия 2», по Полному собранию сочинений Островского, т. 8, 1950); слова не изменены.",
   "contents": "Содержание", "back": "О тексте",
   "small": "Текст пьесы находится в общественном достоянии. Иллюстрации сделаны для этого издания; имя говорящего набрано заглавными. Набрано шрифтом Lora (SIL Open Font License).",
   "description": "Лариса Огудалова красива, поет под гитару и не имеет приданого. Устав от открытого дома матери и платящих женихов, она соглашается выйти за бедного и самолюбивого чиновника Карандышева. И тут на берег сходит Паратов, бросивший ее год назад. Одна из лучших пьес Островского, 1878."},
}
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(OPEN), "openers", len(FIG), "figures", [(f["part"], f["after"]) for f in FIG])
