#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json (build_inputs.py); alt texts, camera focus points and fx from the painters' META (make_art.py)."""
import json, re
from make_art import NAMES, META

K = [str(i) for i in range(1, 17)]
EN = ["The Snowbound Inn", "The Artel and Its Angel", "The Bridge on the Dnieper", "The Steel Bolts and Pimen", "The Lady and the Substitute Icons", "Mikhailitsa’s Dream", "The Officials Land",
      "The Sealing of the Icons", "The Bishop and the Englishman", "The Road to Moscow", "The Hermit in the Forest", "The Painter Sevastyan", "The Plan", "The Night of the Chain",
      "The Vigil and the Bishop", "Dawn at the Inn"]
RU = ["Постоялый двор в метель", "Артель и её ангел", "Мост на Днепре", "Стальные болты и Пимен", "Барыня и заменные образа", "Сон Михайлицы", "Чиновники на берегу",
      "Печатание икон", "Архиерей и англичанин", "Дорога в Москву", "Старец в лесу", "Иконописец Севастьян", "Замысел", "Ночь над цепью",
      "Бдение и архиерей", "Рассвет на постоялом дворе"]
T = json.load(open("translation_en.json", encoding="utf-8"))
scenes = json.load(open("scenes.json"))
rows = json.load(open("The_Sealed_Angel_voice_script.json"))
byid = {r["id"]: r for r in rows}
first_para = {s["art"]: (byid[s["id"]]["part"], byid[s["id"]]["paragraph"]) for s in scenes}


def fig(art, cap, cap_ru):
    part, p = first_para[art]
    after = sum(1 for t in T[part][:max(1, p - 1)] if not t.startswith("§ "))
    return {"part": part, "after": max(1, after), "art": art, "caption": cap, "caption_ru": cap_ru}


first_of_part = {}
for s_ in scenes:
    first_of_part.setdefault(byid[s_["id"]]["part"], s_["art"])
ART = {k: first_of_part[k] for k in K}
FIGS = [fig("c01_bearskin_and_redhead", "The man in the corner begins his story", "Рассказчик в углу начинает"),
        fig("c02_the_two_chosen_icons", "The Mother of God and the Angel", "Богородица и Ангел"),
        fig("c03_house_on_piles", "The house on piles", "Дом на сваях"),
        fig("c04_ladys_parlour", "The lady and Pimen at tea", "Барыня и Пимен за чаем"),
        fig("c05_the_lady_at_tea", "The lady visits the artel", "Барыня в гостях у артели"),
        fig("c06_marai_over_the_angel", "Old Marai over the fallen Angel", "Дед Марой над упавшим Ангелом"),
        fig("c07_landing_at_bridge", "The officials land", "Чиновники высаживаются"),
        fig("c08_the_threat_in_the_room", "The room of icons", "Горница с иконами"),
        fig("c09_masters_and_schools", "Mark talks icon-painting with the engineer", "Марк рассказывает инженеру об иконописи"),
        fig("c09_englishwoman_curtain", "The Englishwoman behind the curtain", "Англичанка за занавеской"),
        fig("c10_moscow_room", "A rented room in Moscow", "Комната в Москве"),
        fig("c10_forest_road", "Through the forest", "Через лес"),
        fig("c11_hermit_hut", "The hermit’s hut", "Келья старца"),
        fig("c11_morning_hut", "Morning in the hut", "Утро в келье"),
        fig("c12_small_icon", "The tiny icon of the feasts", "Крохотная икона"),
        fig("c13_flood_ice_despair", "The thaw on the river", "Ледоход на реке"),
        fig("c13_the_plan", "The plan is made", "Замысел"),
        fig("c14_night_boat", "The night boat", "Ночная лодка"),
        fig("c14_ice_comes", "Waiting for the ice", "В ожидании льда"),
        fig("c15_angel_loose_seal", "The Angel and the seal", "Ангел и печать")]
FIGS = [f for f in FIGS if f["art"] not in ART.values()]

# glossary: chosen from the translators' notes (glossary_raw.json), in the order of the book
raw = {}
for a, b in json.load(open("glossary_raw.json", encoding="utf-8")):
    raw.setdefault(a.lower(), (a, b))
