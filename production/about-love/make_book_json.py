#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json (build_inputs.py)."""
import json
from make_art import PICTURES

K = ["I", "II", "III", "IV", "V"]
EN = ["Talk of Love", "Sofyino", "A Friend of the House", "Never Confessed", "The Compartment"]
RU = ["Разговор о любви", "Софьино", "Свой человек", "Без признаний", "В купе"]
ALT = {
    "01_breakfast": "Lunch at Sofyino on a rainy day: Burkin and Ivan Ivanych at the table with a samovar, the cook in his white cap in the doorway",
    "02_pelageya": "Pelageya in a red dress sitting by the window upstairs, hiding her face, while the drunken cook shakes his fist on the stair",
    "03_rain_talk": "Three men in armchairs by a tall window streaming with rain, Alyokhin beginning to speak",
    "04_fields": "Young Alyokhin in a work shirt behind the plough and a bay horse, the house with the green roof in the distance",
    "05_court": "The bench of the circuit court: Alyokhin in an armchair with a chain of office between two other men",
    "06_dinner": "A lamplit dinner table: Alyokhin, the young fair-haired Anna Alexeyevna and her husband",
    "07_coffee_piano": "Husband and wife playing a duet at an upright piano by candlelight while the guest listens",
    "08_theatre": "The governor's box at the theatre: Anna Alexeyevna in blue beside the governor's wife, Alyokhin next to her",
    "09_fireside_tea": "Tea by the fire at night, the young mother looking through the door at her sleeping little girl",
    "10_hall_parcels": "Alyokhin in the hall with his arms full of parcels, Anna Alexeyevna just come in from out of doors, a child running up",
    "11_window_whisper": "Husband and wife whispering together at the window while Alyokhin sits over his bills",
    "12_barn_night": "Alyokhin lying awake in a sledge in the barn, and through the open door the pale figure of a woman in the moonlit night",
    "13_silence": "Two people sitting silent on either side of a lamp in the evening",
    "14_theatre_walk": "Alyokhin and Anna Alexeyevna walking home from the theatre under the street lamps",
    "15_dacha": "A carriage driving away in autumn from a summer villa with a green roof, those in it looking back",
    "16_compartment": "The farewell in a railway compartment: the two embracing, the forgotten basket on the rack, the platform behind the window",
    "17_train": "A train going away into the evening sky and a lonely man walking home along a field road",
    "18_balcony": "Ivan Ivanych and Burkin on the balcony after the rain, the garden and the shining reach of the river below",
}
FOCUS = {
    "01_breakfast": [[0.5, 0.45], [0.23, 0.65], [0.8, 0.65]], "02_pelageya": [[0.34, 0.58], [0.76, 0.5], [0.52, 0.55]],
    "03_rain_talk": [[0.82, 0.55], [0.28, 0.62], [0.5, 0.4]], "04_fields": [[0.26, 0.6], [0.67, 0.65], [0.2, 0.42]],
    "05_court": [[0.5, 0.5], [0.33, 0.55], [0.68, 0.55]], "06_dinner": [[0.52, 0.52], [0.23, 0.62], [0.82, 0.62]],
    "07_coffee_piano": [[0.6, 0.62], [0.14, 0.62], [0.77, 0.42]], "08_theatre": [[0.5, 0.52], [0.66, 0.55], [0.34, 0.55]],
    "09_fireside_tea": [[0.4, 0.6], [0.86, 0.52], [0.2, 0.6]], "10_hall_parcels": [[0.42, 0.55], [0.65, 0.5], [0.18, 0.7]],
    "11_window_whisper": [[0.3, 0.52], [0.77, 0.62], [0.55, 0.65]], "12_barn_night": [[0.28, 0.72], [0.71, 0.5], [0.82, 0.28]],
    "13_silence": [[0.34, 0.62], [0.69, 0.62], [0.5, 0.65]], "14_theatre_walk": [[0.5, 0.6], [0.2, 0.55], [0.78, 0.5]],
    "15_dacha": [[0.37, 0.7], [0.74, 0.45], [0.18, 0.7]], "16_compartment": [[0.5, 0.4], [0.14, 0.28], [0.58, 0.6]],
    "17_train": [[0.65, 0.62], [0.3, 0.6], [0.45, 0.35]], "18_balcony": [[0.5, 0.58], [0.76, 0.62], [0.25, 0.4]],
}
FX = {"06_dinner": "flicker", "09_fireside_tea": "flicker", "12_barn_night": "flicker", "13_silence": "flicker", "15_dacha": "leaves"}

SRC_EN = ("Russian text from ru.wikisource.org and ilibrary.ru (after the Complete Works in 30 volumes, vol. 10); the two copies agree word for word. "
          "The author does not divide the story: the five parts and their titles were made for this edition.")
SRC_RU = ("Текст из русской Викитеки и с сайта ilibrary.ru (по Полному собранию сочинений в 30 томах, т. 10); обе копии совпадают слово в слово. "
          "У автора рассказ не делится на части: пять частей и их названия сделаны для этого издания.")

