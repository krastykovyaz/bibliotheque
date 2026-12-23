#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json (build_inputs.py)."""
import json

K = ["I", "II", "III"]
EN = ["Something in the Bread", "The Major and His Nose", "Back in Its Place"]
RU = ["Находка в хлебе", "Майор и его нос", "На своем месте"]
ART = ["02_nose_in_loaf", "09_nose_carriage", "31_nose_is_back"]
ALT = {
    "01_hot_bread": "A kitchen in the morning: the barber's wife takes hot loaves from the stove while her husband dozes in bed",
    "02_nose_in_loaf": "The barber stares in astonishment at a loaf cut in two, with a neat little nose lying in it",
    "03_wife_scolds": "The barber's wife, rolling pin raised, scolds her shrinking husband",
    "05_on_the_bridge": "The barber drops a small bundle from a bridge over the Neva while a police officer watches from the far end",
    "09_nose_carriage": "A nose in a gold-embroidered uniform and plumed hat steps from his carriage; behind him a major without a nose stares in horror",
    "11_talk_with_nose": "Under the cathedral columns the noseless major humbly addresses the Nose, who frowns down at him",
    "15c_poodle_treasurer": "A black poodle in spectacles sits beside a cash box and heaps of coins",
    "16_flat_as_pancake": "A clerk with a magnifying glass inspects the perfectly smooth middle of the major's face",
    "19_ivan_ceiling": "The servant lies on a leather sofa spitting at one spot on the ceiling as his master comes in",
    "23_stagecoach": "A police officer in spectacles stops the Nose, travelling bag in hand, beside the stagecoach",
    "25_will_not_stick": "The major before a mirror as his nose drops onto the table",
    "29_crowd_junker": "A crowd on tiptoe before a shop window that holds only a jersey and a picture",
    "30_tauride_garden": "The Nose takes a dignified stroll in a park while students and a lady with children look on",
    "31_nose_is_back": "The major, his nose back on his face, dances barefoot in the morning sun",
    "32_barber_shaves": "The barber, razor in hand, shaves the lathered major without daring to touch his nose",
    "33_chocolate": "The major, nose and all, takes a grand pinch of snuff in front of two ladies on a sunny street"}
FIG = [("I", 10, "03_wife_scolds", "“Where have you been cutting off noses, you brute?”", "«Где это ты, зверь, отрезал нос?»"),
       ("I", 17, "05_on_the_bridge", "Stealthily he flung away the rag with the nose in it.", "И швырнул потихоньку тряпку с носом."),
       ("II", 17, "11_talk_with_nose", "“Why, you are my very own nose!”", "«Ведь вы мой собственный нос!»"),
       ("II", 59, "15c_poodle_treasurer", "The poodle in question was a treasurer.", "Пудель-то этот был казначей."),
       ("II", 67, "16_flat_as_pancake", "“Like a freshly baked pancake.”", "«Как будто бы только что выпеченный блин»."),
       ("II", 81, "19_ivan_ceiling", "Ivan, lying on his back and spitting at the ceiling.", "Иван, лежа на спине, плевал в потолок."),
       ("II", 96, "23_stagecoach", "“He was just getting into the stagecoach, meaning to leave for Riga.”", "«Он уже садился в дилижанс и хотел уехать в Ригу»."),
       ("II", 111, "25_will_not_stick", "“Come! come on now! get on there, you fool!”", "«Ну! ну же! полезай, дурак!»"),
       ("II", 128, "29_crowd_junker", "Outside Junker's there arose such a crowd and crush.", "Возле Юнкера такая сделалась толпа и давка."),
       ("III", 12, "32_barber_shaves", "Without holding on by the smelling part of the body.", "Без придержки за нюхательную часть тела.")]
FLICKER = ["10_kazan_cathedral", "20_armchair_lament", "21_scheming", "22_officer_returns", "24_nose_in_paper", "27_letter", "34_author_wonders"]
FOCUS = {"02_nose_in_loaf": [[0.56, 0.65], [0.4, 0.3], [0.74, 0.68], [0.36, 0.7]],
         "09_nose_carriage": [[0.56, 0.55], [0.3, 0.65], [0.85, 0.6], [0.56, 0.38]],
         "15c_poodle_treasurer": [[0.63, 0.4], [0.2, 0.55], [0.55, 0.5], [0.9, 0.7]],
         "16_flat_as_pancake": [[0.65, 0.55], [0.4, 0.45], [0.3, 0.55]]}
scenes = json.load(open("scenes.json"))

