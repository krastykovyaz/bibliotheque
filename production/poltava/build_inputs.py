#!/usr/bin/env python3
"""From raw/*.wiki (the Russian text, ru.wikisource.org) and translation_*.txt / .json (our English, stanza for stanza and line for line)
writes source_clean.json, translation_en.json and book.json.  Run in this folder."""
import json, re
from make_art import REG
from russian import songs, notes, SUP

PREFIX = "Poltava"
FILES = {"*": "0_dedication", "I": "1_song", "II": "2_song", "III": "3_song"}
PARTS = ["*", "I", "II", "III", "†"]
NAMES = {"*": "Dedication", "I": "Canto the First", "II": "Canto the Second", "III": "Canto the Third", "†": "Pushkin’s Notes"}
NAMES_RU = {"*": "Посвящение", "I": "Песнь первая", "II": "Песнь вторая", "III": "Песнь третия", "†": "Примечания"}
SPEAKERS = {"Мазепа.": "Mazepa.", "Мария.": "Maria.", "Орлик.": "Orlik.", "Кочубей.": "Kochubey.", "Мать.": "The Mother.", "Дочь.": "The Daughter.",
            "Дочь, в ужасе": "The Daughter, in horror."}

T_RU, T_EN, lines = {}, {}, {"ru": {}, "en": {}}
for p, blocks in songs().items():
    en = [b.split("\n") for b in open(f"translation_{FILES[p]}.txt", encoding="utf-8").read().strip().split("\n\n")]
    ru_v = [v for k, v in blocks if k == "v"]
    assert [len(x) for x in ru_v] == [len(x) for x in en], p
    T_RU[p], T_EN[p], it = [], [], iter(en)
    lines["ru"][p], lines["en"][p] = [], []
    for k, v in blocks:
        if k == "h":
            T_RU[p].append("§ " + v)
            T_EN[p].append("§ " + SPEAKERS[v])
            continue
        e = next(it)
        T_RU[p].append("\n".join(i + t for i, t in v))
        T_EN[p].append("\n".join(i + t for (i, _), t in zip(v, e)))
        lines["ru"][p] += [t for _, t in v]
        lines["en"][p] += e
