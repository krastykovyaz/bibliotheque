#!/usr/bin/env python3
"""Writes book.json (reading edition only: no voice scripts, no video scenes). Pictures and captions from make_art_family.py; a framed picture is placed
after the paragraph that contains its anchor (the English and Russian texts are aligned, so the number is the same in both)."""
import json, sys
sys.dont_write_bytecode = True
from make_art_family import PICS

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
FIG.sort(key=lambda f: (list(S).index(f["part"]), f["after"]))
ALT = {n: p[6] for n, p in PICS.items()}
ALT["cover"] = "It’s a Family Affair: the merchant Bolshov, his daughter Lipochka and his clerk Podkhalyuzin in the parlour"
B = {
 "slug": "its-a-family-affair", "prefix": "Its_a_Family_Affair", "lang": "en", "title": "It’s a Family Affair", "author": "Alexander Ostrovsky", "author_ru": "Александр Островский", "year": 1850,
 "title_original": "Свои люди — сочтёмся!",
 "publication_note": "a comedy in four acts, written in 1849, first printed in the magazine «Москвитянин» in 1850; kept off the stage until 1861",
 "source_note": ("Russian text from ru.wikisource.org (the page «Свои люди — сочтёмся (Островский)»), its words unaltered. "
                 "English translation made with AI (Claude) for this edition."),
 "translated_from": "the Russian original",
 "translation_credit": {"translator": "made with AI (Claude)", "year": 2026, "work": "It’s a Family Affair", "status": "a new translation made for this edition",
   "unverified": "Not revised by a human translator."},
 "parts": ["I", "II", "III", "IV"], "names": {"I": "Act One", "II": "Act Two", "III": "Act Three", "IV": "Act Four"},
 "art": OPEN, "art_alt": ALT, "art_desc": ALT, "figures": FIG,
 "glossary": [["patronymic", "Russians are addressed by first name and patronymic: Samson Silych is Samson, son of Sila. Lipochka and Lipa are short for Olimpiada (Alimpiyada)."],
   ["Psoich", "“son of Psoy”, an old church name that sounds like the word for a hound; hence the joke of “Psovich”."],
   ["merchant, guild", "merchants were a separate estate, ranked in guilds according to their capital."],
   ["the pit", "the debtors’ prison in Moscow."],
   ["balsam", "a bitter herb liqueur."],
   ["admiral’s hour", "noon, the customary time for a glass of vodka before eating."],
   ["St. George’s Day", "the one day when peasants might change masters, later abolished; “there’s a St. George’s Day for you” means a nasty surprise."],
   ["Faddei and Malanya", "“Take her, Faddei, she’s your Malanya” is a saying: she is yours."],
   ["Ivan the Great", "the tall bell tower in the Moscow Kremlin."],
   ["Ilyinka, Iversky chapel", "Ilyinka is the merchants’ street of Moscow; the Iversky chapel at the Kremlin approaches housed a revered icon of Our Lady."],
   ["pood", "about 16 kilograms."],
   ["rouble, kopeck", "a rouble is a hundred kopecks."],
   ["fourteenth class", "the lowest of the fourteen ranks of the civil service."]],
 "thumb_art": "family", "thumb_position": "50% 50%", "thumb_sub": "A COMEDY IN FOUR ACTS", "cover_bg": ["#3a1f24", "#6a4630"],
 "summary": "A Moscow merchant plans a sham bankruptcy to cheat his creditors, and signs everything over to his clerk. Ostrovsky’s first great comedy, 1850.",
 "site_description": ("The merchant Samson Silych Bolshov decides to declare himself bankrupt and pay his creditors a fraction of what he owes. To keep his property safe he signs it over "
                      "to his devoted clerk, Podkhalyuzin, and gives him his daughter Lipochka, who dreams of marrying an officer. The clerk has learnt his master’s lessons well. "
                      "Printed in 1850 and kept off the stage until 1861, «It’s a Family Affair» is Alexander Ostrovsky’s first great comedy. Four acts, in a new English translation "
                      "made with AI (Claude), with the Russian text."),
 "tags": ["Ostrovsky", "Alexander Ostrovsky", "It's a Family Affair", "Russian literature", "classic literature", "play", "comedy", "Moscow merchants", "public domain"],
 "hashtags": "#Ostrovsky #ItsaFamilyAffair #classicliterature #russianliterature #publicdomain",
 "text_note": "A new English translation made with AI (Claude) for this edition, aligned speech by speech with the Russian.",
 "ru": {"title": "Свои люди — сочтёмся!", "author": "Александр Островский", "names": {"I": "Действие первое", "II": "Действие второе", "III": "Действие третье", "IV": "Действие четвертое"},
   "note": "Комедия в четырех действиях в издании для чтения с оригинальными иллюстрациями.",
   "source_note": "Текст с ru.wikisource.org (страница «Свои люди — сочтёмся (Островский)»); слова не изменены.",
   "contents": "Содержание", "back": "О тексте",
   "small": "Текст пьесы находится в общественном достоянии. Иллюстрации сделаны для этого издания; имя говорящего набрано заглавными. Набрано шрифтом Lora (SIL Open Font License).",
   "description": "Купец Самсон Силыч Большов решает объявить себя банкротом и заплатить кредиторам лишь малую часть долга. Чтобы сберечь имущество, он переписывает его на преданного приказчика Подхалюзина и отдает за него дочь Липочку, мечтающую о военном. Приказчик хорошо усвоил уроки хозяина. Первая большая комедия Островского, напечатанная в 1850 году и не допускавшаяся на сцену до 1861-го."},
}
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(OPEN), "openers", len(FIG), "figures", [(f["part"], f["after"], f["art"]) for f in FIG])
