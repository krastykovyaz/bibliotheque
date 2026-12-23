#!/usr/bin/env python3
"""Writes book.json of the reading edition (no voices or video)."""
import json
from make_art import PICTURES

RU_T = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}


def fig(part, start, art, cap, cap_ru):
    """The picture follows the paragraph whose Russian text begins with `start` (both languages have the same paragraphs)."""
    body = [p for p in RU_T[part] if not p.startswith("§ ")]
    n = next(i for i, p in enumerate(body, 1) if p.replace("\xa0", " ").startswith(start))
    return {"part": part, "after": n, "art": art, "caption": cap, "caption_ru": cap_ru}


K, EN, RU = ["I"], ["The Glasshouse"], ["Оранжерея"]
ALT = {
    "01_sunset": "A great glasshouse glows red in the setting sun, a tall palm inside it",
    "02_plants": "Inside the glasshouse: a tall palm among ferns, cacti and a barrel-like cycad, a small creeping herb at its foot",
    "03_brazilian": "A visitor in a light suit points up at the palm; the director sits with his microscope in a little glass cabin",
    "04_quarrel": "The crowded plants of the glasshouse: cactus, cycad, fern and the palm above them all",
    "05_breaking": "The crown of the palm breaks through the roof and splinters of glass fly",
    "06_above": "The palm stands above the glass dome under a grey sky in the sleet",
    "07_yard": "The felled palm lies in the back yard in the snow, the little herb on it",
}
B = {
 "slug": "attalea-princeps", "prefix": "Attalea_Princeps", "lang": "en", "title": "Attalea princeps", "author": "Vsevolod Garshin", "author_ru": "Всеволод Гаршин", "year": 1880,
 "title_original": "Attalea princeps",
 "publication_note": "first published in «Русское богатство», 1880, No. 1",
 "source_note": "This English translation was made for this edition with AI (Claude) from the Russian original, paragraph for paragraph. The part title was made for this edition.",
 "translated_from": "the Russian original, with AI (Claude)",
 "parts": K, "names": dict(zip(K, EN)), "art": {"I": "01_sunset"},
 "figures": [fig("I", "Сквозь толстые прозрачные", "02_plants", "The captives", "Пленники"),
             fig("I", "— А! — сказал он", "03_brazilian", "“I know this tree.”", "«Я знаю это дерево»"),
             fig("I", "Тут корица", "04_quarrel", "A heated quarrel", "Горячая перебранка"),
             fig("I", "И в эту минуту", "05_breaking", "A ringing blow", "Звонкий удар"),
             fig("I", "«Только-то?", "06_above", "“Is that all?”", "«Только-то?»"),
             fig("I", "Один из садовников", "07_yard", "The back yard", "На заднем дворе")],
 "art_alt": ALT,
 "glossary": [["Attalea princeps", "the botanists’ Latin name of a Brazilian palm; princeps means “first” or “chief”."],
              ["sazhen", "an old Russian measure, about 2.13 metres; five sazhens are some eleven metres."],
              ["sago palm", "a tropical plant from which sago is obtained."],
              ["cinnamon", "the cinnamon tree, whose bark is stripped to make the spice."],
              ["cycad", "a palm-like plant with a thick trunk."]],
 "thumb_art": "02_plants", "thumb_position": "50% 40%", "thumb_sub": "A TALE", "cover_bg": ["#1a2444", "#8a7a80"],
 "summary": "A tall palm in a botanical garden’s glasshouse resolves to grow until it breaks through the roof into freedom.",
 "site_description": "In the glasshouse of a botanical garden a tall southern palm longs for the open sky. The other plants call her dream nonsense; only a small creeping herb believes in her. Vsevolod Garshin’s tale of 1880 about freedom and its price, in an English translation made with AI (Claude), with the Russian text and new illustrations.",
 "tags": ["Garshin", "Vsevolod Garshin", "Attalea princeps", "Russian literature", "classic literature", "fairy tale", "public domain"],
 "hashtags": "#Garshin #classicliterature #russianliterature #publicdomain",
 "ru": {"title": "Attalea princeps", "author": "Всеволод Гаршин", "names": dict(zip(K, RU)), "note": "Сказка 1880 года. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": "Текст из русской Викитеки (по Библиотеке Максима Мошкова), без изменений; примечания редакторов опущены. Название части сделано для этого издания.",
        "contents": "Содержание", "back": "О тексте",
        "description": "В оранжерее ботанического сада высокая южная пальма тоскует по открытому небу. Другие растения называют её мечту вздором, и только маленькая травка верит в неё. Сказка Всеволода Гаршина 1880 года о свободе и её цене с новыми иллюстрациями."},
}

assert set(ALT) == set(PICTURES) and {*B["art"].values(), *(f["art"] for f in B["figures"])} == set(PICTURES)
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json")
