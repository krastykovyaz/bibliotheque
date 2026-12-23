#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json (build_inputs.py)."""
import json
from make_art import PICTURES

K = ["I", "II", "III", "IV"]
EN = ["A Cold Evening", "The Widows' Gardens", "Peter's Night", "Both Ends of the Chain"]
RU = ["Холодный вечер", "Вдовьи огороды", "Ночь Петра", "Два конца цепи"]
ALT = {
    "01_woodcock": "A woodcock flying over a bare spring wood at dusk, ice needles on the puddles",
    "02_meadow_path": "A young man in a long coat walking against the wind along a meadow path, a small fire across the river and a dark village far off",
    "03_widows_gardens": "A tall old woman and her daughter by a bonfire in a ploughed field, a cauldron and spoons, horses by the river",
    "04_greeting": "The student holding his hands to the fire, the two widows facing him",
    "05_gethsemane": "A moonlit garden of olive trees: Peter asleep by a rock, and far off a figure kneeling in prayer",
    "06_courtyard": "A fire in an ancient courtyard at night: Peter warming his hands, a woman pointing at him, a cock on the wall",
    "07_tears": "The old widow hiding her tears with her sleeve by the fire, her daughter gazing without moving",
    "08_rider": "A labourer on horseback lit by the bonfire as the student walks away into the dark",
    "09_lone_fire": "The student looking back at a single fire shining in the darkness",
    "10_chain": "A golden chain joining two fires: one in the ancient courtyard, one in the widows' garden",
    "11_ferry": "The student crossing the river on a ferry, a narrow crimson strip of sunset and the village on the hill",
}
FOCUS = {"01_woodcock": [[0.55, 0.27], [0.27, 0.84], [0.7, 0.8]], "02_meadow_path": [[0.57, 0.62], [0.2, 0.62], [0.8, 0.53]],
         "03_widows_gardens": [[0.34, 0.65], [0.66, 0.75], [0.5, 0.7]], "04_greeting": [[0.36, 0.65], [0.69, 0.65], [0.52, 0.72]],
         "05_gethsemane": [[0.3, 0.78], [0.67, 0.6], [0.82, 0.2]], "06_courtyard": [[0.34, 0.72], [0.68, 0.65], [0.93, 0.15]],
         "07_tears": [[0.3, 0.4], [0.73, 0.65], [0.5, 0.75]], "08_rider": [[0.47, 0.55], [0.8, 0.75], [0.13, 0.7]],
         "09_lone_fire": [[0.3, 0.64], [0.72, 0.7], [0.5, 0.25]], "10_chain": [[0.18, 0.78], [0.5, 0.65], [0.84, 0.78]],
         "11_ferry": [[0.25, 0.54], [0.84, 0.35], [0.42, 0.65]]}
FX = {a: "flicker" for a in ("03_widows_gardens", "04_greeting", "06_courtyard", "07_tears", "08_rider")}

SRC_EN = ("Russian text from ru.wikisource.org (after the Complete Works in 30 volumes, vol. 8), compared with the copy at ilibrary.ru; one evident misprint "
          "is corrected. The author does not divide the story: the four parts and their titles were made for this edition.")
SRC_RU = ("Текст из русской Викитеки (по Полному собранию сочинений в 30 томах, т. 8), сверен с копией на ilibrary.ru; исправлена одна явная опечатка. "
          "У автора рассказ не делится на части: четыре части и их названия сделаны для этого издания.")

