#!/usr/bin/env python3
"""Writes book.json of the reading edition (no voices or video)."""
import json
from make_art import PICTURES

K = ["I", "II", "III", "IV", "V"]
EN = ["Under the Walls of the Monastery", "Lilies of the Valley", "The Meetings", "The Storm and the Parting", "The Pond"]
RU = ["У стен монастыря", "Ландыши", "Свидания", "Гроза и разлука", "Пруд"]
ALT = {
    "01_monastery": "The white walls, dark towers and golden domes of the Simonov monastery above the river, with Moscow far off and birches in the meadow",
    "02_hut": "A log hut with a thatched roof among birches: an old woman and a fair-haired girl in a red sarafan with lilies of the valley",
    "03_lilies": "In a Moscow street a young man in a blue coat and three-cornered hat speaks to a girl holding lilies of the valley",
    "04_milk": "A girl hands a glass of milk through the window of the hut to the young man, while her mother looks on",
    "05_boat": "A girl on the river bank watching a young man come towards her in a boat, the monastery on the far shore",
    "06_oaks": "Under old oaks by a moonlit pond the girl and the young man stand together",
    "07_pond": "At dusk the girl and the young man sit on a fallen trunk under an oak beside the pond",
    "08_storm": "Lightning and pouring rain: the young man and the girl stand near an oak, the lit window of the hut behind them",
    "09_farewell": "At dawn the girl kneels under an oak with raised hand while the young man walks away into the distance",
    "10_carriage": "A carriage drives through a Moscow street past a great house; the girl stands on the pavement",
    "11_grave": "A wooden cross with lilies of the valley under a dark oak beside the pond, the monastery beyond",
}


def fig(part, after, art, en, ru):
    return {"part": part, "after": after, "art": art, "caption": en, "caption_ru": ru}


SRC_EN = ("The English translation was made for this edition with AI (Claude), from the Russian original, paragraph for paragraph. "
          "The story has no divisions in the original: the five parts and their titles were made for this edition.")
SRC_RU = ("Текст из русской Викитеки (по изданию: Н. М. Карамзин. Избранные сочинения в двух томах. М.—Л., 1964, т. 1). "
          "В оригинале повесть не разделена: пять частей и их названия сделаны для этого издания.")

B = {
    "slug": "poor-liza",
    "prefix": "Poor_Liza",
    "lang": "en",
    "title": "Poor Liza",
    "author": "Nikolai Karamzin",
    "author_ru": "Николай Карамзин",
    "year": 1792,
    "title_original": "Бедная Лиза",
    "publication_note": "first published in the «Московский журнал», 1792, part VI",
    "source_note": SRC_EN,
    "translated_from": "the Russian original, with AI (Claude) for this edition",
    "parts": K,
    "names": dict(zip(K, EN)),
    "art": {"I": "01_monastery", "II": "03_lilies", "III": "05_boat", "IV": "07_pond", "V": "10_carriage"},
    "figures": [
        fig("I", 5, "02_hut", "The hut by the birch grove", "Хижина подле берёзовой рощицы"),
        fig("II", 4, "04_milk", "A glass of milk", "Стакан молока"),
        fig("III", 5, "06_oaks", "Under the hundred-year-old oaks", "Под столетними дубами"),
        fig("IV", 3, "08_storm", "The storm", "Гроза"),
        fig("IV", 9, "09_farewell", "“Farewell, Liza!..”", "«Прости, Лиза!..»"),
        fig("V", 7, "11_grave", "By the pond, beneath a gloomy oak", "Близ пруда, под мрачным дубом"),
    ],
    "art_alt": ALT,
    "glossary": [
        ["Si...nov monastery", "the Simonov monastery, on the high bank of the Moskva; Karamzin leaves out two letters. The Danilov monastery, the Sparrow Hills and Kolomenskoye are seen from there."],
        ["fathom", "here the Russian sazhen, about 2.13 metres."],
        ["rouble, kopeck", "a rouble is a hundred kopecks."],
        ["imperial", "a gold coin of ten roubles."],
        ["Hebe", "in Greek myth the goddess of youth, cup-bearer of the gods."],
        ["Cynthia", "a poetic name of Diana, goddess of the moon."],
        ["zephyrs", "the soft west winds of pastoral poetry."],
        ["rose water", "a mild wash, used at the time for sore eyes."],
    ],
    "thumb_art": "07_pond",
    "cover_bg": ["#16203e", "#3c4a2a"],
    "summary": "A peasant girl who sells flowers in Moscow and a young nobleman fall in love under the walls of the Simonov monastery, until he goes to war and comes back engaged to another.",
    "site_description": "Liza sells lilies of the valley in Moscow to support her widowed mother. Erast, a young nobleman, kind but fickle, buys them, and the two meet every evening by the river and the pond under the walls of the Simonov monastery. Then he leaves for the war. Karamzin’s tale of 1792, the founding work of Russian Sentimentalism, translated for this edition with AI (Claude).",
    "tags": ["Karamzin", "Nikolai Karamzin", "Poor Liza", "Russian literature", "classic literature", "sentimentalism", "short story", "public domain"],
    "hashtags": "#Karamzin #classicliterature #russianliterature #publicdomain",
    "ru": {
        "title": "Бедная Лиза",
        "author": "Николай Карамзин",
        "names": dict(zip(K, RU)),
        "note": "Повесть 1792 года. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU,
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия частей и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Крестьянка Лиза продаёт в Москве ландыши, чтобы прокормить овдовевшую мать. Молодой дворянин Эраст, добрый, но ветреный, покупает у неё цветы, и они встречаются каждый вечер у реки и пруда под стенами Симонова монастыря. Потом он уезжает на войну. Повесть Карамзина 1792 года, с которой начинается русский сентиментализм.",
        "hashtags": "#Карамзин #русскаяклассика #БеднаяЛиза #общественноедостояние",
        "tags": ["Карамзин", "Николай Карамзин", "Бедная Лиза", "русская классика", "повесть", "сентиментализм"],
    },
}
assert set(PICTURES) == set(ALT) == set(B["art"].values()) | {f["art"] for f in B["figures"]}
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(PICTURES), "pictures")
