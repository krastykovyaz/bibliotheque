#!/usr/bin/env python3
"""Writes book.json. Run in this folder; then build_inputs.py (voice scripts and video fields)."""
import json

SRC_EN = ("Old Russian text of Yermolai-Erazm’s tale (mid-16th century) from the electronic library of the Pushkin House (Library of the Literature of Old Rus, vol. 9, text prepared by R. P. Dmitrieva), "
          "compared with a second electronic copy. Only the Old Russian column was used, not the modern translation printed beside it. "
          "English translation made with AI (Claude) for this edition from the Old Russian. The subheadings “Prologue”, “The Tale” and “In Their Praise” were added for this edition.")
SRC_RU = ("Перевод на современный русский язык — наш: выполнен для этого издания с помощью ИИ (Claude) с древнерусского подлинника. Повесть написал Ермолай-Еразм в середине XVI века. "
          "Древнерусский текст взят из электронной библиотеки Пушкинского Дома (Библиотека литературы Древней Руси, т. 9, подготовка текста Р. П. Дмитриевой) и сверен с другой электронной копией; "
          "опубликованные современные переводы не использовались. Подзаголовки «Пролог», «Повесть» и «Похвала» добавлены в этом издании.")


def fig(part, after, art, en, ru): return {"part": part, "after": after, "art": art, "caption": en, "caption_ru": ru}


B = {
    "slug": "peter-and-fevronia", "prefix": "Peter_and_Fevronia", "lang": "en",
    "title": "Peter and Fevronia of Murom", "author": "Yermolai-Erazm", "author_ru": "Ермолай-Еразм", "year": 1547,
    "title_original": "Повесть о Петре и Февронии Муромских",
    "publication_note": "written in Muscovy in the middle of the 16th century, about the time of the church council of 1547, and copied by hand for centuries",
    "source_note": SRC_EN,
    "translated_from": "the Old Russian original",
    "translation_credit": {"translator": "Claude (AI), for this edition", "status": "new translation made from a public-domain original"},
    "parts": ["I", "II", "III", "IV"],
    "names": {"I": "The Serpent", "II": "The Maiden of Laskovo", "III": "Exile on the Oka", "IV": "One Coffin"},
    "art": {"I": "1_serpent", "II": "3_loom", "III": "5_crumbs", "IV": "7_veil"},
    "figures": [
        fig("I", 10, "2_sword", "Agric’s sword in the altar wall", "Агриков меч в алтарной стене"),
        fig("II", 9, "4_flax", "A bunch of flax and a stick of wood", "Пучок льна и поленце"),
        fig("III", 9, "6_trees", "The saplings by morning", "Наутро деревца стали деревьями"),
        fig("IV", 3, "8_coffin", "Found together in the one coffin", "Вместе в едином гробе"),
    ],
    "art_alt": {
        "1_serpent": "Prince Peter raises a sword against a winged serpent in a palace chamber",
        "2_sword": "A boy shows Prince Peter a sword lying in a cleft of the brick altar wall",
        "3_loom": "Fevronia weaves at her loom in a village house while a hare leaps before her and a young man stands in the doorway",
        "4_flax": "Fevronia hands the prince’s servant a stick of wood; a small bunch of flax lies on the bench",
        "5_crumbs": "At the prince’s table Fevronia’s opened hand holds grains of incense, with fragrant smoke rising",
        "6_trees": "Morning on the bank of the Oka: two cauldrons hang from young trees in full leaf, the boats moored below",
        "7_veil": "Fevronia, in a nun’s habit, embroiders a church veil by candlelight; a messenger waits at the door",
        "8_coffin": "A single stone coffin for two in a candlelit church, the saints lying side by side",
        "cover": "Peter and Fevronia stand together by the Oka, with a hare at their feet",
    },
    "glossary": [
        ["Murom", "one of the oldest towns of Russia, on the river Oka."],
        ["Agric’s sword", "a wonder-working sword of old tales; Agric was a legendary hero."],
        ["Ryazan", "the neighbouring principality, down the Oka from Murom."],
        ["weeping on loan", "in the old riddle, mourning at a funeral: the mourner will be mourned in turn."],
        ["tree-climbers", "gatherers of wild honey, who took it from hollows high in forest trees; a lowly trade."],
        ["leaven", "sour starter for bread."],
        ["boyars", "the chief nobles, who served as the prince’s council."],
        ["David and Euphrosyne", "the new names that Peter and Fevronia took as monk and nun."],
        ["veil", "in the Russian <i>vozdukh</i>, the cloth laid over the chalice and paten in church."],
        ["25 June", "the date of their death by the old calendar; the Russian Church keeps it on 8 July."],
    ],
    "thumb_art": "3_loom", "thumb_position": "50% 50%", "thumb_sub": "AN OLD RUSSIAN TALE", "cover_bg": ["#1f3450", "#6d6a3e"],
    "summary": "A prince slays a serpent and falls ill from its blood. A wise peasant maiden can heal him, if he will marry her.",
    "site_description": "Prince Peter of Murom kills an evil serpent and is covered with sores from its blood. A village girl, Fevronia, who speaks in riddles, can cure him, but her price is marriage. The boyars will not forgive her birth, and the two must choose between the throne and each other. A 16th-century tale of Old Rus by Yermolai-Erazm, in a new English translation, with a new modern Russian translation and new illustrations.",
    "tags": ["Peter and Fevronia", "Murom", "Yermolai-Erazm", "Old Russian literature", "Russian literature", "classic literature", "public domain"],
    "hashtags": "#PeterAndFevronia #classicliterature #russianliterature #publicdomain",
    "ru": {
        "title": "Повесть о Петре и Февронии Муромских", "author": "Ермолай-Еразм",
        "names": {"I": "Змей", "II": "Девица из Ласкова", "III": "Изгнание на Оке", "IV": "Единый гроб"},
        "note": "Повесть середины XVI века в нашем переводе на современный русский язык. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU, "contents": "Содержание", "back": "О тексте",
        "description": "Муромский князь Петр убивает змея и покрывается язвами от его крови. Исцелить его может мудрая крестьянская девушка Феврония, говорящая загадками, но только став его женой. Повесть Ермолая-Еразма XVI века в новом переводе на современный русский язык с новыми иллюстрациями.",
        "publication_note": "Написана в середине XVI века", "thumb_sub": "ДРЕВНЕРУССКАЯ ПОВЕСТЬ", "hashtags": "#ПетриФеврония #русскаяклассика",
        "tags": ["Петр и Феврония", "Муром", "Ермолай-Еразм", "древнерусская литература", "школьная программа", "русская литература"],
    },
}
T = json.load(open("translation_en.json", encoding="utf-8"))
for f in B["figures"]:
    assert 0 < f["after"] <= sum(not p.startswith("§ ") for p in T[f["part"]]) and f["art"] in B["art_alt"]
assert all(B["art"][p] in B["art_alt"] for p in B["parts"])
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