scenes = json.load(open("scenes.json"))
B = {
    "slug": "the-student",
    "prefix": "The_Student",
    "lang": "en",
    "title": "The Student",
    "author": "Anton Chekhov",
    "author_ru": "Антон Чехов",
    "year": 1894,
    "title_original": "Студент",
    "publication_note": "first published in «Русские ведомости», 15 April 1894, under the title «Вечером» (In the Evening)",
    "source_note": SRC_EN,
    "translated_from": "the Russian original",
    "parts": K,
    "names": dict(zip(K, EN)),
    "art": {"I": "01_woodcock"},
    "figures": [
        {"part": "II", "after": 1, "art": "03_widows_gardens", "caption": "The widows' gardens", "caption_ru": "Вдовьи огороды"},
        {"part": "III", "after": 6, "art": "06_courtyard", "caption": "In the high priest's courtyard", "caption_ru": "Во дворе первосвященника"},
        {"part": "IV", "after": 3, "art": "09_lone_fire", "caption": "He looked back", "caption_ru": "Он оглянулся"},
        {"part": "IV", "after": 5, "art": "11_ferry", "caption": "The ferry", "caption_ru": "На пароме"},
    ],
    "scenes": scenes,
    "art_alt": ALT,
    "focus": FOCUS,
    "fx": FX,
    "glossary": [
        ["theological academy", "the highest school of the Orthodox Church, for those who had finished a seminary."],
        ["sacristan", "the lowest of the church servants in a village parish, usually very poor."],
        ["woodcock shooting", "in spring, at dusk, hunters waited for woodcocks on their courting flight."],
        ["verst", "about 1.07 kilometres."],
        ["stove", "a large brick peasant stove, with room to lie on top."],
        ["Rurik, Ivan the Terrible, Peter", "rulers of the 9th, the 16th and the turn of the 18th century; Peter here is Peter the Great."],
        ["Good Friday", "a day of strict fasting before Easter."],
        ["Twelve Gospels", "the long service on the eve of Good Friday, at which twelve passages on the Passion are read."],
        ["the cock", "Peter's denial is told in all four Gospels (for example Luke 22). The student mixes in the old Church Slavonic words."],
        ["“You'll be rich”", "a saying: if someone does not recognise you at first, you are going to be rich."]],
    "thumb_art": "04_greeting",
    "thumb_position": "50% 50%",
    "thumb_sub": "A STORY<br>FULL-CAST AUDIOBOOK",
    "cover_bg": ["#0a1030", "#0b080c"],
    "summary": "On a cold Good Friday evening a hungry student stops at a bonfire kept by two widows and tells them how the Apostle Peter denied Christ. The old woman weeps, and everything looks different to him.",
    "site_description": "Good Friday evening in early spring. Winter has suddenly come back, and Ivan Velikopolsky, a student of the theological academy, walks home hungry and cold, thinking that life has always been like this and always will be. At a bonfire in a kitchen garden he tells two widows about another cold night, when the Apostle Peter warmed himself at a fire and three times denied his teacher. What happens next takes only a few lines. Chekhov's story of 1894 is one of his shortest, and he is said to have called it his favourite.",
    "tags": ["Chekhov", "Anton Chekhov", "The Student", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "short story", "Easter story", "public domain", "English audiobook"],
    "hashtags": "#Chekhov #audiobook #classicliterature #russianliterature #publicdomain",
    "ru": {
        "title": "Студент",
        "author": "Антон Чехов",
        "names": dict(zip(K, RU)),
        "note": "Рассказ 1894 года. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU,
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия частей и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Вечер Страстной пятницы ранней весной. Неожиданно вернулась зима, и студент духовной академии Иван Великопольский идёт домой голодный и озябший и думает, что так было всегда и всегда будет. У костра на огородах он рассказывает двум вдовам о другой холодной ночи, когда апостол Пётр грелся у огня и трижды отрёкся от учителя. То, что происходит потом, умещается в несколько строк. Один из самых коротких рассказов Чехова, который, по воспоминаниям современников, он называл своим любимым.",
        "thumb_sub": "РАССКАЗ<br>АУДИОКНИГА ПО РОЛЯМ",
        "hashtags": "#Чехов #аудиокнига #русскаяклассика #студент #общественноедостояние",
        "tags": ["Чехов", "Антон Чехов", "Студент", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "рассказ", "пасхальный рассказ", "слушать книгу"],
    },
}
used = {s["art"] for s in scenes}
assert used == set(PICTURES) == set(ALT) == set(FOCUS) and set(B["art"].values()) <= used and set(FX) <= used and {f["art"] for f in B["figures"]} <= used, (used ^ set(PICTURES))
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures")