B = {
    "slug": "the-nose",
    "prefix": "The_Nose",
    "lang": "en",
    "title": "The Nose",
    "author": "Nikolai Gogol",
    "author_ru": "Николай Гоголь",
    "year": 1836,
    "title_original": "Нос",
    "publication_note": "written between 1832 and 1836, first published in Pushkin's journal «Современник» (The Contemporary), 1836",
    "source_note": "Russian text from ru.wikisource.org, checked against ilibrary.ru. The three parts are Gogol's; their titles belong to this edition.",
    "translated_from": "the Russian original",
    "parts": K,
    "names": dict(zip(K, EN)),
    "art": dict(zip(K, ART)),
    "figures": [{"part": p, "after": n, "art": a, "caption": c, "caption_ru": r} for p, n, a, c, r in FIG],
    "scenes": scenes,
    "art_alt": ALT,
    "focus": FOCUS,
    "fx": {a: "flicker" for a in FLICKER},
    "glossary": [
        ["Also Lets Blood", "barbers of the time also bled patients and said so on their signs."],
        ["collegiate assessor", "a civil servant of the eighth of the fourteen ranks; in the army it matched a major."],
        ["Caucasian assessor", "one who got the rank by serving in the Caucasus, without the examination otherwise required."],
        ["state councillor", "the fifth rank: three whole steps above Kovalyov."],
        ["executive officer", "the official in charge of order and housekeeping in a government office."],
        ["boston", "a card game."],
        ["red and blue notes", "banknotes of ten and five roubles."],
        ["Board of Public Order", "the city's police administration."],
        ["house serf", "a bonded servant, who could be hired out, advertised or reported as a runaway."],
        ["Northern Bee", "a popular Petersburg newspaper."],
        ["Berezinsky, rappee", "a cheap Russian snuff and a fine French one."],
        ["eyebrow and eye", "a Russian saying for a remark that hits home."],
        ["Nosov", "nos is Russian for nose, so the clerk hears a surname."],
        ["out of joint", "in the Russian, “to leave someone with a nose” means to refuse or to fool them."],
        ["magnetism", "mesmerism, then in fashion."],
        ["dancing chairs", "a real Petersburg rumour of the winter of 1833."],
        ["Junker's", "a fashionable shop on Nevsky Prospect."],
        ["Khozrev-Mirza", "a Persian prince who stayed in Petersburg in 1829."],
        ["trepak", "a lively Russian dance."]],
    "thumb_art": "09_nose_carriage",
    "thumb_position": "90% 50%",
    "thumb_sub": "A TALE<br>FULL-CAST AUDIOBOOK",
    "cover_bg": ["#1f2c58", "#4a3844"],
    "summary": "One March morning a Petersburg barber finds a nose in his breakfast loaf, and Collegiate Assessor Kovalyov finds a smooth spot where his own used to be. Soon he meets it in the street, in a gold-embroidered uniform, outranking him.",
    "site_description": "On the twenty-fifth of March an extraordinarily strange thing happened in Petersburg. The barber Ivan Yakovlevich cut open a hot loaf and found a nose in it. Across town Major Kovalyov woke to a perfectly smooth place in the middle of his face, and then saw his nose stepping out of a carriage, dressed as a state councillor and far too important to talk to him. The police, the newspaper office and the doctor are no help at all. Gogol's wonderfully deadpan comedy of 1836, complete, in a new English translation with original illustrations.",
    "tags": ["Gogol", "Nikolai Gogol", "The Nose", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "public domain", "English audiobook", "Petersburg Tales"],
    "hashtags": "#Gogol #audiobook #classicliterature #russianliterature #publicdomain",
    "ru": {
        "title": "Нос",
        "author": "Николай Гоголь",
        "names": dict(zip(K, RU)),
        "note": "Повесть, напечатанная в 1836 году в «Современнике». Издание для чтения с оригинальными иллюстрациями.",
        "source_note": "Текст с ru.wikisource.org, сверен с ilibrary.ru. Деление на три части принадлежит Гоголю; названия частей даны в этом издании.",
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия частей и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Марта 25 числа в Петербурге случилось необыкновенно странное происшествие. Цирюльник Иван Яковлевич разрезал горячий хлеб и нашел в нем нос. А коллежский асессор Ковалев, проснувшись, увидел на месте своего носа совершенно гладкое место, а потом встретил собственный нос на улице: в шитом золотом мундире, в чине статского советника. Ни полиция, ни газетная экспедиция, ни доктор помочь не могут. Самая невозмутимо смешная из петербургских повестей Гоголя, полный текст.",
        "thumb_sub": "ПОВЕСТЬ<br>АУДИОКНИГА ПО РОЛЯМ",
        "hashtags": "#Гоголь #аудиокнига #русскаяклассика #нос #общественноедостояние",
        "tags": ["Гоголь", "Николай Гоголь", "Нос", "повесть Нос", "майор Ковалев", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "Петербургские повести", "слушать книгу"],
    },
}
used = {s["art"] for s in scenes}
assert used >= set(ART) and set(ALT) <= used and all(f[2] in ALT for f in FIG), (set(ART) - used, set(ALT) - used)
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes")
