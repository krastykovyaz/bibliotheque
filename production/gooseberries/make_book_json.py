#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json (build_inputs.py)."""
import json
from make_art import PICTURES

K = ["I", "II", "III", "IV", "V"]
EN = ["Rain over the Fields", "A Dream of Gooseberries", "The Landowner", "The Man with a Little Hammer", "Rain All Night"]
RU = ["Дождь в поле", "Мечта о крыжовнике", "Помещик", "Человек с молоточком", "Дождь всю ночь"]
ALT = {
    "01_grey_fields": "Two men with two dogs walking across mown fields under a grey sky, windmills, a river and a distant train",
    "02_rain_begins": "The rain begins: a lean old man lights his pipe, his short bearded friend looks at the sky, the wet dogs wait",
    "03_mill": "A mill-pool in the rain with a mill wheel, a bathing-house, a dam, carts and drooping horses",
    "04_barn": "A big long-haired man in a dusty white shirt on the threshold of a barn, greeting two guests",
    "05_pelageya": "A young maid in a blue dress meets the two wet guests in a vaulted room by the stairs",
    "06_bathing": "Alyokhin on the step of the bathing-house soaping his hair, the water round him turning brown and dark blue",
    "07_swimming": "Ivan Ivanych floating among white water-lilies, his face turned up to the rain",
    "08_drawing_room": "A lamp-lit drawing room with portraits in gilt frames: the guests in dressing gowns, the maid with a tray of tea",
    "09_boyhood": "Two boys fishing by a river in the open fields, horses grazing and flocks of thrushes over the village",
    "10_whole_globe": "A man striding over the round of the whole earth, while a tiny fenced plot with a cross lies in the corner",
    "11_office": "A clerk with closed eyes at his office desk, dreaming of a house, a pond with ducklings and gooseberry bushes",
    "12_plan": "A hand-drawn plan of an estate lit by a candle: manor house, servants' quarters, kitchen garden and gooseberries",
    "13_widow": "A thin clerk and his elderly wife at a bare table: an empty plate on her side, stacks of coins on his",
    "14_chumbaroklov": "A stout new landowner planting gooseberry bushes by a coffee-coloured river between a brickworks and a bone factory",
    "15_red_dog": "Ivan Ivanych arriving among fences and young firs, met by a fat ginger dog and a fat cook",
    "16_embrace": "The brothers meeting: the landowner, grown fat, sitting up in bed under a quilt, holds out his arms",
    "17_name_day": "A name day in the village: a pail of vodka on a table, peasants cheering and bowing before the stout landowner",
    "18_gooseberries": "Evening tea: a heaped plate of gooseberries, the happy brother with a berry in his hand and a tear on his cheek",
    "19_night": "At night the brother in his nightshirt takes one more gooseberry, while Ivan Ivanych lies awake",
    "20_ditch": "A man standing beside a deep ditch at sunset, a road beyond it and the planks of a bridge not yet laid",
    "21_window": "A happy family at tea behind a lit window, and at the door a man lifting a little hammer to knock",
    "22_appeal": "Ivan Ivanych in a dressing gown seizing Alyokhin by the hands in the drawing room",
    "23_portraits": "Three silent men in armchairs under the portraits of generals and ladies, the maid moving softly between them",
    "24_two_beds": "A night room with two old wooden beds, an ivory crucifix, a lamp and rain at the window",
    "25_pipe_rain": "A pipe lying on a table at night, the rain beating against the window",
}
FOCUS = {
    "01_grey_fields": [[0.47, 0.75], [0.28, 0.48], [0.68, 0.5]], "02_rain_begins": [[0.43, 0.52], [0.6, 0.6], [0.22, 0.85]],
    "03_mill": [[0.75, 0.42], [0.22, 0.72], [0.38, 0.6]], "04_barn": [[0.45, 0.45], [0.82, 0.65], [0.6, 0.6]],
    "05_pelageya": [[0.6, 0.55], [0.31, 0.65], [0.82, 0.4]], "06_bathing": [[0.49, 0.65], [0.13, 0.5], [0.88, 0.55]],
    "07_swimming": [[0.47, 0.7], [0.84, 0.32], [0.2, 0.65]], "08_drawing_room": [[0.5, 0.62], [0.23, 0.72], [0.74, 0.65]],
    "09_boyhood": [[0.6, 0.78], [0.35, 0.67], [0.4, 0.2]], "10_whole_globe": [[0.54, 0.4], [0.15, 0.82], [0.7, 0.7]],
    "11_office": [[0.65, 0.35], [0.39, 0.7], [0.62, 0.55]], "12_plan": [[0.28, 0.38], [0.65, 0.7], [0.87, 0.35]],
    "13_widow": [[0.62, 0.66], [0.22, 0.7], [0.78, 0.65]], "14_chumbaroklov": [[0.54, 0.65], [0.27, 0.82], [0.84, 0.3]],
    "15_red_dog": [[0.63, 0.74], [0.33, 0.62], [0.82, 0.52]], "16_embrace": [[0.68, 0.45], [0.46, 0.68], [0.22, 0.32]],
    "17_name_day": [[0.72, 0.58], [0.2, 0.65], [0.5, 0.75]], "18_gooseberries": [[0.51, 0.68], [0.82, 0.55], [0.16, 0.55]],
    "19_night": [[0.66, 0.6], [0.8, 0.73], [0.14, 0.72]], "20_ditch": [[0.4, 0.55], [0.82, 0.53], [0.6, 0.78]],
    "21_window": [[0.33, 0.52], [0.86, 0.56], [0.6, 0.5]], "22_appeal": [[0.49, 0.58], [0.15, 0.72], [0.8, 0.4]],
    "23_portraits": [[0.5, 0.22], [0.16, 0.72], [0.61, 0.7]], "24_two_beds": [[0.34, 0.72], [0.67, 0.74], [0.86, 0.3]],
    "25_pipe_rain": [[0.49, 0.8], [0.5, 0.33], [0.84, 0.75]],
}
FX = {"02_rain_begins": "rain", "03_mill": "rain", "04_barn": "rain", "07_swimming": "rain"}
FX.update({a: "flicker" for a in ("08_drawing_room", "12_plan", "19_night", "22_appeal", "24_two_beds", "25_pipe_rain")})

