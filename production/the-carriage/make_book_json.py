#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json (build_inputs.py)."""
import json
from make_art import PICTURES

K = ["I", "II", "III"]
EN = ["The Regiment Comes to Town", "Agrafena Ivanovna", "Visitors"]
RU = ["Полк в городке", "Аграфена Ивановна", "Гости"]
ART = ["01_town", "08_porch", "15_garden"]
ALT = {
    "01_town": "A sleepy southern town: low white houses with reed roofs, pigs in a puddle, a cockerel and a landowner driving a cart of flour sacks",
    "02_market": "The market square: the tailor's house standing corner first, an unfinished stone building, a grey plank fence, a little shop and two shopmen at a ring game",
    "03_moustaches": "The town with the regiment in it: soldiers' caps on the wattle fence, officers with plumes and a great many moustaches",
    "04_general_yard": "The general's courtyard packed with carriages and droshkies, a cook with two knives at the kitchen door",
    "05_chertokutsky": "Chertokutsky in a wine-red tailcoat and spurs, hands on hips, with a tame monkey, a French butler and a gilded lock",
    "06_fair": "A country fair with striped stalls, families, an astonishing old coach, and Chertokutsky making an officer's acquaintance",
    "07_dinner": "The general's dinner: officers behind a long table with a sturgeon, a roast bird, ice and many bottles, the windows wide open",
    "08_porch": "On the porch the general vanishes in pipe smoke among his officers and Chertokutsky",
    "09_mare": "The bay mare rearing before the porch, a soldier with enormous black moustaches hoisted by the bridle",
    "10_boast": "Chertokutsky describes his carriage: in a cloud it rocks like a cradle with the general inside and a nurse beside it",
    "11_roomy": "The roomy carriage of Chertokutsky's boasting, with rows of bottles, bales of tobacco, six uniforms, two very long pipe stems and a whole ox",
    "12_whist": "Whist by candlelight, cards and punch on the green table",
    "13_sofas": "On the sofas an officer tells of his adventures, while a very fat landowner smiles and Chertokutsky raises a glass",
    "14_night": "Under the moon Chertokutsky nods asleep in his carriage on the way home, two burrs in his moustache",
    "15_garden": "The young wife in a white dress on a garden bench among flowers, a cloud of dust far off on the road",
    "16_procession": "A procession on the high road: carriages, the regimental droshky, a travelling coach full of officers and three riders",
    "17_wake": "The wife throws up her hands beside the bed where her husband sleeps with burrs in his moustache",
    "18_shed": "In the coach house Chertokutsky in a striped dressing gown leaps into the carriage",
    "19_arrival": "The general and the officers before the house, a footman on the porch spreading his arms",
    "20_inspection": "The officers look round the closed carriage in the coach house",
    "21_discovery": "The carriage opened: Chertokutsky doubled up inside in his dressing gown, and the astonished officers",
}
FOCUS = {"01_town": [[0.35, 0.82], [0.78, 0.78], [0.45, 0.55]], "02_market": [[0.38, 0.8], [0.72, 0.75], [0.2, 0.4]],
         "03_moustaches": [[0.62, 0.68], [0.17, 0.78], [0.85, 0.72]], "05_chertokutsky": [[0.46, 0.4], [0.18, 0.6], [0.8, 0.5]],
         "09_mare": [[0.48, 0.4], [0.8, 0.55], [0.18, 0.5]], "10_boast": [[0.5, 0.32], [0.2, 0.7], [0.83, 0.65]],
         "13_sofas": [[0.65, 0.65], [0.22, 0.55], [0.88, 0.6]], "14_night": [[0.45, 0.6], [0.75, 0.7], [0.82, 0.2]],
         "17_wake": [[0.2, 0.62], [0.36, 0.5], [0.82, 0.3]], "21_discovery": [[0.48, 0.4], [0.17, 0.65], [0.84, 0.65]]}
FX = {a: "flicker" for a in ("12_whist", "13_sofas")}

# a few inline pictures in the reading editions (part I is one paragraph, so its one extra picture closes it)
FIGURES = [("I", 1, "07_dinner", "The dinner was extraordinary", "Обед был чрезвычайный"),
           ("II", 8, "09_mare", "Agrafena Ivanovna", "Аграфена Ивановна"),
           ("II", 25, "11_roomy", "“And how roomy she is!”", "«А уж укладиста как!»"),
           ("II", 39, "12_whist", "Whist and punch", "Вист и пунш"),
           ("III", 16, "18_shed", "“Now this will be better”", "«А вот это будет лучше»"),
           ("III", 46, "21_discovery", "“Ah, so you're here!..”", "«А, вы здесь!..»")]

