#!/usr/bin/env python3
"""Writes translation_en.json and book.json.  Run in this folder after parse_ru.py."""
import sys
sys.dont_write_bytecode = True
from build_common import build

FIXED = {
    "Посвящаю моей сестре Анне Алексеевне": "I dedicate this to my sister, Anna Alexeyevna",
    "* Известная народная игра, называемая сеять мак. Маковкой свдится в середине круга красивая девочка, которую под конец подкидывают вверх, представляя тем отряхиванье мака; а то еще маком бывает простоватый детина, которому при подкидывании достается немало колотушек.":
        "* A well-known folk game called “sowing poppy”. A pretty little girl, the Poppy-head, is placed in the middle of the ring, and at the end she is tossed up in the air, which stands for shaking out the poppy; or else the poppy is some simple-minded big fellow, who comes in for a good many knocks as he is tossed. (Nekrasov’s note.)",
    "* Хмелем и хлебным зерном осыпают молодых в знак будущего богатства.":
        "* Hops and grain are showered on a young couple as a token of their future wealth. (Nekrasov’s note.)",
}
FIGURES = [(115, "beauty"), (188, "grave"), (264, "lament"), (449, "funeral"), (531, "wood"), (861, "frost"), (970, "harvest"), (1065, "frozen")]

DESC = ("A peasant, Proklus, dies of a chill in the depth of winter. His old father digs the grave in the frozen ground, and his widow Darya, with no firewood left in the hut, "
        "drives alone into the forest. There Frost the Commander comes to court her. Nekrasov’s poem of 1863–64 about a Russian peasant woman, in a new English translation, "
        "line for line beside the order of the original, made for this edition by AI (Claude).")
DESC_RU = ("Зимой умирает крестьянин Прокл. Старик отец долбит могилу в мерзлой земле, а вдова Дарья, у которой в избе не осталось ни полена, одна едет в лес по дрова. "
           "Там и находит ее Мороз-воевода. Поэма Некрасова 1863–1864 годов о русской крестьянке: «Есть женщины в русских селеньях…».")
SRC = ("Russian text from ru.wikisource.org, after N. A. Nekrasov, Complete Works and Letters (Nauka, 1981–2000), vol. 4; the words and line breaks are unaltered. "
       "English translation made for this edition by AI (Claude), complete, line for line, mostly unrhymed.")
SRC_RU = "Текст по ru.wikisource.org: Н. А. Некрасов, Полное собрание сочинений и писем (Наука, 1981–2000), т. 4. Слова и деление на строки не изменены."

build("Red_Nosed_Frost", FIXED, FIGURES, {
    "slug": "red-nosed-frost", "title": "Frost the Red-Nosed", "author": "Nikolai Nekrasov", "author_ru": "Николай Некрасов", "year": 1864,
    "title_original": "Мороз, Красный нос", "publication_note": "a poem written in 1863–1864",
    "source_note": SRC, "text_note": "A new English translation from the Russian original, made by AI (Claude): complete, line for line, mostly unrhymed, following the measure of the original only loosely.",
    "parts": ["1", "2", "3"], "names": {"1": "Dedication", "2": "The Death of a Peasant", "3": "Frost the Red-Nosed"},
    "art": {"1": "1_window", "2": "2_sledge", "3": "3_road"},
    "glossary": [
        ["Savraska", "the name a peasant gives a light-bay horse with a dark mane."],
        ["Bast shoes", "shoes plaited from the inner bark of the linden."],
        ["Verst", "an old measure, about 1.07 km."],
        ["Kvass", "a sour drink made from bread."],
        ["Icon that had appeared", "an icon believed to have been revealed miraculously, and to have power to heal."],
        ["Fedya from Sergach", "Sergach was a district known for men who led trained bears about the country."],
        ["Penance chains", "heavy iron chains worn on the body by a holy fool."],
        ["Saviour’s Day", "a church feast of August, at harvest time."],
        ["Recruits", "peasants were called up to serve as soldiers for many years; the village commune chose who went."],
        ["Frost the Commander", "Moroz-voyevoda, the winter frost of Russian folk tales, a lord with a mace of ice."],
    ],
    "cover_bg": ["#14264c", "#e8eef6"],
    "summary": "A peasant dies in midwinter; his widow goes alone into the frozen forest for wood. Nekrasov’s poem, in a new line-for-line translation by AI (Claude).",
    "site_description": DESC,
    "tags": ["Nekrasov", "Nikolai Nekrasov", "Frost the Red-Nosed", "Red-Nosed Frost", "narrative poem", "Russian poetry", "classic literature", "Russian literature", "public domain"],
    "hashtags": "#Nekrasov #poetry #russianliterature",
    "ru": {
        "title": "Мороз, Красный нос", "author": "Николай Некрасов", "names": {"1": "Посвящение", "2": "Смерть крестьянина", "3": "Мороз, Красный нос"},
        "note": "Поэма. Издание для чтения с оригинальными иллюстрациями.", "source_note": SRC_RU, "contents": "Содержание", "back": "О тексте",
        "small": "Текст поэмы находится в общественном достоянии. Иллюстрации сделаны для этого издания.", "description": DESC_RU,
        "hashtags": "#Некрасов #МорозКрасныйНос #поэзия #русскаяклассика", "tags": ["Некрасов", "Мороз, Красный нос", "поэма", "русская классика", "школьная программа"],
    },
})