SRC_EN = ("Russian text from ru.wikisource.org, taken from ilibrary.ru (after the Complete Works in 30 volumes, vol. 10) and compared with it; one letter in "
          "a list is corrected. The author does not divide the story: the five parts and their titles were made for this edition.")
SRC_RU = ("Текст из русской Викитеки, взятый с ilibrary.ru (по Полному собранию сочинений в 30 томах, т. 10), сверен с ним; исправлена одна буква "
          "в перечне. У автора рассказ не делится на части: пять частей и их названия сделаны для этого издания.")


def fig(part, after, art, en, ru):
    return {"part": part, "after": after, "art": art, "caption": en, "caption_ru": ru}


scenes = json.load(open("scenes.json"))
B = {
    "slug": "gooseberries",
    "prefix": "Gooseberries",
    "lang": "en",
    "title": "Gooseberries",
    "author": "Anton Chekhov",
    "author_ru": "Антон Чехов",
    "year": 1898,
    "title_original": "Крыжовник",
    "publication_note": "first published in «Русская мысль», 1898, No. 8; the second story of the “little trilogy”, after The Man in a Case and before About Love",
    "source_note": SRC_EN,
    "translated_from": "the Russian original",
    "parts": K,
    "names": dict(zip(K, EN)),
    "art": {"I": "01_grey_fields"},
    "figures": [
        fig("I", 7, "03_mill", "Sofyino", "Софьино"),
        fig("I", 18, "07_swimming", "In the mill-pool", "На плёсе"),
        fig("I", 21, "08_drawing_room", "Upstairs, by lamplight", "Наверху, при лампе"),
        fig("II", 3, "11_office", "In the revenue office", "В казённой палате"),
        fig("II", 5, "12_plan", "The plan of the estate", "План имения"),
        fig("II", 8, "14_chumbaroklov", "Twenty gooseberry bushes", "Двадцать кустов крыжовника"),
        fig("III", 1, "15_red_dog", "“Alias Himalayskoye”", "«Гималайское тож»"),
        fig("III", 8, "18_gooseberries", "The first gooseberries", "Первый крыжовник"),
        fig("IV", 2, "20_ditch", "Beside the ditch", "Надо рвом"),
        fig("IV", 3, "21_window", "The man with a little hammer", "Человек с молоточком"),
        fig("V", 1, "23_portraits", "From their gilt frames", "Из золотых рам"),
        fig("V", 7, "25_pipe_rain", "The pipe on the table", "Трубочка на столе"),
    ],
    "scenes": scenes,
    "art_alt": ALT,
    "focus": FOCUS,
    "fx": FX,
    "glossary": [
        ["Ivan Ivanych, Burkin", "they first appear in The Man in a Case, at the end of which Ivan Ivanych is about to begin this story; their host tells the next one, About Love."],
        ["three arshins", "an arshin is about 71 cm. Tolstoy's tale “How Much Land Does a Man Need?” answers: just enough for a grave."],
        ["dessiatine", "about 1.1 hectares."],
        ["cantonist", "a soldier's son, brought up from childhood in a military school."],
        ["revenue office", "the provincial office of the treasury; a place for petty clerks."],
        ["ruff", "a small, spiny freshwater fish."],
        ["lottery bonds", "state bonds that also took part in prize drawings."],
        ["land captain", "an official, appointed from the nobility, with wide powers over the peasants."],
        ["half a pail", "the Russian pail, a measure for vodka, held a little over 12 litres."],
        ["name day", "the feast of the saint after whom a person is named."],
        ["Pushkin", "the line, quoted not quite exactly, is from his poem “The Hero” (1830)."]],
    "thumb_art": "18_gooseberries",
    "thumb_position": "86% 50%",
    "thumb_sub": "A STORY<br>FULL-CAST AUDIOBOOK",
    "cover_bg": ["#121c2c", "#131b19"],
    "summary": "Sheltering from the rain on a friend's estate, a veterinary surgeon tells how his brother saved and starved for years to own a little place with gooseberries, and what he felt on seeing a perfectly happy man.",
    "site_description": "A day of settled rain over the fields. Ivan Ivanych and the schoolmaster Burkin take shelter with their neighbour Alyokhin, and after a bathe, in a warm drawing room under old portraits, Ivan Ivanych tells about his brother: a timid clerk who for twenty years dreamed of a country place of his own, with gooseberries, and got it. The fruit is hard and sour; the man is happy. Chekhov's story of 1898, the second of his “little trilogy”, asks what such happiness costs, and who should knock at its door.",
    "tags": ["Chekhov", "Anton Chekhov", "Gooseberries", "little trilogy", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "short story", "public domain", "English audiobook"],
    "hashtags": "#Chekhov #audiobook #classicliterature #russianliterature #publicdomain",
    "ru": {
        "title": "Крыжовник",
        "author": "Антон Чехов",
        "names": dict(zip(K, RU)),
        "note": "Рассказ 1898 года, второй в «маленькой трилогии». Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU,
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия частей и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Обложной дождь в поле. Ветеринарный врач Иван Иваныч и учитель Буркин укрываются у соседа Алёхина, и после купальни, в тёплой гостиной под старыми портретами, Иван Иваныч рассказывает о брате: робком чиновнике, который много лет мечтал о собственной усадьбе с крыжовником и получил её. Ягоды жёсткие и кислые, а человек счастлив. Рассказ Чехова 1898 года, второй в «маленькой трилогии», спрашивает, чего стоит такое счастье и кто должен постучать в его дверь.",
        "thumb_sub": "РАССКАЗ<br>АУДИОКНИГА ПО РОЛЯМ",
        "hashtags": "#Чехов #аудиокнига #русскаяклассика #крыжовник #общественноедостояние",
        "tags": ["Чехов", "Антон Чехов", "Крыжовник", "маленькая трилогия", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "рассказ", "слушать книгу"],
    },
}
used = {s["art"] for s in scenes}
assert used == set(PICTURES) == set(ALT) == set(FOCUS) and set(B["art"].values()) <= used and set(FX) <= used and {f["art"] for f in B["figures"]} <= used, (used ^ set(PICTURES))
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures")