scenes = json.load(open("scenes.json"))
B = {
    "slug": "about-love",
    "prefix": "About_Love",
    "lang": "en",
    "title": "About Love",
    "author": "Anton Chekhov",
    "author_ru": "Антон Чехов",
    "year": 1898,
    "title_original": "О любви",
    "publication_note": "first published in «Русская мысль», 1898, no. 8; the third story of the “little trilogy”, after «Человек в футляре» and «Крыжовник»",
    "source_note": SRC_EN,
    "translated_from": "the Russian original",
    "parts": K,
    "names": dict(zip(K, EN)),
    "art": {"I": "01_breakfast", "II": "04_fields", "III": "06_dinner", "IV": "12_barn_night", "V": "16_compartment"},
    "figures": [
        {"part": "III", "after": 7, "art": "08_theatre", "caption": "In the governor's box", "caption_ru": "В губернаторской ложе"},
        {"part": "III", "after": 19, "art": "10_hall_parcels", "caption": "He took all her parcels", "caption_ru": "Он брал от неё все покупки"},
        {"part": "IV", "after": 4, "art": "14_theatre_walk", "caption": "From the theatre, on foot", "caption_ru": "Из театра пешком"},
        {"part": "V", "after": 2, "art": "18_balcony", "caption": "After the rain", "caption_ru": "После дождя"},
    ],
    "scenes": scenes,
    "art_alt": ALT,
    "focus": FOCUS,
    "fx": FX,
    "glossary": [
        ["the little trilogy", "three stories of 1898 with the same narrators: The Man in a Case, Gooseberries and About Love."],
        ["Ivan Ivanych, Burkin", "a veterinary surgeon and a schoolmaster, out shooting; the rain has kept them at Alyokhin's house."],
        ["“a great mystery”", "Saint Paul on marriage (Ephesians 5:32), read in the Orthodox wedding service."],
        ["serfs", "serfdom was abolished in 1861; hired labour, says Alyokhin, is almost the same thing."],
        ["Messenger of Europe", "a solid liberal monthly published in St Petersburg."],
        ["justice of the peace", "an honorary, unpaid magistrate, elected from among the local landowners."],
        ["circuit court", "the court for the more serious cases of a district; it sat in the town."],
        ["summer villa", "a dacha, a house in the country for the warm months."],
        ["squirrel in a wheel", "a Russian saying for someone who is busy all day and gets nowhere."],
        ["third bell", "at Russian stations three bells announced a departure; at the third the train left."]],
    "thumb_art": "16_compartment",
    "thumb_position": "52% 50%",
    "thumb_sub": "A STORY<br>FULL-CAST AUDIOBOOK",
    "cover_bg": ["#141a34", "#120a10"],
    "summary": "On a rainy day at a country house, the landowner Alyokhin tells his two guests how for years he loved a married woman, how she loved him, and how neither of them spoke of it until she was leaving.",
    "site_description": "Rain keeps two sportsmen, Ivan Ivanych and Burkin, at the house of the landowner Alyokhin. Over lunch the talk turns to a beautiful servant who loves a drunken cook, and from there to love itself, about which, says their host, nothing certain has ever been said. Then he tells them his own story: the young wife of a kind, dull judge, years of visits, theatre evenings and silences, and all the sensible reasons for never saying a word. Chekhov's story of 1898 closes the “little trilogy” begun with The Man in a Case and Gooseberries.",
    "tags": ["Chekhov", "Anton Chekhov", "About Love", "little trilogy", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "short story", "love story", "public domain", "English audiobook"],
    "hashtags": "#Chekhov #audiobook #classicliterature #russianliterature #publicdomain",
    "ru": {
        "title": "О любви",
        "author": "Антон Чехов",
        "names": dict(zip(K, RU)),
        "note": "Рассказ 1898 года, третий в «маленькой трилогии». Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU,
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия частей и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Дождь задерживает двух охотников, Ивана Иваныча и Буркина, в доме помещика Алехина. За завтраком разговор заходит о красивой Пелагее, влюблённой в пьяницу повара, а потом и о самой любви, о которой, по словам хозяина, до сих пор не сказано ничего бесспорного. И он рассказывает свою историю: молодая жена доброго и скучного судейского, годы визитов, вечера в театре, долгое молчание и множество разумных причин не говорить ни слова. Рассказ 1898 года завершает «маленькую трилогию», начатую «Человеком в футляре» и «Крыжовником».",
        "thumb_sub": "РАССКАЗ<br>АУДИОКНИГА ПО РОЛЯМ",
        "hashtags": "#Чехов #аудиокнига #русскаяклассика #олюбви #общественноедостояние",
        "tags": ["Чехов", "Антон Чехов", "О любви", "маленькая трилогия", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "рассказ", "слушать книгу"],
    },
}
used = {s["art"] for s in scenes}
assert used == set(PICTURES) == set(ALT) == set(FOCUS) and set(B["art"].values()) <= used and set(FX) <= used and {f["art"] for f in B["figures"]} <= used, (used ^ set(PICTURES))
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures")
