#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json (build_inputs.py)."""
import json
from make_art import PICTURES

K = ["I", "II", "III", "IV", "V"]
EN = ["It's All the Same", "The Question", "The Flight", "Children of the Sun", "I Have Seen the Truth"]
RU = ["Всё равно", "Вопрос", "Полёт", "Дети солнца", "Я видел истину"]
# picture: (description, three points the camera looks at)
P = {
    "01_ridiculous": ("A thin man in a dark coat standing alone while people around him laugh and point", [[0.52, 0.55], [0.22, 0.55], [0.8, 0.55]]),
    "02_pupil": ("A schoolboy standing apart in a classroom while his schoolfellows laugh", [[0.54, 0.72], [0.27, 0.68], [0.5, 0.3]]),
    "02b_street": ("A man walking with closed eyes along a rainy gaslit street among faded passers-by", [[0.5, 0.65], [0.22, 0.4], [0.78, 0.65]]),
    "03_engineer": ("An evening at a table with a samovar: three friends arguing, and the man sitting silent apart", [[0.2, 0.65], [0.55, 0.65], [0.7, 0.6]]),
    "04_star": ("A man under a gas lamp looking up at one small star in a black gap between the clouds", [[0.6, 0.2], [0.49, 0.68], [0.19, 0.4]]),
    "05_girl": ("A little girl in a kerchief and torn shoes pulling the man by the elbow on a rainy street", [[0.55, 0.65], [0.44, 0.5], [0.8, 0.73]]),
    "06_room": ("A poor garret room with a candle, an old armchair and a round-topped window; behind the partition, shadows of noisy neighbours", [[0.55, 0.65], [0.83, 0.5], [0.2, 0.4]]),
    "07_candle": ("The man sitting at night in his armchair at a table with a single candle", [[0.47, 0.55], [0.6, 0.62], [0.28, 0.35]]),
    "08_question": ("The man deep in thought by the candle, the figure of the little girl appearing in its smoke", [[0.62, 0.3], [0.42, 0.58], [0.54, 0.66]]),
    "09_moon": ("The man standing on the moon, looking at the blue earth", [[0.38, 0.55], [0.74, 0.27], [0.5, 0.8]]),
    "10_asleep": ("The man asleep in his armchair, the candle burning low and points of light rising round him", [[0.45, 0.6], [0.45, 0.25], [0.64, 0.65]]),
    "11_wavering": ("The candle, the table and the walls swaying as the dream begins", [[0.57, 0.52], [0.38, 0.55], [0.2, 0.35]]),
    "12_grave": ("Drops of water falling one after another in the dark under the earth", [[0.5, 0.55], [0.5, 0.86], [0.5, 0.18]]),
    "13_flight": ("A dark being carrying the man through space towards a small star", [[0.5, 0.52], [0.82, 0.22], [0.3, 0.7]]),
    "14_new_sun": ("The travellers approaching a great shining sun", [[0.7, 0.37], [0.33, 0.7], [0.5, 0.5]]),
    "15_green_star": ("An emerald planet growing before the travellers, and a pale memory of the little girl", [[0.64, 0.46], [0.2, 0.73], [0.21, 0.32]]),
    "16_island": ("A sunny island with blossoming trees by an emerald sea, birds flying to the man", [[0.49, 0.6], [0.15, 0.4], [0.85, 0.3]]),
    "17_children_of_sun": ("The beautiful people of the happy earth and their children welcoming the stranger", [[0.5, 0.62], [0.25, 0.6], [0.75, 0.6]]),
    "18_orchard": ("People gathering fruit in an orchard, the man standing among them", [[0.44, 0.65], [0.18, 0.3], [0.8, 0.4]]),
    "19_trees_and_beasts": ("A woman embracing a blossoming tree, with a deer, a lion and a lamb lying peacefully by", [[0.4, 0.55], [0.7, 0.75], [0.35, 0.2]]),
    "20_forest_life": ("Children dancing in a ring in a grove, old and young beside them", [[0.52, 0.65], [0.22, 0.75], [0.84, 0.75]]),
    "21_evening_choir": ("The people singing together at sunset by the sea", [[0.5, 0.65], [0.2, 0.7], [0.77, 0.55]]),
    "22_sunset_longing": ("The man and one of the people sitting side by side, looking at the setting sun", [[0.43, 0.8], [0.62, 0.55], [0.12, 0.4]]),
    "23_mockers": ("Back on our earth: people laughing at the man while he remembers the island", [[0.5, 0.22], [0.5, 0.65], [0.2, 0.65]]),
    "24_first_lie": ("The first mask: one of the happy people holding it up, a dark speck touching a flower", [[0.45, 0.58], [0.5, 0.85], [0.2, 0.7]]),
    "25_banners": ("Two camps with different banners and a wall between them, the animals fleeing to the bare woods", [[0.27, 0.65], [0.73, 0.65], [0.5, 0.75]]),
    "26_temples": ("People kneeling before a temple that holds a golden image of the lost happy earth", [[0.5, 0.45], [0.2, 0.75], [0.8, 0.75]]),
    "27_stones": ("An old man in white speaking from temple steps to a jeering crowd, stones on the ground", [[0.72, 0.52], [0.27, 0.65], [0.65, 0.9]]),
    "28_among_them": ("The man with outstretched arms among a crowd that laughs at him under a dark sky", [[0.5, 0.58], [0.2, 0.68], [0.8, 0.68]]),
    "29_dawn": ("Dawn in the garret: the man on his feet, lifting up his hands, the candle burnt out", [[0.58, 0.6], [0.72, 0.3], [0.33, 0.72]]),
    "30_preaching": ("The man speaking in a morning square; some passers-by laugh, a child listens", [[0.49, 0.55], [0.22, 0.6], [0.7, 0.75]]),
    "30b_road": ("The man walking with a stick along a long road towards the rising sun", [[0.47, 0.65], [0.5, 0.45], [0.2, 0.4]]),
    "31_found_girl": ("The man walking hand in hand with the little girl in the early morning", [[0.5, 0.65], [0.2, 0.15], [0.83, 0.35]]),
}
FX = {a: "rain" for a in ("02b_street", "04_star", "05_girl")}
FX.update({a: "flicker" for a in ("06_room", "07_candle", "08_question", "10_asleep")})
FX.update({a: "leaves" for a in ("27_stones",)})

