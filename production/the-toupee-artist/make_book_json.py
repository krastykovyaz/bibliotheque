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


K = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII", "XVIII", "XIX"]
EN = ["Artists", "The Nurse", "The Theatre", "Arkady", "The Earrings", "The Count’s Brother", "A Request", "The Poodle", "Ten Gold Pieces", "The Performance",
      "The Flight", "The Priest’s House", "The Clock Case", "The Return", "The Calf House", "The Stone", "The Letter", "The Inn", "The Flacon"]
RU = ["Художники", "Няня", "Театр", "Аркадий", "Серьги", "Брат графа", "Просьба", "Пудель", "Десять золотых", "Спектакль",
      "Побег", "У священника", "Часовой футляр", "Возвращение", "Телячья изба", "Камень", "Письмо", "Постоялый двор", "Плакончик"]
ALT = {
    "01_grave": "An old nurse with white hair and a little boy by a simple grave with a wooden cross, a church and grey ruins behind",
    "02_dressing": "By candlelight a young hairdresser dresses the hair of a young actress before an oval mirror",
    "03_theatre": "Two actresses on the stage of a serf theatre with red curtains and footlights",
    "04_pistols": "The hairdresser shaves a stout gentleman; two pistols and gold pieces lie on the table",
    "05_flight": "A sledge drawn by three horses races through a moonlit winter night",
    "06_clock": "A frightened girl looks out through the lattice of a tall clock case; an old priest stands by",
    "07_calves": "A young woman whose hair has turned white and an old woman in blue homespun among calves in the calf house",
    "08_letter": "A white-haired young woman reads a letter by a window at sunset",
    "09_night": "At night the old nurse stands by the window with a little flacon while a child sleeps",
}
B = {
 "slug": "the-toupee-artist", "prefix": "The_Toupee_Artist", "lang": "en", "title": "The Toupee Artist", "author": "Nikolai Leskov", "author_ru": "Николай Лесков", "year": 1883,
 "title_original": "Тупейный художник",
 "publication_note": "first published in 1883",
 "source_note": "This English translation was made for this edition with AI (Claude) from the Russian original, paragraph for paragraph. The nineteen parts and the footnote are the author’s; the part titles were made for this edition.",
 "translated_from": "the Russian original, with AI (Claude)",
 "parts": K, "names": dict(zip(K, EN)), "art": {"I": "01_grave", "IV": "02_dressing", "VII": "04_pistols", "XI": "05_flight", "XV": "07_calves"},
 "figures": [fig("V", "Граф тогда всю знать", "03_theatre", "Count Kamensky’s theatre", "Театр графа Каменского"),
             fig("XIII", "Футляр, в котором", "06_clock", "In the clock case", "В часовом футляре"),
             fig("XVII", "«Верная моя Люба", "08_letter", "The letter", "Письмо"),
             fig("XIX", "— Спасибо, голубчик", "09_night", "The flacon", "Плакончик")],
 "art_alt": ALT,
 "toc_num_mm": 14,
 "glossary": [["toupee artist", "a serf theatre’s hairdresser and make-up man; a toupee was a tuft of hair raised over the forehead."],
              ["19 February 1861", "the day the emancipation of the serfs was proclaimed."],
              ["Sazikov, Ovchinnikov", "well-known Russian silversmiths."],
              ["Worth", "Charles Frederick Worth, the Paris dressmaker."],
              ["serf actresses", "actresses who were the property of the landowner who kept the theatre."],
              ["quit-rent", "a yearly payment by a serf allowed to earn his living elsewhere."],
              ["Trop beaucoup", "French, “too much”."],
              ["Rushchuk", "a town on the Danube, then Turkish, now Ruse in Bulgaria."],
              ["ducat", "a gold coin."],
              ["knout", "a heavy whip used by the executioner."],
              ["flacon", "a little bottle; the nurse’s word for her phial of vodka."]],
 "thumb_art": "02_dressing", "thumb_position": "40% 50%", "thumb_sub": "A STORY", "cover_bg": ["#3a1e2e", "#3a1e2e"],
 "summary": "In the serf theatre of a cruel count a hairdresser and an actress love each other, and try to escape.",
 "site_description": "An old nurse sits by a grave in Oryol and tells a boy about her youth as a serf actress in Count Kamensky’s theatre, about Arkady, the gifted hairdresser she loved, and their flight one winter night. Nikolai Leskov’s story of 1883, in an English translation made with AI (Claude), with the Russian text and new illustrations.",
 "tags": ["Leskov", "Nikolai Leskov", "The Toupee Artist", "Russian literature", "classic literature", "serfdom", "short story", "public domain"],
 "hashtags": "#Leskov #classicliterature #russianliterature #publicdomain",
 "ru": {"title": "Тупейный художник", "author": "Николай Лесков", "names": dict(zip(K, RU)), "note": "Рассказ 1883 года. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": "Текст из русской Викитеки (по Библиотеке Максима Мошкова), без изменений; примечания редакторов опущены, примечание автора сохранено. Девятнадцать частей принадлежат автору, их названия сделаны для этого издания.",
        "contents": "Содержание", "back": "О тексте",
        "description": "Старая няня сидит у могилы в Орле и рассказывает мальчику о своей молодости в крепостном театре графа Каменского, о любимом ею тупейном художнике Аркадии и о том, как они бежали зимней ночью. Рассказ Николая Лескова 1883 года с новыми иллюстрациями."},
}

assert set(ALT) == set(PICTURES) and {*B["art"].values(), *(f["art"] for f in B["figures"])} == set(PICTURES)
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json")
