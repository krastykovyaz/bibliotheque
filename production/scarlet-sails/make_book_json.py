#!/usr/bin/env python3
"""Writes book.json of the reading edition (no voices or video)."""
import json
from make_art import PICTURES

K = ["I", "II", "III", "IV", "V", "VI", "VII"]
EN = ["The Prediction", "Grey", "Daybreak", "On the Eve", "Preparations for Battle", "Assol Is Left Alone", "The Scarlet “Secret”"]
RU = ["Предсказание", "Грэй", "Рассвет", "Накануне", "Боевые приготовления", "Ассоль остаётся одна", "Алый «Секрет»"]
ALT = {
    "01_workshop": "By lamplight a grey-bearded sailor makes a toy ship with scarlet sails while his little daughter watches",
    "02_stream": "A little girl in a sunlit forest stretching out her hand after a toy yacht with scarlet sails on a stream",
    "03_egle": "An old man in a straw hat sits on a stone by the sea holding the toy yacht and talks with the little girl",
    "04_library": "A fair-haired boy in a library, looking up at a great painting of a ship in a storm",
    "05_cellar": "In a vaulted wine cellar the boy and an old cellarman beside an enormous cask marked Grey",
    "06_night": "A night shore: the captain and a sailor with a fishing rod by a campfire, the ship lying dark in the bay",
    "07_sleeping": "A young woman asleep in the flowering grass with a ring on her finger; the captain sits near by",
    "08_dawn": "At dawn the girl sits on a cliff with a black dog and sees a ship with scarlet sails on the sea",
    "09_silk": "In a silk shop the captain sits with a long wave of scarlet silk flowing over the counter",
    "10_music": "Musicians playing on the deck under the new scarlet sails, the captain standing by",
    "11_road": "The girl in a white dress shakes hands with a coal man beside his cart on the forest road at evening",
    "12_arrival": "The ship with scarlet sails comes to the village shore; a crowd watches as the girl wades toward the boat",
    "13_boat": "The captain and Assol stand together in a boat, the scarlet-sailed ship behind them in the evening light",
}


def fig(part, after, art, en, ru):
    return {"part": part, "after": after, "art": art, "caption": en, "caption_ru": ru}


SRC_EN = ("English translation made with AI (Claude) for this edition from the Russian text of 1923, complete, paragraph for paragraph. "
          "The author dedicated the book to Nina Nikolaevna Grin (Petrograd, 23 November 1922). The seven chapters and their titles are the author’s.")
SRC_RU = ("Посвящение автора: «Нине Николаевне Грин подносит и посвящает автор. ПБГ, 23 ноября 1922 г.» Текст из русской Викитеки по изданию "
          "Л. Д. Френкеля (Москва; Петроград, 1923), полный, с сохранением написания этого издания.")

B = {
    "slug": "scarlet-sails",
    "prefix": "Scarlet_Sails",
    "lang": "en",
    "title": "Scarlet Sails",
    "author": "Alexander Grin",
    "author_ru": "Александр Грин",
    "year": 1923,
    "title_original": "Алые паруса",
    "publication_note": "first published as a book by L. D. Frenkel, Moscow and Petrograd, 1923",
    "source_note": SRC_EN,
    "translated_from": "the Russian original; translation made with AI (Claude) for this edition",
    "parts": K,
    "names": dict(zip(K, EN)),
    "art": {"I": "01_workshop", "II": "04_library", "III": "06_night", "IV": "08_dawn", "V": "09_silk", "VI": "11_road", "VII": "12_arrival"},
    "figures": [
        fig("I", 25, "02_stream", "The yacht on the stream", "Яхта на ручье"),
        fig("I", 45, "03_egle", "Egle tells his tale", "Эгль рассказывает сказку"),
        fig("II", 17, "05_cellar", "“Grey shall drink me when he is in paradise”", "«Меня выпьет Грэй, когда будет в раю»"),
        fig("III", 33, "07_sleeping", "The ring", "Кольцо"),
        fig("V", 57, "10_music", "The orchestra of the “Secret”", "Оркестр «Секрета»"),
        fig("VII", 22, "13_boat", "“Here I am, I have come”", "«Вот, я пришёл»"),
    ],
    "art_alt": ALT,
    "glossary": [
        ["féerie", "Grin’s own name for the book: a fairy-tale play or story of marvels."],
        ["Kaperna, Liss", "the fishing village and the port are invented, like the other places of Grin’s imaginary sea country."],
        ["Assol, Egle", "names of the author’s own invention."],
        ["brig, galliot", "small sailing ships: the Orion has two masts; Grey’s Secret is a galliot with three."],
        ["north wind", "in the Russian, nord, the sailors’ word."],
        ["claret, Alicante", "red wine of Bordeaux; a Spanish wine from Alicante."],
        ["Arnold Böcklin", "Swiss painter (1827–1901) of fauns and sea creatures."],
        ["Berthold’s mortar", "Berthold Schwarz, the monk said to have discovered gunpowder when a spark fell into his mortar."],
        ["Assunta, Aspasia", "the Virgin of Titian’s Assumption; the companion of Pericles, famous for her charm and wit."],
        ["shrouds, windlass", "the ropes that steady a mast; the machine that hauls up the anchor."],
        ["“To the letter A”", "a toast that leaves the rest of the alphabet for further drinks."],
    ],
    "thumb_art": "12_arrival",
    "cover_bg": ["#141d42", "#2a201c"],
    "summary": "In a poor fishing village a lonely girl is told as a child that a ship with scarlet sails will one day come for her. She is laughed at for believing it, until a young captain who works his own miracles hears the story.",
    "site_description": "Assol, a sailor’s daughter, grows up apart from the other children of the fishing village of Kaperna. A wandering collector of songs tells her that one morning a white ship with scarlet sails will come for her, and the village mocks her for it for years. Arthur Grey, who ran away to sea from his family’s castle and became captain of the Secret, finds her asleep in the grass and learns her story. Alexander Grin’s “féerie” of 1923, complete, in a new English translation made with AI (Claude) for this edition.",
    "tags": ["Alexander Grin", "Scarlet Sails", "Russian literature", "classic literature", "romance", "sea story", "public domain"],
    "hashtags": "#ScarletSails #AlexanderGrin #russianliterature #publicdomain",
    "ru": {
        "title": "Алые паруса",
        "author": "Александр Грин",
        "names": dict(zip(K, RU)),
        "note": "Феерия. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU,
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Дочь матроса Ассоль растёт в стороне от других детей рыбачьей деревни Каперны. Бродячий собиратель песен говорит ей, что однажды утром за ней придёт белый корабль с алыми парусами, и деревня годами смеётся над этим. Артур Грэй, убежавший в море из родового замка и ставший капитаном «Секрета», находит её спящей в траве и узнаёт её историю. Феерия Александра Грина (1923), полный текст.",
        "hashtags": "#АлыеПаруса #АлександрГрин #русскаяклассика #общественноедостояние",
        "tags": ["Грин", "Александр Грин", "Алые паруса", "русская классика", "феерия"],
    },
}
assert set(PICTURES) == set(ALT) == set(B["art"].values()) | {f["art"] for f in B["figures"]}
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(PICTURES), "pictures")