SRC_EN = ("Russian text from ilibrary.ru (after the Collected Works in nine volumes, Moscow, 1994, vol. 3), compared with ru.wikisource.org; "
          "two evident misprints are corrected. The author does not divide the story: the three parts and their titles were made for this edition.")
SRC_RU = ("Текст с ilibrary.ru (по Собранию сочинений в 9 томах, М., 1994, т. 3), сверен с русской Викитекой; исправлены две явные опечатки. "
          "У автора повесть не делится на части: три части и их названия сделаны для этого издания.")

scenes = json.load(open("scenes.json"))
B = {
    "slug": "the-carriage",
    "prefix": "The_Carriage",
    "lang": "en",
    "title": "The Carriage",
    "author": "Nikolai Gogol",
    "author_ru": "Николай Гоголь",
    "year": 1836,
    "title_original": "Коляска",
    "publication_note": "written in 1835; first published in «Современник», 1836, vol. 1",
    "source_note": SRC_EN,
    "translated_from": "the Russian original",
    "parts": K,
    "names": dict(zip(K, EN)),
    "art": dict(zip(K, ART)),
    "scenes": scenes,
    "figures": [{"part": p, "after": n, "art": a, "caption": c, "caption_ru": r} for p, n, a, c, r in FIGURES],
    "art_alt": ALT,
    "focus": FOCUS,
    "fx": FX,
    "glossary": [
        ["carriage", "the Russian «коляска»: a light open carriage with a folding hood and a leather apron to cover the seats."],
        ["droshky", "a light, low, open vehicle."],
        ["britzka, tarantass", "kinds of travelling carts and carriages."],
        ["bonvoyage", "a large travelling carriage."],
        ["souls", "male serfs, by whose number a landowner's wealth was counted; they could be mortgaged."],
        ["marshal", "the marshal of the nobility, elected head of the gentry of a district."],
        ["mayor", "in the Russian «городничий», the official who governed a district town."],
        ["pood", "about 16 kilograms."],
        ["spike-and-ring", "«свайка», a game: a heavy spike is thrown so that it sticks inside a ring."],
        ["bank, whist", "card games; a rubber is a set of games of whist."],
        ["field officers", "majors and colonels."],
        ["Pulpultik, Monmunya", "the couple's nonsense pet names for each other."],
    ],
    "thumb_art": "21_discovery",
    "thumb_position": "34% 50%",
    "thumb_sub": "A COMIC STORY<br>FULL-CAST AUDIOBOOK",
    "cover_bg": ["#16264a", "#5a3c20"],
    "summary": "A cavalry regiment has livened up the sleepy town of B. At the general's dinner the landowner Chertokutsky boasts of his remarkable Viennese carriage and invites all the officers to come and see it the next day. Then he plays whist, drinks punch, and goes home at three in the morning.",
    "site_description": "The little town of B. was frightfully dull until a cavalry regiment came to stay. At the brigadier general's grand dinner the landowner Pythagoras Pythagorovich Chertokutsky, a great lover of officers, boasts of an extraordinary Viennese carriage and invites the whole company to dine with him and see it. Then come whist, punch and a very late night. Gogol's comic story of 1836 is short, quick and perfectly built, with one of the most famous endings in his work.",
    "tags": ["Gogol", "Nikolai Gogol", "The Carriage", "The Calash", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "comedy", "short story", "public domain", "English audiobook"],
    "hashtags": "#Gogol #audiobook #classicliterature #russianliterature #publicdomain",
    "ru": {
        "title": "Коляска",
        "author": "Николай Гоголь",
        "names": dict(zip(K, RU)),
        "note": "Повесть 1836 года. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU,
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия частей и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "В городке Б. было страх скучно, пока в нём не встал кавалерийский полк. На большом обеде у бригадного генерала помещик Пифагор Пифагорович Чертокуцкий, большой любитель господ офицеров, расхваливает свою необыкновенную венскую коляску и зовёт всё общество назавтра к себе: отобедать и посмотреть. Потом был вист, был пунш и было очень позднее возвращение домой. Комическая повесть Гоголя 1836 года — короткая, стремительная и безупречно построенная, с одной из самых знаменитых развязок у него.",
        "thumb_sub": "ПОВЕСТЬ<br>АУДИОКНИГА ПО РОЛЯМ",
        "hashtags": "#Гоголь #аудиокнига #русскаяклассика #коляска #общественноедостояние",
        "tags": ["Гоголь", "Николай Гоголь", "Коляска", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "повесть", "юмор", "слушать книгу"],
    },
}
used = {s["art"] for s in scenes}
assert used == set(PICTURES) == set(ALT) and set(ART) <= used and set(FX) <= used and set(FOCUS) <= used, (used ^ set(PICTURES))
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures")
