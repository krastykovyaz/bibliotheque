#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json (build_inputs.py)."""
import json
from make_art import PICTURES

K = ["I", "II", "III", "IV", "V"]
EN = ["The Cave God", "Firewood", "The Name Day", "Twilight", "The Blue Phial"]
RU = ["Пещерный бог", "Поленья", "Именины", "Сумерки", "Синий флакончик"]
ART = ["01_mammoth", "04_stairs", "07_name_day", "10_selikhov", "12_letters"]
ALT = {
    "01_mammoth": "A mammoth walking through the snow between tall dark houses that look like cliffs, under a winter moon",
    "02_cave_bedroom": "A dark bedroom with a red iron stove, a man squatting before it, a woman lying in bed, books, an axe and a few logs",
    "03_october": "Bare branches with the last yellow leaves against a blue October sky",
    "04_stairs": "A man with a pail going down a dark, iced staircase towards a lit door",
    "05_kitchen": "In a kitchen with a running tap, a neighbour with a reddish stubble and yellow teeth faces a man holding a pail",
    "06_woodpile": "A hand reaching in the dark towards a stack of logs between two doors",
    "07_name_day": "A morning by the blazing stove: a woman standing, a man setting out two cups of tea",
    "08_blue_room": "A memory of a blue room: a covered piano with a little wooden horse, an open window and the moon",
    "09_embankment": "Two people on a river embankment at sunset, a blue block of ice floating past",
    "10_selikhov": "A large man in a loose jacket laughing in the dim bedroom, a woman lying flat on the bed",
    "11_ice_study": "A frozen study drifting like an ice floe, with a grand piano, a sofa and two figures",
    "12_letters": "A man burning letters in the stove, a small blue bottle on the desk under a bare electric lamp",
    "13_night_caves": "Night streets like caves: crimson holes in the cliffs, people squatting by small fires, a faint mammoth above",
}
FOCUS = {"01_mammoth": [[0.45, 0.7], [0.08, 0.3], [0.8, 0.2]], "02_cave_bedroom": [[0.55, 0.75], [0.78, 0.75], [0.12, 0.55]],
         "04_stairs": [[0.48, 0.5], [0.88, 0.7], [0.15, 0.25]], "05_kitchen": [[0.52, 0.4], [0.24, 0.65], [0.75, 0.6]],
         "06_woodpile": [[0.45, 0.55], [0.2, 0.3], [0.65, 0.7]], "08_blue_room": [[0.3, 0.35], [0.76, 0.3], [0.47, 0.72]],
         "09_embankment": [[0.7, 0.68], [0.33, 0.75], [0.3, 0.4]], "11_ice_study": [[0.5, 0.7], [0.75, 0.6], [0.3, 0.55]],
         "12_letters": [[0.5, 0.35], [0.3, 0.8], [0.75, 0.75]], "13_night_caves": [[0.5, 0.7], [0.12, 0.45], [0.82, 0.55]]}
FX = {**{a: "snow" for a in ("01_mammoth", "13_night_caves")}, "03_october": "leaves",
      **{a: "flicker" for a in ("02_cave_bedroom", "05_kitchen", "07_name_day", "10_selikhov", "12_letters")}}

SRC_EN = ("Russian text from ru.wikisource.org (taken from az.lib.ru), compared with the copy at orwell.ru; a few evident misprints are corrected. "
          "The author does not divide the story: the five parts and their titles were made for this edition.")
SRC_RU = ("Текст из русской Викитеки (по az.lib.ru), сверен с копией на orwell.ru; исправлено несколько явных опечаток. "
          "У автора рассказ не делится на части: пять частей и их названия сделаны для этого издания.")

