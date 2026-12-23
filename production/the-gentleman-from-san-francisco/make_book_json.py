#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json (build_inputs.py)."""
import json
from make_art import PICTURES

K = ["I", "II", "III", "IV", "V", "VI"]
EN = ["The Atlantis", "Naples", "Capri", "The Second Gong", "Number Forty-Three", "The Way Home"]
RU = ["«Атлантида»", "Неаполь", "Капри", "Второй гонг", "Сорок третий номер", "Обратный путь"]
ART = ["01_atlantis", "09_prince", "15_capri", "20_mirrors", "27_garden", "28_dawn_road"]
FIGURES = [("I", 3, "04_decks", "Life aboard her flowed along most regularly", "Жизнь на нем протекала весьма размеренно"),
           ("II", 3, "11_balcony", "From the high-hung balcony, the view of Vesuvius", "Вид с высоко висящего балкона на Везувий"),
           ("III", 2, "16_piazza", "The little square, like a stage set in an opera", "Маленькая, точно оперная площадь"),
           ("V", 1, "24_lobby", "In a quarter of an hour everything had been set to rights", "Через четверть часа в отеле все пришло в порядок"),
           ("VI", 2, "31_pipers", "Two mountaineers from the Abruzzi were descending from Anacapri", "Спускались от Анакапри два абруццких горца"),
           ("VI", 3, "34_devil", "The Devil, from the rocks of Gibraltar, was watching the ship", "Дьявол, следивший со скал Гибралтара")]