T_RU["†"], T_EN["†"] = notes("raw/4_notes.wiki"), json.load(open("translation_4_notes.json", encoding="utf-8"))
assert len(T_EN["†"]) == 34
for lang, t in (("ru", T_RU), ("en", T_EN)):     # every note number stands once in the verse
    got = sorted(int(m.translate(str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹", "0123456789"))) for p in FILES for x in t[p] for m in re.findall("[⁰¹²³⁴⁵⁶⁷⁸⁹]+", x))
    assert got == list(range(1, 35)), (lang, got)
json.dump([{"part": p, "paragraphs": T_RU[p], "other_blocks": []} for p in PARTS], open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(T_EN, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def after(p, words):
    """The number (from 1) of the stanza of part p that holds the line beginning with these Russian words."""
    hits, n = [], 0
    for x in T_RU[p]:
        if x.startswith("§ "):
            continue
        n += 1
        hits += [n for l in x.split("\n") if l.strip().startswith(words)]
    assert len(hits) == 1, (p, words, hits)
    return hits[0]


# (part, the line the picture follows, picture, caption, caption_ru); every quoted caption is in the text
FIGURES = [
    ("I", "Вокруг высокого чела", "2_maria", "“As white as sea foam is her breast.”", "«Как пена, грудь ее бела»."),
    ("I", "Никто не знал, когда и как", "3_flight", "“That night had heard the clatter of horses.”", "«Той ночью слышал конской топот»."),
    ("I", "Кто при звездах и при луне", "4_messenger", "“The Cossack holds his course due north.”", "«Казак на север держит путь»."),
    ("II", "Заутра казнь", "6_prison", "“He is ready to lie in a bloody coffin.”", "«Готов он лечь во гроб кровавый»."),
    ("II", "Свершилась казнь", "7_morning", "“Two women came running across it.”", "«Перебежали две жены»."),
    ("III", "Уж близок полдень", "9_peter", "“The regiments had caught sight of Peter.”", "«Полки увидели Петра»."),
    ("III", "Верхом, в глуши степей", "10_flight", "“The king and hetman speed together.”", "«Король и гетман мчатся оба»."),
    ("III", "Ах, тише, тише", "11_maria", "“All in rags, and gaunt, and pale.”", "«Вся в рубище, худа, бледна»."),
    ("III", "Прошло сто лет", "12_oaks", "“A blind Ukrainian minstrel.”", "«Слепой украинский певец»."),
]
figs = []
for p, w, art, cap, cap_ru in FIGURES:
    for lang, c in (("ru", cap_ru), ("en", cap)):
        flat = " ".join(" ".join(lines[lang][p]).split()).lower()
        assert c.strip("«»“”.").rstrip(".").lower() in flat, (p, c)
    figs.append({"part": p, "after": after(p, w), "art": art, "caption": cap, "caption_ru": cap_ru})

SRC_RU = ("Текст поэмы и примечаний Пушкина с ru.wikisource.org, по изданию: А. С. Пушкин, Полное собрание сочинений, 1937—1959, т. 5 "
          "(по ФЭБ «Пушкин»).")
book = {
    "slug": "poltava", "prefix": PREFIX, "lang": "en", "title": "Poltava", "author": "Alexander Pushkin", "author_ru": "Александр Пушкин", "year": 1829,
    "title_original": "Полтава", "publication_note": "a narrative poem written in 1828 and published in 1829",
    "source_note": "English translation made with AI (Claude) for this edition from the Russian original, line for line. Russian text from "
                   "ru.wikisource.org, after A. S. Pushkin, Complete Works, 1937–1959, vol. 5.",
    "translated_from": "the Russian original",
    "text_note": "A new English translation made with AI (Claude) from the Russian original, line for line, mostly unrhymed, in iambic measure. "
                 "It has not been revised by a human translator. Pushkin’s own notes are included.",
    "parts": PARTS, "names": NAMES, "art": {"I": "1_kochubey", "II": "5_night", "III": "8_battle"}, "figures": figs,
    "art_alt": {k: v[1] for k, v in REG.items()}, "focus": {k: v[2] for k, v in REG.items()}, "fx": {k: v[3] for k, v in REG.items() if v[3]},
    "glossary": [
        ["hetman", "the elected head of the Cossack state of Ukraine."],
        ["Mazepa", "Ivan Mazepa, hetman from 1687; in 1708 he went over from Peter I to Charles XII."],
        ["Charles XII", "king of Sweden from 1697 to 1718."],
        ["Little Russia", "the old Russian name for Ukraine; the translation keeps it where Pushkin uses it."],
        ["Rus", "the old name of the Russian lands."],
        ["Bogdan", "Bogdan Khmelnytsky, the hetman of the rising of 1648."],
        ["serdyuks", "the hetman’s own hired foot and horse guard."],
        ["kat", "a hangman."],
        ["Bakhchisaray", "the capital of the Crimean khans."],
        ["Ochakov", "a Turkish fortress at the mouth of the Dnieper."],
        ["Bendery", "a town on the Dniester, then Turkish, where Charles took refuge."],
        ["White Tsar", "an old title of the tsar of Moscow."],
    ],
    "thumb_art": "9_peter", "cover_bg": ["#1c2650", "#5a4428"],
    "summary": "Ukraine, 1708 and 1709. The old hetman Mazepa wins the heart of his goddaughter Maria, is denounced by her father, and turns "
               "against Peter the Great. Pushkin’s poem of love, treason and the battle of Poltava.",
    "site_description": "Maria, daughter of the rich judge Kochubey, leaves home for the old hetman Mazepa. Her father, to avenge her, warns "
                        "Tsar Peter that the hetman is plotting treason, and is not believed. Pushkin’s poem of 1829 sets this private tragedy "
                        "inside a great one: the war with Sweden and the battle of Poltava. With Pushkin’s notes, in a new English translation "
                        "made with AI (Claude) that follows the Russian line for line.",
    "tags": ["Pushkin", "Alexander Pushkin", "Poltava", "Mazepa", "Peter the Great", "narrative poem", "classic literature", "Russian literature", "public domain"],
    "hashtags": "#Pushkin #Poltava #poetry #russianliterature",
    "ru": {
        "title": "Полтава", "author": "Александр Пушкин", "names": NAMES_RU,
        "note": "Поэма с примечаниями автора, в издании для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU, "contents": "Содержание", "back": "О тексте",
        "small": "Текст поэмы находится в общественном достоянии. Иллюстрации сделаны для этого издания.",
        "description": "Мария, дочь богатого судьи Кочубея, уходит из дома к старому гетману Мазепе. Отец, желая отомстить, доносит царю Петру об измене гетмана, но ему не верят. В поэме Пушкина 1829 года частная трагедия вплетена в историческую: война со шведами и Полтавская битва. С примечаниями автора.",
        "tags": ["Пушкин", "Александр Пушкин", "Полтава", "Мазепа", "Петр Первый", "поэма", "русская классика", "школьная программа"],
    },
}
json.dump(book, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print({p: len(lines["ru"][p]) for p in FILES}, "lines;", len(figs), "figures")