scenes = json.load(open("scenes.json"))
B = {
    "slug": "the-cave",
    "prefix": "The_Cave",
    "lang": "en",
    "title": "The Cave",
    "author": "Yevgeny Zamyatin",
    "author_ru": "Евгений Замятин",
    "year": 1920,
    "title_original": "Пещера",
    "publication_note": "written in 1920; first published in «Записки мечтателей», 1922, No. 5",
    "source_note": SRC_EN,
    "translated_from": "the Russian original",
    "parts": K,
    "names": dict(zip(K, EN)),
    "art": dict(zip(K, ART)),
    "scenes": scenes,
    "art_alt": ALT,
    "focus": FOCUS,
    "fx": FX,
    "glossary": [
        ["Mart", "Masha's short name for her husband, Martin Martinych."],
        ["Intercession, Our Lady of Kazan", "church feasts in October, by which people counted the autumn."],
        ["name day", "the feast of the saint one is named after; here 29 October."],
        ["Scriabin, Opus 74", "the last work of the composer Alexander Scriabin: five preludes for piano."],
        ["sazhen", "about 2.1 metres; firewood was measured by a stack of this size."],
        ["house committee", "after 1917, the residents' body that ran a building; its chairman had real power."],
        ["Hoffmann's drops", "a chemist's remedy of ether and alcohol."],
        ["Zinoviev", "Grigory Zinoviev, then the head of Soviet power in Petrograd."],
        ["Vasilyevsky Island", "a district of the city across the Neva."],
        ["Y.O.S.", "a mock Soviet abbreviation of a polite old farewell; in the Russian it is «ч.и.к.», “I have the honour to bow”."],
        ["ration cards", "coupons without which food could hardly be had."]],
    "thumb_art": "01_mammoth",
    "thumb_position": "50% 50%",
    "thumb_sub": "A STORY<br>FULL-CAST AUDIOBOOK",
    "cover_bg": ["#0a0e28", "#c3d0e4"],
    "summary": "Frozen Petrograd in the hungry winter after the revolution has become an ice age: houses are cliffs, rooms are caves, and the only god is a small iron stove. Tomorrow is Masha's name day, and Martin Martinych has no firewood.",
    "site_description": "Petrograd, the hungry winter after the revolution. The city has slid back into the Ice Age: mammoths trumpet among the cliffs that were once houses, and people retreat from cave to cave around an iron stove. Martin Martinych and his sick wife Masha have burnt almost everything. Tomorrow is her name day, and he wants to give her one warm day. Zamyatin's short story of 1920 is one of the most striking things in Russian prose of its time. A story for adult readers: it speaks of hunger, cold and illness, and its ending touches on suicide.",
    "tags": ["Zamyatin", "Yevgeny Zamyatin", "The Cave", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "short story", "public domain", "English audiobook"],
    "hashtags": "#Zamyatin #audiobook #classicliterature #russianliterature #publicdomain",
    "ru": {
        "title": "Пещера",
        "author": "Евгений Замятин",
        "names": dict(zip(K, RU)),
        "note": "Рассказ 1920 года. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU,
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия частей и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Петроград, голодная зима после революции. Город вернулся в ледниковый период: между скалами, которые были домами, трубит мамонт, а люди отступают из пещеры в пещеру вокруг чугунной печки. Мартин Мартиныч и его больная жена Маша сожгли почти всё. Завтра её именины, и ему хочется подарить ей один тёплый день. Рассказ Замятина 1920 года — одна из самых сильных вещей русской прозы того времени. Для взрослых читателей: в нём голод, холод и болезнь, а финал касается самоубийства.",
        "thumb_sub": "РАССКАЗ<br>АУДИОКНИГА ПО РОЛЯМ",
        "hashtags": "#Замятин #аудиокнига #русскаяклассика #пещера #общественноедостояние",
        "tags": ["Замятин", "Евгений Замятин", "Пещера", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "рассказ", "слушать книгу"],
    },
}
used = {s["art"] for s in scenes}
assert used == set(PICTURES) == set(ALT) and set(ART) <= used and set(FX) <= used and set(FOCUS) <= used, (used ^ set(PICTURES))
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures")
