#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json (build_inputs.py)."""
import json
from make_art import PICTURES

P = "The_Man_in_a_Case"
K = ["I", "II", "III", "IV", "V"]
EN = ["A Case of His Own", "Matchmaking", "The Bicycle", "The Staircase", "A Moonlit Night"]
RU = ["Свой футляр", "Сватовство", "Велосипед", "Лестница", "Лунная ночь"]
ALT = {
    "01_barn": "A moonlit night: an old man with long moustaches smokes a pipe at the door of a barn, a bearded schoolmaster lies on the hay inside, two dogs nearby",
    "02_mavra": "A peasant woman in a red kerchief sitting behind a great white stove, the moon in the window",
    "03_galoshes": "Belikov on a sunny street in a long coat with the collar up, dark spectacles, galoshes and an umbrella, passers-by in summer clothes",
    "04_anthropos": "Belikov raising a finger before a blackboard with the Greek word anthropos, three boys at their desks",
    "05_council": "A staff meeting: Belikov lecturing at the middle of a green table, the other masters dejected",
    "05b_home": "Belikov in a nightcap at supper behind closed shutters and a bolted door, his old cook standing with folded arms",
    "06_bed": "Belikov in a curtained bed with the blanket drawn up to his spectacles, a shadow in the lighted doorway",
    "07_nameday": "Varenka singing at a name-day party, the masters and Belikov listening",
    "08_theatre": "In a theatre box, radiant Varenka with a fan and beside her a small hunched Belikov",
    "09_street": "Kovalenko in an embroidered shirt striding down the street with books and a knotted stick, his sister arguing behind him",
    "10_portrait": "Belikov by lamplight over a framed portrait of Varenka",
    "10b_walk": "Belikov and Varenka walking among blossoming trees at evening",
    "11_caricature": "The caricature: Belikov in galoshes under his umbrella with Varenka on his arm, captioned with a heart and the Greek word anthropos",
    "12_bicycles": "Varenka and her brother riding bicycles past Belikov, who throws up his hands in horror",
    "13_visit": "Belikov visiting Kovalenko, a samovar between them and a bicycle by the wall",
    "13b_quarrel": "Kovalenko, crimson with anger, pointing at a pale and horrified Belikov",
    "14_stairs": "Belikov tumbling down a steep staircase, galoshes flying, as Varenka and two ladies look on from below",
    "15_funeral": "A funeral in the rain: everyone under umbrellas around the coffin",
    "16_village": "A long village street under the moon, cottages, haystacks and sleeping willows",
    "17_pipe": "Ivan Ivanych sitting at the barn door smoking his little pipe while his companion sleeps",
}
FOCUS = {"01_barn": [[0.67, 0.6], [0.36, 0.7], [0.87, 0.2]], "02_mavra": [[0.84, 0.62], [0.6, 0.72], [0.23, 0.38]],
         "03_galoshes": [[0.48, 0.32], [0.48, 0.75], [0.78, 0.72]], "04_anthropos": [[0.7, 0.45], [0.34, 0.33], [0.3, 0.8]],
         "05_council": [[0.5, 0.4], [0.24, 0.55], [0.78, 0.55]], "05b_home": [[0.45, 0.48], [0.76, 0.55], [0.55, 0.68]],
         "06_bed": [[0.28, 0.56], [0.84, 0.55], [0.5, 0.4]], "07_nameday": [[0.5, 0.48], [0.68, 0.7], [0.2, 0.65]],
         "08_theatre": [[0.4, 0.45], [0.63, 0.5], [0.5, 0.6]], "09_street": [[0.66, 0.55], [0.34, 0.55], [0.15, 0.72]],
         "10_portrait": [[0.46, 0.4], [0.57, 0.58], [0.2, 0.3]], "10b_walk": [[0.5, 0.55], [0.76, 0.5], [0.2, 0.45]],
         "11_caricature": [[0.43, 0.4], [0.57, 0.45], [0.5, 0.82]], "12_bicycles": [[0.34, 0.65], [0.86, 0.48], [0.61, 0.65]],
         "13_visit": [[0.22, 0.52], [0.68, 0.52], [0.83, 0.63]], "13b_quarrel": [[0.3, 0.42], [0.62, 0.45], [0.82, 0.65]],
         "14_stairs": [[0.47, 0.48], [0.16, 0.62], [0.82, 0.18]], "15_funeral": [[0.5, 0.82], [0.25, 0.5], [0.72, 0.42]],
         "16_village": [[0.5, 0.62], [0.74, 0.15], [0.32, 0.72]], "17_pipe": [[0.47, 0.55], [0.18, 0.7], [0.78, 0.2]]}
FX = {"02_mavra": "flicker", "05b_home": "flicker", "10_portrait": "flicker", "15_funeral": "rain"}

SRC_EN = ("Russian text from ru.wikisource.org (the copy of ilibrary.ru, after the Complete Works in 30 volumes, vol. 10), compared with the copy at "
          "ilibrary.ru. The author does not divide the story: the five parts and their titles were made for this edition.")
SRC_RU = ("Текст из русской Викитеки (копия ilibrary.ru, по Полному собранию сочинений в 30 томах, т. 10), сверен с копией на ilibrary.ru. "
          "У автора рассказ не делится на части: пять частей и их названия сделаны для этого издания.")