SRC_EN = ("Russian text from ilibrary.ru (after the Collected Works in 15 volumes, vol. 14, Leningrad: Nauka, 1995), compared with ru.wikisource.org; "
          "three evident copying errors are corrected. The author numbers the five parts; their titles were made for this edition.")
SRC_RU = ("Текст из библиотеки ilibrary.ru (по Собранию сочинений в 15 томах, т. 14, Л.: Наука, 1995), сверен с русской Викитекой; исправлены три явные "
          "ошибки набора. Деление на пять частей принадлежит автору, их названия сделаны для этого издания.")

scenes = json.load(open("scenes.json"))
B = {
    "slug": "the-dream-of-a-ridiculous-man",
    "prefix": "The_Dream_of_a_Ridiculous_Man",
    "lang": "en",
    "title": "The Dream of a Ridiculous Man",
    "author": "Fyodor Dostoevsky",
    "author_ru": "Фёдор Достоевский",
    "year": 1877,
    "title_original": "Сон смешного человека",
    "publication_note": "first published in «Дневник писателя» (A Writer's Diary), April 1877, with the subtitle «Фантастический рассказ» (A Fantastic Story)",
    "source_note": SRC_EN,
    "translated_from": "the Russian original",
    "parts": K,
    "names": dict(zip(K, EN)),
    "art": {"I": "04_star", "II": "10_asleep", "III": "13_flight", "IV": "17_children_of_sun", "V": "25_banners"},
    "figures": [
        {"part": "I", "after": 4, "art": "05_girl", "caption": "“Mummy! Mummy!”", "caption_ru": "«Мамочка! Мамочка!»"},
        {"part": "III", "after": 10, "art": "16_island", "caption": "On the other earth", "caption_ru": "На другой земле"},
        {"part": "IV", "after": 1, "art": "21_evening_choir", "caption": "The evening choirs", "caption_ru": "Вечерние хоры"},
        {"part": "V", "after": 1, "art": "29_dawn", "caption": "“Oh, now for life, for life!”", "caption_ru": "«О, теперь жизни и жизни!»"},
        {"part": "V", "after": 3, "art": "31_found_girl", "caption": "The little girl", "caption_ru": "Та маленькая девочка"},
    ],
    "scenes": scenes,
    "art_alt": {k: v[0] for k, v in P.items()},
    "focus": {k: v[1] for k, v in P.items()},
    "fx": FX,
    "glossary": [
        ["ridiculous", "the Russian «смешной» also means funny, laughable: a man people laugh at."],
        ["“all the same”", "«всё равно»: it makes no difference, nothing matters. The story's refrain."],
        ["gas", "the gas street lamps of Petersburg."],
        ["droshky", "a light open carriage; its driver was the city cabman."],
        ["Voltaire armchair", "a deep armchair with a high back."],
        ["stoss", "a gambling card game."],
        ["the Nevsky", "Nevsky Prospect, the main avenue of Petersburg."],
        ["Greek Archipelago", "the islands of the Aegean Sea, the old poets' land of a golden age."],
        ["trichina", "a tiny parasitic worm; its spread was much discussed in the 1870s."],
        ["holy fool", "«юродивый»: a person taken to be half-mad, who may speak the truth."],
        ["“love others as yourself”", "the commandment of the Gospel (Matthew 22:39)."],
    ],
    "thumb_art": "04_star",
    "thumb_position": "62% 50%",
    "thumb_sub": "A FANTASTIC STORY<br>AUDIOBOOK",
    "cover_bg": ["#05081a", "#0a0b12"],
    "summary": "A man for whom nothing matters any more falls asleep in his armchair on the night he meant to end his life, and dreams of an earth that has never known sin. He wakes with a truth he must tell.",
    "site_description": "A man in Petersburg, laughed at all his life, has come to feel that everything in the world is all the same. On a wet November night a little girl seizes him by the elbow and begs for help; he drives her away and goes home to his garret, resolved to end his life. Instead he falls asleep in his armchair, and in a dream is carried across space to another earth, where people live without lies, envy or fear. What he does there, and how he wakes, make this “fantastic story” of 1877 one of Dostoevsky's most luminous works. It touches on despair and the thought of suicide, and ends in a firm choice of life.",
    "tags": ["Dostoevsky", "Fyodor Dostoevsky", "The Dream of a Ridiculous Man", "audiobook", "Russian literature", "classic literature", "short story", "philosophical fiction", "public domain", "English audiobook"],
    "hashtags": "#Dostoevsky #audiobook #classicliterature #russianliterature #publicdomain",
    "ru": {
        "title": "Сон смешного человека",
        "author": "Фёдор Достоевский",
        "names": dict(zip(K, RU)),
        "note": "Фантастический рассказ, 1877. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU,
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия частей и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Человек, над которым всю жизнь смеялись, пришёл к убеждению, что на свете всё равно. Сырым ноябрьским вечером маленькая девочка хватает его за локоть и просит о помощи; он прогоняет её и идёт в свою каморку, решив покончить с собой. Но вместо этого засыпает в креслах и во сне переносится на другую землю, где люди не знают ни лжи, ни зависти, ни страха. «Фантастический рассказ» из «Дневника писателя» за 1877 год, одна из самых светлых вещей Достоевского. В нём говорится об отчаянии и мысли о самоубийстве, и кончается он твёрдым выбором жизни.",
        "thumb_sub": "ФАНТАСТИЧЕСКИЙ РАССКАЗ<br>АУДИОКНИГА",
        "hashtags": "#Достоевский #аудиокнига #русскаяклассика #сонсмешногочеловека #общественноедостояние",
        "tags": ["Достоевский", "Фёдор Достоевский", "Сон смешного человека", "аудиокнига", "аудиокнига на русском", "русская классика", "рассказ", "фантастический рассказ", "дневник писателя", "слушать книгу"],
    },
}
used = {s["art"] for s in scenes}
assert used == set(PICTURES) == set(P) and set(B["art"].values()) <= used and set(FX) <= used and {f["art"] for f in B["figures"]} <= used, (used ^ set(PICTURES))
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures")
