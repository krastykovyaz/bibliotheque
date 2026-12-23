#!/usr/bin/env python3
"""Writes book.json of the reading edition (no voices or video)."""
import json
from make_art import PICTURES

K = ["*", "1", "2", "3", "4"]
EN = ["Prologue", "Down with Your Love", "Down with Your Art", "Down with Your Order", "Down with Your Religion"]
RU = ["Пролог", "Долой вашу любовь", "Долой ваше искусство", "Долой ваш строй", "Долой вашу религию"]
T = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}


def fig(part, first, art, en, ru):
    """A picture after the stanza that begins with these Russian words."""
    hits = [i for i, s in enumerate(T[part], 1) if s.startswith(first)]
    assert len(hits) == 1, (part, first, hits)
    return {"part": part, "after": hits[0], "art": art, "caption": en, "caption_ru": ru}


FIGURES = [
    fig("1", "Полночь", "03_midnight", "“Midnight, rushing about with a knife”", "«Полночь, с ножом мечась»"),
    fig("1", "Вошла ты", "04_door", "“In you came”", "«Вошла ты»"),
    fig("1", "Нервы", "05_nerves", "“Nerves — big ones, little ones”", "«Нервы — большие, маленькие»"),
    fig("1", "Люди нюхают", "06_fire", "“His heart’s on fire”", "«У него пожар сердца»"),
    fig("2", "Это взвело", "08_speaker", "“The Golgothas of lecture halls”", "«Голгофы аудиторий»"),
    fig("3", "Гром из-за тучи", "10_thunder", "“Thunder crawled from behind a cloud”", "«Гром из-за тучи, зверея, вылез»"),
    fig("3", "Ежусь", "11_tavern", "“I shiver, flung into tavern corners”", "«Ежусь, зашвырнувшись в трактирные углы»"),
    fig("4", "Кровью сердца", "13_heart", "“With the heart’s blood I gladden the road”", "«Кровью сердца дорогу радую»"),
    fig("4", "Вселенная спит", "14_universe", "“The universe sleeps”", "«Вселенная спит»"),
]

B = {
    "slug": "a-cloud-in-trousers",
    "prefix": "A_Cloud_in_Trousers",
    "lang": "en",
    "title": "A Cloud in Trousers",
    "author": "Vladimir Mayakovsky",
    "author_ru": "Владимир Маяковский",
    "year": 1915,
    "title_original": "Облако в штанах",
    "publication_note": "a poem, finished in 1915 and first published that year with censorship cuts; in full in 1918",
    "source_note": "This English translation was made for this edition with AI (Claude) from the Russian original, line for line, mostly unrhymed.",
    "translated_from": "the Russian original, with AI (Claude)",
    "note": "A tetraptych: a prologue and four parts.",
    "text_note": "Translated line for line with AI (Claude). The names of the four parts are taken from the four cries the author named in his preface of 1918.",
    "parts": K,
    "names": dict(zip(K, EN)),
    "art": dict(zip(K, ["01_cloud", "02_window", "07_street", "09_blouse", "12_knock"])),
    "figures": FIGURES,
    "art_alt": {k: v[1] for k, v in PICTURES.items()},
    "glossary": [
        ["tetraptych", "a work in four panels."],
        ["Maria", "the woman the poet waits for in Odessa, where Mayakovsky came on a reading tour in 1914."],
        ["the Lusitania", "a British liner sunk by a German submarine in May 1915."],
        ["nihil", "Latin for “nothing”."],
        ["Krupps", "the German family of arms makers."],
        ["Zarathustra", "the prophet in Nietzsche’s book Thus Spoke Zarathustra."],
        ["Burliuk", "David Burliuk, painter and poet, Mayakovsky’s friend; he was blind in one eye."],
        ["yellow blouse", "the blouse Mayakovsky wore on stage to shock the public."],
        ["Van Houten’s cocoa", "newspapers told of a condemned man who agreed to shout this advertisement at his execution."],
        ["Severyanin", "Igor Severyanin, a fashionable poet of the time."],
        ["Galliffet", "the French general who cruelly put down the Paris Commune in 1871."],
        ["Mamai", "a khan of the Golden Horde; the story of victors feasting on the bodies of the beaten belongs to an earlier battle."],
        ["Azef", "Yevno Azef, a police agent inside a revolutionary party, a byword for treachery."],
        ["Presnya", "a working district of Moscow."],
        ["Tiana", "a woman in a sonnet by Severyanin."],
        ["cakewalk", "in the original the ki-ka-pu, a dance in fashion then."],
    ],
    "thumb_art": "01_cloud",
    "cover_bg": ["#4a6fa5", "#171c34"],
    "summary": "A young poet of twenty-two waits in an Odessa hotel for Maria, who comes at last to say that she is marrying another. From that wound he turns on love, art, the social order and God. Mayakovsky’s poem of 1915.",
    "site_description": "In Odessa a young poet waits hour after hour for Maria. She comes to say that she is getting married. What follows is a cry in four parts: down with your love, your art, your social order, your religion. Vladimir Mayakovsky’s poem of 1915, in an English translation made line for line with AI (Claude).",
    "tags": ["Mayakovsky", "Vladimir Mayakovsky", "A Cloud in Trousers", "futurism", "poetry", "Russian literature", "classic literature", "public domain"],
    "hashtags": "#Mayakovsky #poetry #russianliterature #publicdomain",
    "ru": {
        "title": "Облако в штанах",
        "author": "Владимир Маяковский",
        "names": dict(zip(K, RU)),
        "note": "Тетраптих. Поэма 1915 года.",
        "source_note": "Текст из русской Викитеки (по Полному собранию сочинений в 13 томах, 1955—1961), без изменений; примечания редакторов и номера строк опущены. Названия частей взяты из предисловия автора 1918 года.",
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Молодой поэт в Одессе час за часом ждёт Марию. Она приходит сказать, что выходит замуж. Дальше — крик в четырёх частях: долой вашу любовь, ваше искусство, ваш строй, вашу религию. Поэма Владимира Маяковского 1915 года.",
        "hashtags": "#Маяковский #ОблакоВШтанах #поэзия #русскаяклассика",
        "tags": ["Маяковский", "Владимир Маяковский", "Облако в штанах", "поэма", "футуризм", "русская классика"],
    },
}
assert set(PICTURES) == set(B["art"].values()) | {f["art"] for f in FIGURES}
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(PICTURES), "pictures")
