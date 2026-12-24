#!/usr/bin/env python3
"""Writes book.json. Run in this folder."""
import json
R = "I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI XVII XVIII XIX XX".split()
EN = ["The House on the Descent", "Talberg Departs", "A Night on Two Floors", "The City", "The Third Force", "The Mortar Division", "Flight from the Palace",
      "The Advance", "Bolbotun", "Nai-Turs", "The Crossroads", "The Wounded Man", "Malo-Provalnaya", "Lariosik", "Visitors", "Saint Sophia",
      "Nikolka’s Errand", "Elena’s Prayer", "Forty-Seven Days", "The Midnight Cross"]
RU = ["Дом на спуске", "Отъезд Тальберга", "Ночь на двух этажах", "Город", "Третья сила", "Мортирный дивизион", "Бегство из дворца",
      "Наступление", "Болботун", "Най-Турс", "Перекресток", "Раненый", "Мало-Провальная", "Лариосик", "Гости", "У Святой Софии",
      "Долг Николки", "Молитва Елены", "Сорок семь дней", "Полночный крест"]
ART = {"I": "01_stove", "II": "02_departure", "IV": "03_city", "VI": "04_school", "VII": "05_hill", "VIII": "06_column", "XI": "07_crossroads",
       "XIII": "08_garden", "XVI": "09_sophia", "XVIII": "10_icon", "XX": "11_train"}
ALT = {"01_stove": "The Turbins’ dining room: the tiled stove, the wall clock, the lamp on the table and snow outside the window",
       "02_departure": "A night train drawing out of a snowy station while a woman stands alone on the platform",
       "03_city": "The City on its snowy hills above the Dnieper, with golden domes and Saint Vladimir holding the lit cross",
       "04_school": "Cadets with rifles drawn up in the snow before the long yellow building of the Alexander High School",
       "05_hill": "Vladimir’s Hill at night: the lit cross, bare trees and a bench under snow",
       "06_column": "A column of horsemen with a blue banner moving through a snowfield past a forest",
       "07_crossroads": "A lone cadet at an empty snowy crossroads, torn-off shoulder straps lying on the ground",
       "08_garden": "A small house with one lit window in a snowbound garden on a moonlit night",
       "09_sophia": "The crowd on the square before Saint Sophia, with blue and yellow banners round the horseman’s monument",
       "10_icon": "Elena on her knees before the icon and its little lamp",
       "11_train": "An armoured train and its sentry under the red star Mars and the midnight cross"}
FOCUS = {"01_stove": [[.75, .5], [.4, .7], [.2, .35]], "02_departure": [[.76, .75], [.5, .5], [.15, .45]], "03_city": [[.76, .25], [.2, .45], [.5, .65]],
         "04_school": [[.5, .5], [.2, .8], [.75, .8]], "05_hill": [[.7, .3], [.3, .85], [.85, .75]], "06_column": [[.75, .65], [.5, .65], [.2, .6]],
         "07_crossroads": [[.5, .75], [.15, .4], [.85, .4]], "08_garden": [[.55, .65], [.85, .2], [.2, .7]], "09_sophia": [[.5, .6], [.22, .4], [.75, .4]],
         "10_icon": [[.65, .45], [.52, .75], [.17, .4]], "11_train": [[.3, .75], [.8, .35], [.18, .18]]}
GLOSSARY = [
    ["the City", "Kiev, which the author never names."],
    ["Hetman", "Pavlo Skoropadsky, head of the Ukrainian State set up in 1918 under German occupation."],
    ["Petlyura", "Simon Petlyura, leader of the Ukrainian army that took Kiev in December 1918."],
    ["junkers, cadets", "pupils of the military colleges, training to be officers."],
    ["The Shipwright of Saardam", "a children’s story about Peter the Great working in a Dutch shipyard."],
    ["haidamaks, kurens", "names taken from Cossack history for Petlyura’s troops and their battalions."],
    ["Warta", "the Hetman’s state guard, or police."],
    ["sotnik", "a Cossack officer, commander of a company or squadron."],
    ["karbovanets", "the Ukrainian paper money of 1917–1920."],
    ["arshin, sazhen, verst", "Russian measures: 71 centimetres, 2.1 metres, 1.07 kilometres."],
    ["vint", "a Russian card game like whist."],
    ["Yid", "used here where the Russian has an abusive word for a Jew."]]
NOTE_EN = ("Russian text: chapters 1–11 after the Paris edition of 1927 (Concorde), chapters 12–20 after the Pravda edition of 1989. "
           "English translation made with AI (Claude) for this edition, complete, paragraph for paragraph. The author numbered the chapters "
           "but did not name them; the names are given for this edition.")
NOTE_RU = ("Текст: главы 1–11 по изданию «Дни Турбиных (Белая гвардия)», Париж, Concorde, 1927; главы 12–20 по изданию: "
           "М. А. Булгаков. Белая гвардия. Жизнь господина де Мольера. Рассказы. М.: Правда, 1989. Названия глав даны для этого издания.")
B = {"slug": "the-white-guard", "prefix": "The_White_Guard", "lang": "en", "title": "The White Guard", "author": "Mikhail Bulgakov",
     "author_ru": "Михаил Булгаков", "year": 1925, "title_original": "Белая гвардия",
     "publication_note": "first part in the magazine Rossiya, Moscow, 1925, nos. 4 and 5; complete in two volumes, Paris, 1927 and 1929",
     "source_note": NOTE_EN, "translated_from": "the Russian original; translation made with AI (Claude) for this edition",
     "translation_credit": "English translation made with AI (Claude)",
     "parts": R, "names": dict(zip(R, EN)), "art": ART, "art_alt": ALT, "focus": FOCUS,
     "divisions": {"I": ["Part One", "Часть первая"], "VIII": ["Part Two", "Часть вторая"], "XII": ["Part Three", "Часть третья"]},
     "toc_num_mm": 14, "glossary": GLOSSARY, "cover_bg": ["#070b1d", "#c4c9d6"], "thumb_art": "03_city", "thumb_position": "center",
     "summary": "Kiev in the winter of 1918–19: the three Turbins, their friends and their warm flat with the tiled stove, while the Hetman flees, "
                "Petlyura’s army enters the City and the Red Army approaches.",
     "site_description": "Mikhail Bulgakov’s first novel: the Turbin family and the fall of Kiev in the winter of 1918–19. The complete text, "
                         "translated with AI (Claude), and the Russian original.",
     "tags": ["Mikhail Bulgakov", "The White Guard", "Russian literature", "Kyiv", "civil war novel", "classic"],
     "hashtags": ["#Bulgakov", "#TheWhiteGuard", "#RussianLiterature"],
     "ru": {"title": "Белая гвардия", "author": "Михаил Булгаков", "names": dict(zip(R, RU)),
            "note": "Роман о семье Турбиных и о Городе зимой 1918–1919 года.", "source_note": NOTE_RU, "contents": "Содержание", "back": "О тексте",
            "small": "Роман печатался в журнале «Россия» в 1925 году (первая часть) и вышел полностью в Париже в 1927 и 1929 годах.",
            "description": "Первый роман Михаила Булгакова: семья Турбиных и Киев зимой 1918–1919 года. Полный текст.",
            "thumb_sub": "Роман", "hashtags": ["#Булгаков", "#БелаяГвардия", "#классика"], "tags": ["Булгаков", "Белая гвардия", "аудиокнига", "классика"]}}
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