ALT = {
    "01_atlantis": "A family in travelling clothes with their trunks on a quay, before a great liner with four red funnels",
    "03_route": "A map of the Mediterranean with a dotted route, postcards, tickets, a compass and a pen",
    "04_decks": "Passengers under rugs in cane chairs on the promenade deck, a grey-green ocean behind them",
    "05_ship_night": "A liner with all her windows lit, in a snowstorm on a black ocean",
    "06_dining": "A ship's dining saloon with chandeliers, an orchestra in red jackets and guests in evening dress",
    "07_stokehold": "Stokers shovelling coal into three roaring furnaces deep in the ship",
    "08_ballroom": "Couples dancing under chandeliers, one pair in the middle of the floor",
    "09_prince": "On deck off Naples: a small prince in a bowler hat, a girl in white, a beauty with a little dog, an elderly gentleman",
    "10_harbour": "Porters and boys with postcards crowding round a gentleman beside a motor car on the quay at Naples",
    "11_balcony": "The bay of Naples and Vesuvius seen from a hotel balcony in the morning",
    "12_church": "A dim church with a seven-branched candlestick, a painting of the Descent from the Cross and an old woman",
    "13_rain": "A Naples street in the rain: a cabman in a flapping cape, a horse with a plume, palms",
    "14_steamer": "A small steamer heeling over in a gale",
    "15_capri": "The black island of Capri at dusk with red lights at its foot and golden reflections in the water",
    "16_piazza": "A little square under an electric globe, women carrying trunks on their heads, a family of travellers",
    "17_host": "A young hotel proprietor with smooth black hair bowing low to his guests",
    "18_suite": "A red hotel apartment at night: a gentleman and a head waiter with a chain, trunks, a lamp",
    "19_luigi": "A plump servant in a red apron flying down a corridor, two chambermaids with pails",
    "20_mirrors": "An old man struggling with his collar stud, reflected in many mirrors",
    "21_stairs": "A gentleman in a dinner jacket coming down a red-carpeted staircase behind an old lady in grey",
    "22_reading": "A reading room with a green lamp, an empty leather chair, newspapers and a pince-nez on the floor, a grey-haired man standing",
    "23_uproar": "Guests in evening dress crowding towards an open door, an overturned chair",
    "24_lobby": "An empty hotel vestibule at night with a clock and a parrot in a gilded cage",
    "25_room43": "A small shabby room: a still shape under a blanket on an iron bed, a dim lamp, two women and a doctor",
    "27_garden": "An open window on a garden wall set with broken glass, a banana tree, blue stars and a cricket",
    "28_dawn_road": "A one-horse cab carrying a long wooden case down a winding white road at daybreak",
    "29_leaving": "A little steamer far below on the bright blue Bay of Naples",
    "30_market": "A sunny market square: an old boatman in a red beret with a clay pipe, a cook with two lobsters",
    "31_pipers": "Two pipers with bared heads before a white statue of the Madonna in a grotto above the sea",
    "33_hold": "A coffin in the dark hold of a ship, with dancers in a lighted hall far above",
    "34_devil": "A huge horned shape like a rock watching a lighted ship go into a blizzard",
    "35_wireless": "A captain dozing in his cabin; beyond the wall a telegraphist among blue electric sparks",
}
FOCUS = {
    "01_atlantis": [[.35, .72], [.68, .5], [.55, .3]], "03_route": [[.3, .35], [.62, .65], [.78, .3]], "04_decks": [[.22, .75], [.68, .75], [.85, .65]],
    "05_ship_night": [[.35, .55], [.65, .55], [.5, .8]], "06_dining": [[.5, .5], [.5, .78], [.8, .75]], "07_stokehold": [[.22, .68], [.78, .68], [.5, .55]],
    "08_ballroom": [[.5, .72], [.2, .65], [.8, .65]], "09_prince": [[.57, .68], [.25, .7], [.72, .35]], "10_harbour": [[.58, .72], [.2, .75], [.8, .72]],
    "11_balcony": [[.65, .35], [.2, .75], [.77, .72]], "12_church": [[.5, .45], [.25, .65], [.74, .75]], "13_rain": [[.45, .65], [.7, .75], [.15, .7]],
    "14_steamer": [[.48, .6], [.25, .4], [.7, .75]], "15_capri": [[.5, .58], [.2, .8], [.8, .8]], "16_piazza": [[.5, .6], [.18, .6], [.82, .6]],
    "17_host": [[.66, .65], [.2, .7], [.5, .35]], "18_suite": [[.47, .68], [.15, .65], [.82, .68]], "19_luigi": [[.5, .6], [.2, .72], [.8, .72]],
    "20_mirrors": [[.5, .4], [.18, .55], [.82, .55]], "21_stairs": [[.33, .4], [.62, .65], [.82, .35]], "22_reading": [[.68, .7], [.25, .65], [.85, .55]],
    "23_uproar": [[.5, .55], [.2, .72], [.8, .72]], "24_lobby": [[.78, .45], [.49, .28], [.25, .65]], "25_room43": [[.4, .72], [.8, .7], [.4, .25]],
    "27_garden": [[.4, .55], [.65, .22], [.73, .82]], "28_dawn_road": [[.45, .7], [.65, .75], [.75, .35]], "29_leaving": [[.48, .6], [.75, .2], [.2, .75]],
    "30_market": [[.4, .62], [.62, .72], [.15, .6]], "31_pipers": [[.45, .72], [.78, .45], [.22, .45]], "33_hold": [[.5, .75], [.5, .18], [.2, .7]],
    "34_devil": [[.18, .38], [.68, .68], [.5, .5]], "35_wireless": [[.2, .55], [.75, .35], [.82, .65]]}
FX = {"01_atlantis": "snow", "05_ship_night": "snow", "34_devil": "snow", "13_rain": "rain", "14_steamer": "rain",
      "07_stokehold": "flicker", "12_church": "flicker"}

SRC_EN = ("Russian text from ilibrary.ru, after I. A. Bunin, Poems, Stories, Novellas (Library of World Literature, Moscow, 1973): the author's late text, "
          "dated by him October 1915, without the epigraph of the first printing; a few evident misprints are corrected. "
          "The author does not divide the story: the six parts and their titles were made for this edition.")
SRC_RU = ("Текст по изданию: И. А. Бунин. Стихотворения. Рассказы. Повести. М., 1973 (Библиотека всемирной литературы), с сайта ilibrary.ru: "
          "поздняя авторская редакция, без эпиграфа первой публикации; исправлено несколько явных опечаток. Авторская дата: октябрь 1915 года. "
          "У автора рассказ не делится на части: шесть частей и их названия сделаны для этого издания.")

