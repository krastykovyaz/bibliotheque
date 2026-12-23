#!/usr/bin/env python3
"""Writes book.json of the reading edition (no voices or video). Run in this folder."""
import json
from make_art import PICTURES

K = ["I", "II", "III", "IV", "V", "VI", "VII"]
EN = ["The Circus at Shrovetide", "Petya", "The Acrobat’s Pupil", "The Nursery", "The Circus Bill", "The Performance", "Karavannaya Street"]
RU = ["Цирк на масленице", "Петя", "Ученик акробата", "Детская", "Афишка", "Представление", "В конце Караванной"]
ALT = {
    "01_square": "A wooden circus with lighted windows in a snowstorm; sledges and passers-by on the square",
    "02_dressing": "A small dressing room: the clown with a butterfly on his costume at the door, the heavy acrobat on a chair, a fair-haired boy on another",
    "03_river": "A summer evening on the Black River: women on a raft, willows, the setting sun, a little boy beside his mother",
    "04_yard": "A snowy courtyard of a large house: a laundress walking with a little boy in a big cap",
    "05_stable": "The circus stables under a lamp: a little boy looks at the small horses",
    "06_puppy": "The clown gives the boy a puppy in a corridor hung with flower hoops",
    "07_nursery": "A bright nursery with blue curtains and toys: three children and their aunt in a black dress",
    "08_bill": "The children at a low table with the circus bill, their aunt beside them",
    "09_carriage": "A carriage with lighted windows before a house in the snowstorm, the coachman’s horse waiting",
    "10_arena": "The circus ring seen from above the seats: the acrobat holds a long golden pole, and at its top the boy waves",
    "11_asleep": "Night: a little girl asleep, and her aunt beside the bed with a candle",
    "12_lamp": "A night lamp in an empty corridor, flower hoops on the brick wall, a blue ribbon and a butterfly",
}


def fig(part, after, art, en, ru):
    return {"part": part, "after": after, "art": art, "caption": en, "caption_ru": ru}


B = {
    "slug": "the-gutta-percha-boy",
    "prefix": "The_Gutta_Percha_Boy",
    "lang": "en",
    "title": "The Gutta-Percha Boy",
    "author": "Dmitry Grigorovich",
    "author_ru": "Дмитрий Григорович",
    "year": 1883,
    "title_original": "Гуттаперчевый мальчик",
    "publication_note": "first published in 1883",
    "source_note": "This English translation was made for this edition with AI (Claude) from the Russian original, paragraph for paragraph. The seven parts are the author’s; their titles were made for this edition.",
    "translated_from": "the Russian original, with AI (Claude)",
    "parts": K,
    "names": dict(zip(K, EN)),
    "art": dict(zip(K, ["01_square", "03_river", "04_yard", "07_nursery", "08_bill", "10_arena", "12_lamp"])),
    "figures": [
        fig("I", 43, "02_dressing", "In the dressing room", "В уборной акробата"),
        fig("III", 28, "05_stable", "In the stables", "На конюшне"),
        fig("III", 46, "06_puppy", "A present from Edwards", "Подарок Эдвардса"),
        fig("V", 82, "09_carriage", "To the circus", "В цирк"),
        fig("VI", 65, "11_asleep", "Aunt Sonya and Verochka", "Тетя Соня и Верочка"),
    ],
    "art_alt": ALT,
    "glossary": [
        ["gutta-percha", "a tough, rubber-like gum of a Malayan tree; a “gutta-percha” performer was one who seemed able to bend any way."],
        ["Shrovetide", "the festive week before Lent, with pancakes, show booths and amusements."],
        ["Tsaritsa’s Meadow", "the Field of Mars in Petersburg, where the holiday booths stood."],
        ["Karl Bogdanovich", "Becker’s name and patronymic in the Russian manner."],
        ["fertig", "(German) finished. “Und fest” means “and hold tight”; “Schwein” is “pig”."],
        ["soldier’s son", "soldiers’ sons were registered with the military department."],
        ["arshin", "an old Russian measure, 71 cm; six arshins are about 4.3 metres."],
        ["Tu penses? Tu crois? Quelle idée!", "(French) You think so? You believe so? What an idea!"],
        ["à l’anglaise", "(French) in the English fashion."],
        ["Tyutchev", "Fyodor Tyutchev (1803–1873), Russian poet."],
    ],
    "thumb_art": "10_arena",
    "cover_bg": ["#131a36", "#2a1a1e"],
    "summary": "An orphan of eight, apprenticed to a harsh circus acrobat, is billed as “the gutta-percha boy”; in a wealthy nursery three children wait eagerly to see him perform.",
    "site_description": "Petersburg at Shrovetide. Petya, an orphan in his eighth year, is the pupil of a harsh circus acrobat and appears on the posters as “the gutta-percha boy”; his one friend is the clown Edwards. In a count’s house the children read his name on the circus bill and cannot wait to see him. Dmitry Grigorovich’s story of 1883, in an English translation made with AI (Claude).",
    "tags": ["Grigorovich", "Dmitry Grigorovich", "The Gutta-Percha Boy", "Russian literature", "classic literature", "short story", "public domain"],
    "hashtags": "#Grigorovich #classicliterature #russianliterature #publicdomain",
    "ru": {
        "title": "Гуттаперчевый мальчик",
        "author": "Дмитрий Григорович",
        "names": dict(zip(K, RU)),
        "note": "Повесть 1883 года. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": "Текст по библиотеке Максима Мошкова (az.lib.ru, OCR Александра Крупина), слова не изменены; исправлены явные опечатки распознавания. Семь частей принадлежат автору, их названия сделаны для этого издания.",
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия частей и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Петербург, масленица. Сирота Петя, которому идет восьмой год, отдан в ученье суровому цирковому акробату и значится на афишах «гуттаперчевым мальчиком»; единственный его друг — клоун Эдвардс. А в графском доме дети читают афишку и с нетерпением ждут вечера, чтобы увидеть его. Повесть Дмитрия Григоровича 1883 года.",
        "hashtags": "#Григорович #русскаяклассика #ГуттаперчевыйМальчик #общественноедостояние",
        "tags": ["Григорович", "Дмитрий Григорович", "Гуттаперчевый мальчик", "русская классика", "повесть"],
    },
}
assert set(PICTURES) == set(ALT) == set(B["art"].values()) | {f["art"] for f in B["figures"]}
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(PICTURES), "pictures")
