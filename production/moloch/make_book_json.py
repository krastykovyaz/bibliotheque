#!/usr/bin/env python3
"""Writes book.json of the reading edition (no voices or video)."""
import json
from make_art import PICTURES

K = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI"]
EN = ["The Works", "The Rail Mill", "The Road to Shepetovka", "On the Balcony", "The Night Talk", "The Arrival", "The Blast Furnace",
      "The Gift Horse", "The Special Train", "The Mad Ravine", "The Fire"]
RU = ["Завод", "В прокатной", "Дорога в Шепетовку", "На балконе", "Ночной разговор", "Приезд", "Домна",
      "Дарёный конь", "Экстренный поезд", "Бешеная балка", "Пожар"]
ALT = {
    "01_works": "A rainy grey morning: a man in a hooded cloak stands on a rise above a vast iron works with blast furnaces, iron towers, chimneys and little trains",
    "02_rail_shop": "In a dark workshop a welding furnace blazes and a white-hot bar lies on the rollers; a man in a cloak watches while another touches his shoulder",
    "03_ride": "A man rides a bay horse across autumn fields towards a white house with a red roof and a small pond",
    "04_balcony": "Evening with a huge red moon: a young woman in a yellow blouse sits on the balcony rail by a post, a man on a low bench below her",
    "05_window": "Night: a man in white stands at the open window pointing at the works in a red glow; the doctor lies on the sofa",
    "06_station": "At Ivankovo station an enormous red-haired man steps down from a blue private carriage while engineers and a young lady in yellow wait",
    "07_service": "A priest in green vestments and a great crowd of workmen at the service beside the foundation pit, the furnaces and chimneys behind",
    "08_blowing_in": "Workmen with a long crowbar open the new furnace; molten iron runs out in a shower of sparks while the patron looks on",
    "09_riders": "Two riders meet on the road: the engineer on a bay horse and a young woman in a dark green habit and top hat; a third rider lags behind",
    "10_train": "At sunset a locomotive decked with garlands, flowers and flags stands at the platform before lighted first-class carriages",
    "11_women": "Workmen's wives kneel with their infants round the huge red-haired man beside his carriage",
    "12_ball": "A night picnic in a forest clearing: coloured lanterns, a pavilion, dancing couples, and a man in a cloak standing apart",
    "13_toast": "The red-haired patron raises a glass of champagne at a long table with candelabra; the engineer sits apart at the near end",
    "14_fire": "The works on fire at night: flames, a dark crowd on the dam reflected in the pond, a man beside his carriage",
    "15_boilers": "Under three great boilers a man alone shovels coal into the roaring furnaces",
    "16_hospital": "Morning in the works hospital: the doctor sits by the oilcloth sofa where the engineer sleeps with a compress on his head",
}


def fig(part, after, art, en, ru):
    return {"part": part, "after": after, "art": art, "caption": en, "caption_ru": ru}


SRC_EN = ("This English translation was made for this edition with AI (Claude) from the Russian original, paragraph for paragraph. "
          "The eleven chapters are the author’s; their titles were made for this edition. The footnotes marked “Author’s note” are Kuprin’s.")
SRC_RU = ("Текст из русской Викитеки (по Собранию сочинений А. И. Куприна в 6 томах, М.: Гослитиздат, 1957–1958, т. 2); "
          "редакторские примечания опущены, авторские сохранены. Одиннадцать глав принадлежат автору, их названия сделаны для этого издания.")

B = {
    "slug": "moloch",
    "prefix": "Moloch",
    "lang": "en",
    "title": "Moloch",
    "author": "Alexander Kuprin",
    "author_ru": "Александр Куприн",
    "year": 1896,
    "title_original": "Молох",
    "source_note": SRC_EN,
    "translated_from": "the Russian original, with AI (Claude)",
    "parts": K,
    "names": dict(zip(K, EN)),
    "art": dict(zip(K, ["01_works", "02_rail_shop", "03_ride", "04_balcony", "05_window", "06_station", "07_service", "09_riders", "10_train", "12_ball", "14_fire"])),
    "figures": [
        fig("VII", 11, "08_blowing_in", "The blowing-in of the new furnace", "Задувка новой домны"),
        fig("IX", 15, "11_women", "The women at the station", "Бабы на вокзале"),
        fig("X", 92, "13_toast", "“Hold high our banner”", "«Держите высоко наше знамя»"),
        fig("XI", 46, "15_boilers", "In the stokehole", "В кочегарке"),
        fig("XI", 60, "16_hospital", "In the works hospital", "В заводской больнице"),
    ],
    "art_alt": ALT,
    "toc_num_mm": 12,
    "glossary": [
        ["Moloch", "a god of the ancient Near East to whom, as the Bible tells, children were sacrificed; Dagon was the god of the Philistines."],
        ["verst, sazhen", "old Russian measures: a verst is 1.07 km (3,500 ft), a sazhen 2.13 m (7 ft)."],
        ["pood", "16.4 kg (36 lb)."],
        ["Cowper stove", "a tall iron tower in which the air blown into a blast furnace is heated."],
        ["blowing-in", "the first heating and lighting of a new blast furnace."],
        ["Little Russian", "the name then used in Russia for Ukrainian."],
        ["Ilovaisky", "author of a school textbook of Russian history."],
        ["vint", "a Russian card game, related to whist."],
        ["Amphitryon", "a generous host, after a figure of Molière’s comedy."],
        ["Pravaz syringe", "an early syringe for injections under the skin, named after its French inventor."],
    ],
    "thumb_art": "14_fire",
    "cover_bg": ["#0e0a14", "#2a0e10"],
    "summary": "An engineer who hates the iron works that he serves watches it devour its people, while the millionaire who rules it buys the girl he loves.",
    "site_description": "Engineer Bobrov, nervous, honest and struggling against a morphine habit, comes to see the great iron works that pays him as a Moloch that devours human lives. Then the all-powerful shareholder Kvashnin arrives from Petersburg and takes an interest in the family of the girl Bobrov loves. Alexander Kuprin’s tale of 1896, in an English translation made with AI (Claude).",
    "tags": ["Kuprin", "Alexander Kuprin", "Moloch", "Russian literature", "classic literature", "novella", "public domain"],
    "hashtags": "#Kuprin #classicliterature #russianliterature #publicdomain",
    "ru": {
        "title": "Молох",
        "author": "Александр Куприн",
        "names": dict(zip(K, RU)),
        "note": "Повесть 1896 года. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU,
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия глав и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Инженер Бобров, нервный, честный и борющийся с привычкой к морфию, видит в огромном металлургическом заводе, который платит ему жалованье, Молоха, пожирающего человеческие жизни. Но вот из Петербурга приезжает всесильный акционер Квашнин и начинает бывать в семье девушки, которую любит Бобров. Повесть Александра Куприна 1896 года.",
        "hashtags": "#Куприн #русскаяклассика #Молох #общественноедостояние",
        "tags": ["Куприн", "Александр Куприн", "Молох", "русская классика", "повесть"],
    },
}
assert set(PICTURES) == set(ALT) == set(B["art"].values()) | {f["art"] for f in B["figures"]}
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(PICTURES), "pictures")