scenes = json.load(open("scenes.json"))
B = {
    "slug": "the-gentleman-from-san-francisco",
    "prefix": "The_Gentleman_from_San_Francisco",
    "lang": "en",
    "title": "The Gentleman from San Francisco",
    "author": "Ivan Bunin",
    "author_ru": "Иван Бунин",
    "year": 1915,
    "title_original": "Господин из Сан-Франциско",
    "publication_note": "written in October 1915; first published in the miscellany «Слово», 1915, No. 5",
    "source_note": SRC_EN,
    "translated_from": "the Russian original",
    "parts": K,
    "names": dict(zip(K, EN)),
    "art": dict(zip(K, ART)),
    "figures": [dict(zip(("part", "after", "art", "caption", "caption_ru"), f)) for f in FIGURES],
    "scenes": scenes,
    "art_alt": ALT,
    "focus": FOCUS,
    "fx": FX,
    "glossary": [
        ["Miserere", "“Have mercy”: Psalm 51, sung in Rome in Holy Week."],
        ["tramontana", "a cold north wind of the Mediterranean."],
        ["the Lloyd line", "here the shipping company that runs the liner."],
        ["Via!", "Italian: “Off with you!”"],
        ["living pictures", "shows in which half-dressed performers posed without moving."],
        ["Tiberius", "Roman emperor (reigned 14–37) who spent his last years on Capri."],
        ["Reuss XVII", "a prince of one of the small German states of Reuss."],
        ["Ha sonato, signore?", "Italian: “Did you ring, sir?”"],
        ["Già é morto", "Italian: “He is dead already.”"],
        ["Pronto, partenza", "Italian: “ready”, “departure”."],
        ["the Abruzzi", "mountains of central Italy, whose shepherd pipers played before Christmas."]],
    "thumb_art": "05_ship_night",
    "thumb_position": "50% 50%",
    "thumb_sub": "A STORY<br>FULL-CAST AUDIOBOOK",
    "cover_bg": ["#070a22", "#0a1028"],
    "summary": "A rich American who has worked all his life at last sets out to enjoy it: a winter voyage on a floating palace, Naples, Capri. Bunin's most famous story follows him to a dinner he never reaches.",
    "site_description": "A gentleman from San Francisco, whose name no one remembered, has worked without rest until the age of fifty-eight, and now means to begin living: two years of pleasure in the Old World, with his wife and daughter. The giant liner Atlantis, with its ballroom above and its furnaces below, carries them to Naples, and bad weather drives them on to Capri. There, while dressing for dinner, he is thinking of the tarantella. Written in 1915, in the second year of the war, this is Ivan Bunin's best-known story: a cold, splendid and exact picture of wealth, vanity and death. A story for adult readers.",
    "tags": ["Bunin", "Ivan Bunin", "The Gentleman from San Francisco", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "short story", "Nobel Prize", "public domain", "English audiobook"],
    "hashtags": "#Bunin #audiobook #classicliterature #russianliterature #publicdomain",
    "ru": {
        "title": "Господин из Сан-Франциско",
        "author": "Иван Бунин",
        "names": dict(zip(K, RU)),
        "note": "Рассказ 1915 года. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU + " Go away! Via! — «Прочь!»; Ha sonato, signore? — «Вы звонили, синьор?»; Yes, come in — «Да, входите»; Già é morto — «Уже умер»; Partenza — «Отправление».",
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия частей и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Господин из Сан-Франциско, имени которого никто не запомнил, до пятидесяти восьми лет работал не покладая рук и теперь решил начать жить: два года удовольствий в Старом Свете с женой и дочерью. Громадный пароход «Атлантида», с бальными залами наверху и топками внизу, везёт их в Неаполь, а дурная погода гонит дальше, на Капри. Там, одеваясь к обеду, он думает о тарантелле. Самый знаменитый рассказ Бунина, написанный в 1915 году, на второй год войны, — холодная, великолепная и точная картина богатства, тщеславия и смерти. Для взрослых читателей.",
        "thumb_sub": "РАССКАЗ<br>АУДИОКНИГА ПО РОЛЯМ",
        "hashtags": "#Бунин #аудиокнига #русскаяклассика #господинизсанфранциско #общественноедостояние",
        "tags": ["Бунин", "Иван Бунин", "Господин из Сан-Франциско", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "рассказ", "слушать книгу"],
    },
}
used = {s["art"] for s in scenes} | set(ART) | {f[2] for f in FIGURES}
assert used == set(PICTURES) == set(ALT) == set(FOCUS) and set(FX) <= used, (used ^ set(PICTURES), set(PICTURES) ^ set(FOCUS))
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures")