WANT = ["Christmastide", "St Basil's Eve", "artel", "contractor", "Old Believers", "old Russian faith", "icon", "Stroganov", "Deisis", "Not Made by Hands", "Indiction", "Trinity of Abraham",
        "Palikhovo", "tabernacle", "Bezaleel", "Emmanuel", "Nachal", "iconostasis", "singing from hooks", "Marai", "chain bridge", "offering of oil and candles", "Jewish town", "substitute icons",
        "second mother", "Marochka", "shushun", "sazhen", "prostration", "raskolnik", "minstrel", "Herodias", "khabar", "holy things", "lectern", "drying oil", "constable", "Sabaoth",
        "Mstera and Palikhovo", "service book of Peter Mogila", "egg tempera", "Saint Sophia of Kiev", "verst", "rouble", "Remphan", "Joseph's lament", "skit", "anchorite", "bast shoe (lapot)",
        "ruling church", "arshin", "span", "gesso (levkas)", "riza / oklad", "icon-painter", "pattern-book", "kvass", "table of oblation", "knout", "all-night vigil", "saffron", "precentor",
        "sanctuary (altar)", "absolution", "schism", "Saviour's Christmas", "khalepa", "evening star", "silver plate (basma)", "balancing pole"]
GLOSS = []
for w in WANT:
    if w.lower() in raw:
        GLOSS.append(list(raw[w.lower()]))
    else:
        print("no gloss for", w)

SRC_EN = ("Russian text from ru.wikisource.org (the text of az.lib.ru, after the edition of 1973), compared word for word with the az.lib.ru copy; two stray capital letters inside words were put right, "
          "the editors’ footnotes were left out, and dialogue dashes and quotation marks are given in their usual form. The sixteen chapters are the author’s own numbered chapters. "
          "No English translation in the public domain could be found, so the English translation was made for this edition, paragraph for paragraph; the glossary is original.")
SRC_RU = ("Текст по ru.wikisource.org (текст az.lib.ru, по изданию 1973 года), сверенный слово в слово с копией az.lib.ru; исправлены две случайные заглавные буквы внутри слов, "
          "сноски издания опущены, тире и кавычки диалогов приведены к обычному виду. Шестнадцать глав — авторские, пронумерованные. "
          "Английский перевод в общественном достоянии найти не удалось, поэтому он сделан для этого издания, абзац за абзацем; глоссарий оригинальный.")

EPS = [("The Angel and the Bridge", "Ангел и мост", "c03_dnieper_view", "1", "6",
        "On a snowbound New Year’s Eve in a crowded inn, a small red-haired man tells how his artel of Old Believer masons carried an angel icon to a bridge at Kiev, and what a vain bookkeeper brought on them.",
        "Новогодней метельной ночью на постоялом дворе рыжеватый человечек рассказывает, как его артель старообрядцев-каменщиков принесла икону ангела к мосту в Киеве и что навлёк на неё тщеславный писарь."),
       ("The Sealing of the Angel", "Запечатление ангела", "c08_room_icons_seized", "7", "9",
        "Officials land on the bank, the icons are sealed with hot wax and carried off, and the artel looks for a way to win back its sealed angel.",
        "Чиновники высаживаются на берег, иконы запечатывают и уносят, а артель ищет способ вернуть своего запечатленного ангела."),
       ("To Moscow and the Forest", "В Москву и в лес", "c11_following_old_man", "10", "12",
        "Mark and the boy Levonty walk to Moscow and through the autumn forest, meet a strange hermit, and bring home the painter who can make a copy.",
        "Марк и юный Левонтий идут в Москву и через осенний лес, встречают странного старца и приводят домой мастера, который может написать подмену."),
       ("The Night of the Chain", "Ночь над цепью", "c14_the_chain", "13", "16",
        "In the winter thaw the artel puts its plan to work: the copy, the night boat, the chain across the Dnieper, the vigil in the cathedral and the end of the tale at dawn in the inn.",
        "В зимнюю оттепель артель приводит в исполнение свой замысел: подмена, ночная лодка, цепь над Днепром, бдение в соборе и конец рассказа на рассвете в постоялом дворе.")]
EPISODES = [{"title": t, "title_ru": tr, "thumb_art": art, "from_part": a, "to_part": b, "blurb": bl, "blurb_ru": blr} for t, tr, art, a, b, bl, blr in EPS]

