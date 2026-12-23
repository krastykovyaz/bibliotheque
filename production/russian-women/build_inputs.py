#!/usr/bin/env python3
"""Writes translation_en.json and book.json.  Run in this folder after parse_ru.py."""
import sys
sys.dont_write_bytecode = True
from build_common import build

FIXED = {
    "Княгиня": "Princess", "Губернатор": "Governor", "Княгиня (входит в станционный дом)": "Princess (entering the station house)",
    "(отворяя дверь в сени)": "(opening the door into the entry)", "(отворяя дверь, кричит)": "(opening the door, shouts)",
    "* Обоз с серебром.": "* A train of sledges carrying silver. (Nekrasov’s note.)",
}
FIGURES = [(130, "italy"), (331, "square"), (994, "papers"), (1569, "evening")]

DESC = ("In the winter of 1826, after the Decembrist rising, two young wives set out for Siberia to share their husbands’ penal servitude, giving up rank, fortune and, "
        "for one of them, a baby son. Nekrasov tells of Princess Trubetskaya’s long road and her duel of wills with the governor of Irkutsk, and lets Princess Volkonskaya "
        "tell her own story to her grandchildren. Both poems complete, in a new line-for-line English translation made by AI (Claude).")
DESC_RU = ("Зимой 1826 года две молодые жены декабристов едут в Сибирь за мужьями, оставляя титулы, богатство, а одна из них — и маленького сына. "
           "Две поэмы Некрасова: долгий путь и поединок с губернатором княгини Трубецкой и бабушкины записки княгини Волконской.")
SRC = ("Russian text from ru.wikisource.org, after N. A. Nekrasov, Complete Works and Letters (Nauka, 1981–2000), vol. 4; the words and line breaks are unaltered. "
       "English translation made for this edition by AI (Claude), complete, line for line, mostly unrhymed.")
SRC_RU = "Текст по ru.wikisource.org: Н. А. Некрасов, Полное собрание сочинений и писем (Наука, 1981–2000), т. 4. Слова и деление на строки не изменены."
P = [str(i) for i in range(1, 9)]
ROM = ["I", "II", "III", "IV", "V", "VI"]

build("Russian_Women", FIXED, FIGURES, {
    "slug": "russian-women", "title": "Russian Women", "author": "Nikolai Nekrasov", "author_ru": "Николай Некрасов", "year": 1872,
    "title_original": "Русские женщины", "publication_note": "two poems written in 1871–1872",
    "source_note": SRC, "text_note": "A new English translation from the Russian original, made by AI (Claude): complete, line for line, mostly unrhymed, following the measure of the original only loosely.",
    "parts": P,
    "names": dict(zip(P, ["Princess Trubetskaya. Part One", "Princess Trubetskaya. Part Two"] + ["Princess Volkonskaya. " + r for r in ROM])),
    "art": dict(zip(P, ["1_departure", "2_station", "3_grandmother", "4_prison", "5_cradle", "6_crimea", "7_road", "8_mine"])),
    "glossary": [
        ["Decembrists", "officers and nobles who rose against the new Tsar, Nicholas I, in December 1825; five were hanged, many sent to Siberia."],
        ["Trubetskaya, Volkonskaya", "Ekaterina Trubetskaya and Maria Volkonskaya, who followed their husbands to the mines of Nerchinsk."],
        ["Verst, pood", "old measures: about 1.07 km and 16.4 kg."],
        ["The square", "the Senate Square in Petersburg, where the statue of Peter the Great stands."],
        ["Yermak", "the Cossack leader who began the conquest of Siberia in the 1580s."],
        ["The great year of Twelve", "1812, the war against Napoleon."],
        ["Sarafan", "a long sleeveless dress."],
        ["Zhukovsky, Pushkin, Vyazemsky", "poets; Odoevsky and Venevitinov were writers of the same years."],
        ["Pugachov", "leader of the great rising of 1773–1775, on whose history Pushkin was at work."],
        ["Dolgorukaya and Biron", "Natalya Dolgorukaya followed her husband into Siberian exile in 1730; Biron was the all-powerful favourite of that reign."],
    ],
    "cover_bg": ["#141c3a", "#e8eef6"],
    "summary": "Two wives of the Decembrists follow their husbands to Siberia. Nekrasov’s two poems, in a new line-for-line translation by AI (Claude).",
    "site_description": DESC,
    "tags": ["Nekrasov", "Nikolai Nekrasov", "Russian Women", "Decembrists", "Trubetskaya", "Volkonskaya", "narrative poem", "Russian poetry", "classic literature", "public domain"],
    "hashtags": "#Nekrasov #Decembrists #poetry #russianliterature",
    "ru": {
        "title": "Русские женщины", "author": "Николай Некрасов",
        "names": dict(zip(P, ["Княгиня Трубецкая. Часть первая", "Княгиня Трубецкая. Часть вторая"] + ["Княгиня Волконская. Глава " + r for r in ROM])),
        "note": "Две поэмы: «Княгиня Трубецкая» и «Княгиня М. Н. Волконская (Бабушкины записки)».", "source_note": SRC_RU, "contents": "Содержание", "back": "О тексте",
        "small": "Тексты поэм находятся в общественном достоянии. Иллюстрации сделаны для этого издания.", "description": DESC_RU,
        "hashtags": "#Некрасов #РусскиеЖенщины #декабристы #русскаяклассика", "tags": ["Некрасов", "Русские женщины", "декабристы", "поэма", "русская классика", "школьная программа"],
    },
})
