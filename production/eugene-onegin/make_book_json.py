#!/usr/bin/env python3
"""Writes book.json for Eugene Onegin (site fields, glossary, Russian block, translation credit).  Run in this folder after build_inputs.py and make_art_onegin.py."""
import json, re, sys
sys.dont_write_bytecode = True
from make_art_onegin import REG
from build_inputs import PARTS, NAMES, NAMES_RU, stats

SRC_EN = ("Russian text from ru.wikisource.org (the text of A. S. Pushkin, Complete Works in 10 volumes, vol. 5, Leningrad: Nauka, 1977), the full novel in verse, "
          "eight chapters, without the poet's epigraphs and notes. English text: «Eugene Onéguine: A Romance of Russian Life in Verse», translated by Lieut.-Col. Henry Spalding "
          "(London: Macmillan, 1881), from Project Gutenberg, ebook #23997; in the public domain.")
SRC_RU = ("Текст с ru.wikisource.org (А. С. Пушкин, Полное собрание сочинений в 10 томах, т. 5, Л.: Наука, 1977), роман в стихах целиком, восемь глав, "
          "без эпиграфов и примечаний поэта.")
EN_DESC = ("Onegin, a bored young dandy from Petersburg, inherits a country estate from his uncle and meets the poet Lensky and the dreamy girl Tatyana, "
           "who writes him a passionate letter. He answers with a sermon, then kills his best friend in a duel he could have avoided. Years later he meets Tatyana again, "
           "a grand lady in Petersburg, and falls in love. Pushkin’s novel in verse, in fourteen-line stanzas, is the foundation of Russian literature.")
book = {
    "slug": "eugene-onegin", "prefix": "Eugene_Onegin", "lang": "en", "title": "Eugene Onegin", "author": "Alexander Pushkin", "author_ru": "Александр Пушкин",
    "year": 1833, "title_original": "Евгений Онегин. Роман в стихах",
    "publication_note": "written 1823–1831 at Kishinev, Odessa, Mikhailovskoe and Boldino; the chapters appeared one by one from 1825 to 1832, the first complete edition in 1833, the final text in 1837",
    "source_note": SRC_EN, "translated_from": "the English verse translation by Henry Spalding (1881)",
    "translation": {"translator": "Henry Spalding", "translator_title": "Lieut.-Col.", "year": 1881, "publisher": "Macmillan and Co., London",
                    "source": "Project Gutenberg", "gutenberg_id": 23997, "gutenberg_url": "https://www.gutenberg.org/ebooks/23997", "status": "public domain",
                    "verse": "rhymed, in the Onegin stanza of fourteen lines"},
    "text_note": "The English is Henry Spalding’s rhymed verse translation of 1881, in the public domain, with its Victorian spelling of names (Onéguine, Tattiana). It follows the Russian stanza by stanza; a few stanzas that exist in only one of the two texts are left out of both (see the notes).",
    "parts": PARTS, "names": NAMES, "art": {"I": "1_post_road", "II": "2_manor", "III": "3_nurse_night", "IV": "4_alley", "V": "5_bear_dream", "VI": "6_duel", "VII": "7_moscow_road", "VIII": "8_ball"},
    "art_alt": {k: v[1] for k, v in REG.items()}, "focus": {k: v[2] for k, v in REG.items()}, "fx": {k: v[3] for k, v in REG.items() if v[3]},
    "glossary": [
        ["Onégin", "Evgeny Onegin, the hero. The name comes from the river Onega in the far north."],
        ["Tattiana (Tatyana)", "Spalding’s spelling of Tatyana Larina, the heroine."],
        ["Lenski", "Vladimir Lensky, the young poet and Onegin’s neighbour."],
        ["Canto", "a chapter of a long poem. Pushkin’s novel has eight."],
        ["Onegin stanza", "Pushkin’s own form: fourteen lines of iambic tetrameter, rhymed ABAB CCDD EFFE GG."],
        ["Neva", "the river of Saint Petersburg, where Onegin was born and grew up."],
        ["Ruslan and Liudmila", "Pushkin’s earlier poem (1820); “friends of Liudmila and Ruslan” are its readers."],
        ["Svetlana", "the heroine of a ballad by Zhukovsky, who dreams of her future husband; Tatyana’s dream echoes it."],
        ["Name-day", "the feast of the saint a person is named after, celebrated like a birthday. Tatyana’s is on 12 January."],
        ["Mazurka", "a lively Polish dance, the high point of every ball."],
        ["Kvass, samovar", "a sour bread drink and the Russian tea-urn."],
        ["Barshtchina, obrok", "serf labour on the master’s land, and the money rent that replaced it."],
        ["Guillot, Zaretsky", "Lensky’s French and Russian seconds. Zaretsky is a former gambler and duellist."],
        ["Hymen", "the Greek god of marriage."],
        ["Larine", "the Larin family: Tatyana’s and Olga’s mother and father."],
        ["Moscow assembly", "the Assembly of Nobles, a public ball where young ladies were shown to bridegrooms."],
        ["Childe Harold, Don Juan", "heroes of Lord Byron’s poems, models for Onegin’s pose."],
    ],
    "thumb_art": "6_duel", "thumb_position": "50% 55%", "thumb_sub": "A NOVEL IN VERSE", "cover_bg": ["#1c1a3a", "#7a5a78"],
    "summary": "A bored Petersburg dandy, a young poet, a girl who writes the first letter, and a duel that cannot be undone. Pushkin’s novel in verse, in Henry Spalding’s rhymed English.",
    "site_description": EN_DESC,
    "tags": ["Pushkin", "Alexander Pushkin", "Eugene Onegin", "novel in verse", "Russian poetry", "Tatyana", "Lensky", "classic literature", "Russian literature", "public domain", "English translation", "Spalding"],
    "hashtags": "#Pushkin #EugeneOnegin #poetry #russianliterature #publicdomain",
    "ru": {
        "title": "Евгений Онегин", "author": "Александр Пушкин", "names": NAMES_RU,
        "note": "Роман в стихах. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU, "contents": "Содержание", "back": "О тексте",
        "small": "Текст романа находится в общественном достоянии. Названия глав даны в этом издании; иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Скучающий петербургский щёголь Онегин получает в наследство деревню, знакомится с юным поэтом Ленским и мечтательной Татьяной, которая первой пишет ему о любви. Он отвечает ей нравоучением, а потом убивает лучшего друга на дуэли. Через годы он встречает Татьяну в Петербурге, уже светской дамой, и влюбляется сам. Роман в стихах Пушкина, «энциклопедия русской жизни».",
        "thumb_sub": "РОМАН В СТИХАХ", "hashtags": "#Пушкин #ЕвгенийОнегин #поэзия #русскаяклассика #школьнаяпрограмма",
        "tags": ["Пушкин", "Александр Пушкин", "Евгений Онегин", "роман в стихах", "Татьяна", "Ленский", "русская классика", "школьная программа", "поэзия"],
    },
}
json.dump(book, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("book.json written;", len(book["glossary"]), "glossary entries")