B = {
    "slug": "the-sealed-angel",
    "prefix": "The_Sealed_Angel",
    "lang": "en",
    "title": "The Sealed Angel",
    "author": "Nikolai Leskov",
    "author_ru": "Николай Лесков",
    "year": 1873,
    "title_original": "Запечатленный ангел",
    "publication_note": "first published in 1873 in the magazine «Russky Vestnik»; a Christmas tale told by a stonemason of the old faith, in sixteen chapters",
    "source_note": SRC_EN,
    "translated_from": "the Russian original",
    "parts": K,
    "names": dict(zip(K, EN)),
    "art": ART,
    "figures": FIGS,
    "scenes": scenes,
    "art_alt": {n: META[n]["alt"] for n in NAMES},
    "focus": {n: META[n]["focus"] for n in NAMES},
    "fx": {n: META[n]["fx"] for n in NAMES if META[n].get("fx")},
    "glossary": GLOSS,
    "thumb_art": "c02_the_two_chosen_icons",
    "thumb_position": "50% 50%",
    "thumb_sub": "A TALE<br>OF THE OLD FAITH",
    "cover_bg": ["#0e1634", "#26305e"],
    "summary": "On New Year’s Eve, in a snowbound inn on the Volga steppe, a small red-haired man tells how his artel of Old Believer masons carried a beloved angel icon from job to job, saw it seized and sealed by officials, and risked everything to get it back. Leskov’s funniest and most tender tale of faith.",
    "site_description": "On the eve of St Basil, a blizzard fills a lonely inn with travellers. A small red-haired man, kneeling in a corner, offers to tell a great and holy history: how his artel of Old Believer stonemasons, building the great bridge over the Dnieper at Kiev, lived by the guidance of a wonder-working icon of an angel, and how the vanity of one man and the zeal of the authorities brought the icon under official seals. The artel plots to steal back its sealed angel with the help of a kindly English engineer, a gifted painter and a hermit in the forest. Told in Leskov’s unmistakable skaz, the voice of a devout, sly, warm-hearted peasant storyteller, this 1873 Christmas tale is part comedy, part adventure and part meditation on faith and on the unity of Russia’s divided churches. No English translation in the public domain exists, so this edition gives the whole text in a new English translation made for the library, with a glossary of icon-painting and Old Believer terms.",
    "tags": ["Leskov", "Nikolai Leskov", "The Sealed Angel", "reading edition", "Russian literature", "classic literature", "novella", "Christmas story", "Old Believers", "icons", "public domain", "English translation"],
    "hashtags": "#Leskov #classicliterature #russianliterature #TheSealedAngel #publicdomain #ChristmasStory",
    "episodes": EPISODES,
    "ru": {
        "title": "Запечатленный ангел",
        "author": "Николай Лесков",
        "names": dict(zip(K, RU)),
        "note": "Повесть 1873 года; издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU,
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "В канун Васильева вечера метель набивает одинокий постоялый двор на волжской степи. Маленький рыжеватый человечек, стоя в углу на коленях, берётся рассказать «целую большую историю»: как его артель старообрядцев-каменщиков, строившая большой мост через Днепр у Киева, жила под водительством чудотворной иконы ангела и как тщеславие одного человека и усердие начальства поставили икону под печать. Артель замышляет выкрасть своего запечатленного ангела с помощью доброго англичанина-инженера, искусного живописца и старца в лесу. Это рождественская повесть 1873 года, рассказанная неподражаемым лесковским сказом, голосом богомольного, лукавого и сердечного мужика: отчасти комедия, отчасти приключение, отчасти размышление о вере и о единении разделённой Руси.",
        "thumb_sub": "ПОВЕСТЬ<br>О СТАРОЙ ВЕРЕ",
        "hashtags": "#Лесков #русскаяклассика #ЗапечатленныйАнгел #общественноедостояние #рождественскийрассказ",
        "tags": ["Лесков", "Николай Лесков", "Запечатленный ангел", "русская классика", "повесть", "рождественский рассказ", "старообрядцы", "иконы", "читать онлайн"],
    },
}
used = {s["art"] for s in scenes}
assert used <= set(NAMES), used - set(NAMES)
assert set(B["art"].values()) <= set(NAMES) and {f["art"] for f in B["figures"]} <= set(NAMES) and {e["thumb_art"] for e in EPISODES} <= set(NAMES)
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(NAMES), "pictures drawn,", len(FIGS), "figures,", len(GLOSS), "glossary entries")