scenes = json.load(open("scenes.json"))
B = {
    "slug": "the-man-in-a-case",
    "prefix": P,
    "lang": "en",
    "title": "The Man in a Case",
    "author": "Anton Chekhov",
    "author_ru": "Антон Чехов",
    "year": 1898,
    "title_original": "Человек в футляре",
    "publication_note": "first published in the magazine «Русская мысль», 1898, no. 7; the first story of the “little trilogy” (with Gooseberries and About Love)",
    "source_note": SRC_EN,
    "translated_from": "the Russian original",
    "parts": K,
    "names": dict(zip(K, EN)),
    "art": {"I": "01_barn", "II": "07_nameday", "III": "10b_walk", "IV": "13_visit", "V": "06_bed"},
    "figures": [
        {"part": "I", "after": 4, "art": "03_galoshes", "caption": "Even in very fine weather", "caption_ru": "Даже в очень хорошую погоду"},
        {"part": "I", "after": 8, "art": "05_council", "caption": "At the staff meeting", "caption_ru": "На педагогическом совете"},
        {"part": "II", "after": 11, "art": "08_theatre", "caption": "In the headmaster's wife's box", "caption_ru": "В ложе директорши"},
        {"part": "III", "after": 7, "art": "11_caricature", "caption": "The caricature", "caption_ru": "Карикатура"},
        {"part": "III", "after": 11, "art": "12_bicycles", "caption": "“We are going on ahead!”", "caption_ru": "«А мы вперёд едем!»"},
        {"part": "IV", "after": 18, "art": "14_stairs", "caption": "Down the stairs", "caption_ru": "Вниз по лестнице"},
        {"part": "V", "after": 2, "art": "15_funeral", "caption": "Galoshes and umbrellas", "caption_ru": "В калошах и с зонтами"},
        {"part": "V", "after": 9, "art": "16_village", "caption": "Midnight in the village", "caption_ru": "Полночь в селе"},
    ],
    "scenes": scenes,
    "art_alt": ALT,
    "focus": FOCUS,
    "fx": FX,
    "glossary": [
        ["village elder", "the head of a village community, chosen by the peasants."],
        ["Anthropos", "the Greek for “man, human being”."],
        ["Shchedrin, Turgenev, Buckle", "the satirist and the novelist of liberal Russia, and the English historian H. T. Buckle, much read by Russians of progressive views."],
        ["Lenten food", "on fast days the Orthodox Church forbids meat, butter and other animal food."],
        ["Little Russian", "the name then used for Ukrainian. “The Winds Are Blowing” is a well-known Ukrainian song."],
        ["kabak", "Ukrainian for a pumpkin; in Russian, a low tavern."],
        ["red and blue ones", "in the south, tomatoes and aubergines."],
        ["kolossalische Skandal", "German: a colossal scandal."],
        ["The Bloodsucker, or the Spider", "the title of a popular Ukrainian play by M. L. Kropyvnytsky (1882) about a village moneylender."],
        ["curator", "the official in charge of all the schools of an educational district."],
        ["vint", "a Russian card game, a relative of whist."],
        ["verst", "about 1.07 kilometres."]],
    "thumb_art": "03_galoshes",
    "thumb_position": "50% 50%",
    "thumb_sub": "A STORY<br>FULL-CAST AUDIOBOOK",
    "cover_bg": ["#141c34", "#3a2c24"],
    "summary": "On a moonlit night two hunters talk in a village barn. The schoolmaster Burkin tells of his colleague Belikov, who wore galoshes in the finest weather, feared that something might come of everything, held a whole town in fear for fifteen years, and very nearly got married.",
    "site_description": "A night in a village barn after a day's shooting. Burkin, a schoolmaster, tells the old veterinary surgeon Ivan Ivanych about Belikov, a teacher of Greek who went about in galoshes and an overcoat in the warmest weather, kept his umbrella, his watch and even his penknife in cases, and met every novelty with the words “I only hope nothing comes of it.” Timid as he was, he ruled the school and the town. Then a new master arrived with a loud, cheerful sister, and the ladies decided to marry them. Written in 1898, this is the first story of Chekhov's “little trilogy”, followed by Gooseberries and About Love.",
    "tags": ["Chekhov", "Anton Chekhov", "The Man in a Case", "little trilogy", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "short story", "public domain", "English audiobook"],
    "hashtags": "#Chekhov #audiobook #classicliterature #russianliterature #publicdomain",
    "ru": {
        "title": "Человек в футляре",
        "author": "Антон Чехов",
        "names": dict(zip(K, RU)),
        "note": "Рассказ 1898 года, первый в «маленькой трилогии». Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU,
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия частей и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Ночь в деревенском сарае после охоты. Учитель гимназии Буркин рассказывает ветеринарному врачу Ивану Иванычу о Беликове, преподавателе греческого языка, который даже в самую хорошую погоду ходил в калошах и тёплом пальто, держал в чехле зонтик, часы и перочинный нож и на всякую новость отвечал: «как бы чего не вышло». Сам всего боявшийся, он пятнадцать лет держал в страхе гимназию и весь город. А потом приехал новый учитель с шумной и весёлой сестрой, и дамы решили их поженить. Первый рассказ «маленькой трилогии» Чехова (1898), за ним следуют «Крыжовник» и «О любви».",
        "thumb_sub": "РАССКАЗ<br>АУДИОКНИГА ПО РОЛЯМ",
        "hashtags": "#Чехов #аудиокнига #русскаяклассика #человеквфутляре #общественноедостояние",
        "tags": ["Чехов", "Антон Чехов", "Человек в футляре", "маленькая трилогия", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "рассказ", "слушать книгу"],
    },
}
used = {s["art"] for s in scenes}
assert used == set(PICTURES) == set(ALT) == set(FOCUS) and set(B["art"].values()) <= used and set(FX) <= used and {f["art"] for f in B["figures"]} <= used, (used ^ set(PICTURES))
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures")
