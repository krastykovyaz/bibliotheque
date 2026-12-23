#!/usr/bin/env python3
"""Writes book.json (site-only package: no voice scripts, no video scenes). Run make_texts.py and make_art.py first."""
import json
from make_art import PICTURES

RU = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
EN = json.load(open("translation_en.json", encoding="utf-8"))
ALT = {
    "01_company": "Friends at a tea table with a samovar in the evening, a grey-bearded man telling a story",
    "02_ball": "A candle-lit ballroom: a young man dancing with a tall girl in a white dress with a pink sash",
    "03_fan": "A white fan and a single feather plucked from it",
    "04_mazurka": "The colonel in his epaulettes dancing the mazurka with his daughter while the guests watch",
    "05_night": "A candle, a white glove and a small feather on a table as day comes to the window",
    "06_street": "A foggy street in the thaw: a sledge loaded with wood, a carter and a young man walking",
    "07_ranks": "Far off in the mist, two ranks of soldiers with sticks, a drummer and a tall officer",
    "08_glove": "A suede glove and a white feather on trampled, melting snow",
    "cover": "After the Ball: a white feather falling between warm light and a row of grey rods",
}


def fig(part, after, art, en, ru):
    assert 0 < after <= len(RU[part]) == len(EN[part])
    return {"part": part, "after": after, "art": art, "caption": en, "caption_ru": ru}


FIGS = [
    fig("I", 9, "01_company", "“My whole life was changed in one night”", "«Вся жизнь переменилась от одной ночи»"),
    fig("I", 29, "03_fan", "A feather from her fan", "Перышко от веера"),
    fig("I", 36, "04_mazurka", "Father and daughter", "Отец и дочь"),
    fig("I", 41, "05_night", "The feather and the glove", "Перышко и перчатка"),
    fig("II", 3, "07_ranks", "Out of the mist", "Из-за тумана"),
    fig("II", 13, "08_glove", "After the ball", "После бала"),
]
SRC_EN = ("Russian text from ru.wikisource.org («После бала»), after L. N. Tolstoy, Collected Works in 22 volumes, Moscow, 1983, vol. 14. "
          "English translation from “The Forged Coupon, and Other Stories”, edited by C. T. Hagberg Wright (the translator is not named), "
          "Project Gutenberg ebook #243, where the story is called “After the Dance”. For this edition it was checked against the Russian: one "
          "paragraph missing from it (the end of the mazurka) and a few omitted words were translated, several mistakes and misprints were "
          "corrected, and the paragraphs follow the original. The author does not divide the story: the two parts and their titles were made for this edition.")
SRC_RU = ("Текст из русской Викитеки по Собранию сочинений Л. Н. Толстого в 22 томах (М., 1983, т. 14). У автора рассказ не делится на части: "
          "две части и их названия сделаны для этого издания.")
NAMES_EN, NAMES_RU = ["The Ball", "The Morning"], ["Бал", "Утро"]
K = ["I", "II"]
B = {
    "slug": "after-the-ball", "prefix": "After_the_Ball", "lang": "en", "title": "After the Ball", "author": "Leo Tolstoy", "author_ru": "Лев Толстой",
    "year": 1911, "title_original": "После бала",
    "publication_note": "written in 1903; first published after the author’s death, in 1911",
    "source_note": SRC_EN,
    "translation_credit": {"translator": "not named", "editor": "C. T. Hagberg Wright", "gutenberg_id": 243, "url": "https://www.gutenberg.org/ebooks/243",
                           "status": "Project Gutenberg lists it as public domain in the United States",
                           "unverified": "The Gutenberg file gives no year of the printed book; 1911-1912 comes from general knowledge and docs/school-books.md (1912)."},
    "translated_from": "the Russian original",
    "parts": K, "names": dict(zip(K, NAMES_EN)), "art": {"I": "02_ball", "II": "06_street"}, "art_alt": ALT, "art_desc": ALT, "figures": FIGS,
    "glossary": [
        ["Ivan Vasilievich", "the narrator of the story: Ivan the son of Vasily, the polite form of address."],
        ["Varinka", "a familiar form of the name Varvara (Barbara)."],
        ["carnival", "Maslenitsa, the week of feasting before the Great Lent."],
        ["provincial marshal", "the head of the nobility of a province, elected by the nobles."],
        ["mazurka", "a lively Polish dance in which partners were chosen and figures led, a high point of a Russian ball."],
        ["“Pride”", "in the mazurka two young men each took the name of a quality, and the lady chose between the names without knowing whose was whose."],
        ["ma chère", "French for “my dear”."],
        ["Nicolas I", "Emperor of Russia from 1825 to 1855, under whom army discipline was especially harsh."],
        ["Alphonse Karr", "a French writer and journalist (1808-1890)."],
        ["beaten through the ranks", "a military punishment: the man was led between two lines of soldiers, each of whom had to strike him with a stick."],
    ],
    "thumb_art": "02_ball", "thumb_position": "50% 60%", "thumb_sub": "A STORY", "cover_bg": ["#3a1826", "#56667a"],
    "summary": "A young man in love dances all night at a provincial ball; at dawn he sees the girl’s father, the charming colonel, directing a cruel military punishment. That morning changes his whole life.",
    "site_description": ("Ivan Vasilievich maintains that a life can be turned by chance, and tells how his own was changed in a single morning. As a student he was in love with Varinka B., "
                         "and at a carnival ball he danced with her and watched her dance the mazurka with her father, a handsome old colonel. Too happy to sleep, he walked out at dawn towards their house, "
                         "and in the fog on the field saw a soldier being driven through the ranks, with the same colonel walking beside him. Tolstoy wrote this short story in 1903; it was published after his death, "
                         "in 1911. Illustrated, with the Russian text."),
    "tags": ["Tolstoy", "Leo Tolstoy", "After the Ball", "After the Dance", "short story", "Russian literature", "classic literature", "public domain"],
    "hashtags": "#Tolstoy #AfterTheBall #classicliterature #Russianliterature #publicdomain",
    "text_note": "An English translation in the public domain (Project Gutenberg #243, translator not named), checked against the Russian; a missing paragraph was translated and mistakes were corrected for this edition.",
    "ru": {"title": "После бала", "author": "Лев Толстой", "names": dict(zip(K, NAMES_RU)),
           "note": "Рассказ 1903 года, напечатанный после смерти автора. Издание для чтения с оригинальными иллюстрациями.",
           "source_note": SRC_RU, "contents": "Содержание", "back": "О тексте",
           "small": "Текст находится в общественном достоянии. Названия частей и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
           "description": ("Иван Васильевич уверен, что всю жизнь может перевернуть случай, и рассказывает, как переменилась его собственная. Студентом он был влюблён в Вареньку Б. "
                           "и на масленичном балу танцевал с нею и любовался, как она идёт в мазурке с отцом, красивым старым полковником. А на рассвете, в тумане на поле, "
                           "увидел, как солдата гонят сквозь строй, и рядом шёл тот самый полковник. Рассказ написан в 1903 году и напечатан после смерти Толстого, в 1911-м.")},
}
used = set(B["art"].values()) | {f["art"] for f in FIGS}
assert used == set(PICTURES) and set(ALT) == set(PICTURES) | {"cover"}
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(FIGS), "figures")
