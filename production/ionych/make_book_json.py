#!/usr/bin/env python3
"""Writes book.json of the reading edition (no voices or video)."""
import json
from make_art import PICTURES

K = ["I", "II", "III", "IV", "V"]
EN = ["An Invitation to the Turkins’", "The Cemetery", "The Proposal", "Four Years Later", "Ionitch"]
RU = ["Приглашение к Туркиным", "Кладбище", "Предложение", "Четыре года спустя", "Ионыч"]
ALT = {
    "01_house": "A young doctor in a hat walking up to a tall stone house with lit windows beside an old garden at evening",
    "02_reading": "A lamp-lit drawing room: an elderly lady reading aloud from her manuscript, the guest with closed eyes, her husband standing by",
    "03_music": "A girl in a white dress striking the keys of a grand piano, notes flying, the doctor listening from an armchair",
    "04_garden": "A girl and the doctor on a bench under an old maple in the autumn garden, fallen leaves all round",
    "05_cemetery": "A moonlit cemetery with white crosses, poplars and a little chapel tomb with an angel and a lamp; a man in a hat stands on the path",
    "06_carriage": "A rainy night: a carriage with its hood up drives to the lit door of a club",
    "07_refusal": "A man in a dress coat holding out his hands to a girl in a pale ball gown in the club drawing room",
    "08_troika": "A stout doctor driving through the town in a carriage behind three horses with bells, a stout coachman on the box",
    "09_notes": "The stout doctor at a table by a lamp, a heap of green and yellow banknotes before him",
    "10_bench": "At night the stout doctor and a young woman sit apart on the bench under the maple, the house lit behind them",
    "11_ionych": "A very stout man prodding a door with his stick in a stranger’s room, a frightened woman and child beside him",
    "12_club": "The doctor alone at a supper table in the club, with a bottle of wine and an old waiter at his side",
    "13_station": "A side-whiskered man on a station platform waving his handkerchief as the green carriages leave with his wife and daughter",
}


def fig(part, after, art, en, ru):
    return {"part": part, "after": after, "art": art, "caption": en, "caption_ru": ru}


SRC_EN = ("English translation by Constance Garnett (“Ionitch”, in The Lady with the Dog and Other Stories; Project Gutenberg #13415), in her words, "
          "arranged paragraph for paragraph with the Russian. One sentence she leaves out, at Ekaterina’s departure for the club in part III "
          "(“Off you go! Good-bye, if you please!”), is our translation, and the initials of the letter in part IV are given as E. T. "
          "The five parts are the author’s; their titles were made for this edition.")
SRC_RU = ("Текст из русской Викитеки, взятый с ilibrary.ru (по Полному собранию сочинений в 30 томах, т. 10), сверен с ним; "
          "пропущенная в Викитеке последняя строка восстановлена. Пять частей принадлежат автору, их названия сделаны для этого издания.")

B = {
    "slug": "ionych",
    "prefix": "Ionych",
    "lang": "en",
    "title": "Ionych",
    "author": "Anton Chekhov",
    "author_ru": "Антон Чехов",
    "year": 1898,
    "title_original": "Ионыч",
    "publication_note": "first published in the monthly literary supplement to «Нива», 1898, No. 9",
    "source_note": SRC_EN,
    "translated_from": "the Russian original, by Constance Garnett",
    "parts": K,
    "names": dict(zip(K, EN)),
    "art": {"I": "01_house", "II": "04_garden", "III": "06_carriage", "IV": "08_troika", "V": "11_ionych"},
    "figures": [
        fig("I", 12, "02_reading", "“The frost was intense...”", "«Мороз крепчал...»"),
        fig("I", 21, "03_music", "At the piano", "За роялем"),
        fig("II", 23, "05_cemetery", "Demetti’s tomb", "У памятника Деметти"),
        fig("III", 25, "07_refusal", "At the club", "В клубе"),
        fig("IV", 3, "09_notes", "The yellow and green notes", "Жёлтые и зелёные бумажки"),
        fig("IV", 24, "10_bench", "Under the old maple again", "Снова под старым клёном"),
        fig("V", 8, "12_club", "Supper at the club", "Ужин в клубе"),
        fig("V", 14, "13_station", "“Good-bye, if you please”", "«Прощайте пожалуйста»"),
    ],
    "art_alt": ALT,
    "glossary": [
        ["Ionych", "Startsev’s patronymic, Ionovich, “son of Iona”, in its short everyday form (Garnett spells it Ionitch). To call a man by it alone is familiar and slighting."],
        ["district doctor", "a doctor employed by the zemstvo, the elected local council, mainly to treat peasants."],
        ["“Before I’d drunk the tears...”", "a romance to words by Anton Delvig; “Thy voice to me...” is adapted from a poem by Pushkin."],
        ["dites que...", "Chekhov’s note: “tell them to bring us tea” (French)."],
        ["Kitten", "the family’s pet name for Ekaterina, in Russian Kotik."],
        ["“Die, Denis...”", "what Potemkin is said to have told the playwright Denis Fonvizin after the first night of The Minor."],
        ["“The hour cometh”", "John 5:28."],
        ["Pisemsky", "Alexey Pisemsky (1821–1881), novelist, author of A Thousand Souls."],
        ["vint", "a card game, a relative of whist and bridge."],
        ["yellow and green", "the colours of the one-rouble and three-rouble notes."],
    ],
    "thumb_art": "05_cemetery",
    "cover_bg": ["#1a2244", "#4a3430"],
    "summary": "A young district doctor falls in love with the pianist daughter of the most talented family in a provincial town, is refused, and over the years turns into the stout, rich and solitary man the town calls simply Ionych.",
    "site_description": "In the town of S. the Turkins are thought the most cultivated and talented family: the father jokes, the mother reads her novels aloud, the daughter plays the piano. Young Dr. Startsev comes to see them on foot, falls in love, waits at night in a cemetery and is refused. Some years later he drives with three horses, counts banknotes in the evenings and is called simply Ionych. Chekhov’s story of 1898, in Constance Garnett’s translation.",
    "tags": ["Chekhov", "Anton Chekhov", "Ionych", "Ionitch", "Russian literature", "classic literature", "short story", "public domain"],
    "hashtags": "#Chekhov #classicliterature #russianliterature #publicdomain",
    "ru": {
        "title": "Ионыч",
        "author": "Антон Чехов",
        "names": dict(zip(K, RU)),
        "note": "Рассказ 1898 года. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU,
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия частей и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "В губернском городе С. самой образованной и талантливой считают семью Туркиных: отец острит, мать читает свои романы, дочь играет на рояле. Молодой доктор Старцев приходит к ним пешком, влюбляется, ждёт ночью на кладбище и получает отказ. Проходят годы: он ездит на тройке, по вечерам пересчитывает бумажки, и зовут его уже просто Ионычем. Рассказ Чехова 1898 года.",
        "hashtags": "#Чехов #русскаяклассика #Ионыч #общественноедостояние",
        "tags": ["Чехов", "Антон Чехов", "Ионыч", "русская классика", "рассказ"],
    },
}
assert set(PICTURES) == set(ALT) == set(B["art"].values()) | {f["art"] for f in B["figures"]}
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(PICTURES), "pictures")
