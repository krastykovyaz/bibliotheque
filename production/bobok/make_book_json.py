#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json (build_inputs.py)."""
import json

K = ["I", "II", "III", "IV"]
EN = ["A Man of Letters", "At the Cemetery", "Ashamed of Nothing", "A Matter of Conscience"]
RU = ["Литератор", "На кладбище", "Ничего не стыдиться", "Дело совести"]
ART = {"I": "06_bobok_whisper", "II": "07_funeral", "III": "15_all_awake"}      # IV is a short coda: it follows III on the same page
ALT = {
    "01_diary_desk": "A shabby man of letters at his desk by candlelight, with a bottle and scattered sheets",
    "02_portrait": "Visitors at an exhibition before a gilt-framed portrait of a man with two warts on his forehead",
    "03_editors": "A writer offers his pages to a grey editor behind a pile of manuscripts and an empty salt cellar",
    "04_hack_work": "A hack writer's table: little books, a red tea tin, stamped letters, a fan and a bust of Voltaire",
    "05_madhouse": "Respectable people in top hats stand in front of the railings of a yellow madhouse",
    "06_bobok_whisper": "A man holds his ear at night while little glowing beans float about the room",
    "07_funeral": "An October funeral: a coffin carried past a church among crosses and falling leaves",
    "08_graves_water": "Open graves filled with green water, a gravedigger with a scoop, an almshouse and a lit restaurant beyond",
    "09_tombstone_bench": "The man sits on a monument; a half-eaten sandwich lies on the slab beside him",
    "10_lying_on_stone": "The man lies on a long marble stone at dusk while sounds rise from the earth",
    "11_cards_underground": "Below the turf two closed coffins, one with epaulettes, one with a quill, and playing cards between them",
    "12_shopkeeper_lady": "Two neighbouring coffins underground: an abacus and a bill on one, a fan and a bonnet on the other",
    "13_would_live": "A closed coffin dreams of a spring day with a samovar and a blossoming tree",
    "13b_fortieth_day": "A widow and children at a grave on the fortieth day, with candles and a bowl of kutya",
    "14_new_arrival": "A fresh grave, and below it a new coffin with a medicine bottle and a prescription",
    "15_all_awake": "Many closed coffins underground, all glowing and talking, while a small man listens above",
    "16_tarasevich": "A grand coffin with stars of orders and a bag of money, a smaller coffin leaning obsequiously towards it",
    "17_klinevich": "A dark coffin with a top hat, a monocle and a cane",
    "18_widows_orphans": "Money bags and an account book on a table; outside the window a widow and children stand in the rain",
    "19_giggle_spark": "A small headstone in the moonlight with a blue ribbon, a white flower and a pale spark",
    "20_philosopher": "A coffin with spectacles and books, and beside an old coffin one faintly glowing bean",
    "21_ashamed_of_nothing": "Rows of coffins all clamouring at once under a red evening sky",
    "22_strip_the_truth": "Rotten cords snap and masks fall above the glowing coffins",
    "22b_general_sword": "The general's coffin with his sword, six brass buttons and mice",
    "23_sneeze_silence": "The man on the stone sneezes in the dusk",
    "24_leaving_gate": "The man walks out through the cemetery gate at evening",
    "25_to_the_editor": "The man carries his manuscript through the night street towards an editor's lit window"}
# (part, after the n-th paragraph, picture, caption, Russian caption)
FIG = [("I", 9, "02_portrait", "“Go and look at that sickly face.”", "«Ступайте смотреть на это болезненное лицо»."),
       ("II", 18, "11_cards_underground", "Preference under the turf.", "Преферанс под дерном."),
       ("II", 32, "12_shopkeeper_lady", "The shopkeeper and the lady are neighbours.", "Лавочник и барыня оказались соседями."),
       ("III", 23, "18_widows_orphans", "The fund for widows and orphans.", "Сумма на вдов и сирот."),
       ("III", 49, "22_strip_the_truth", "“Down with the cords!”", "«Долой веревки!»"),
       ("III", 78, "23_sneeze_silence", "“And here I suddenly sneezed.”", "«И тут я вдруг чихнул».")]
LEAVES = ["07_funeral", "09_tombstone_bench", "10_lying_on_stone", "13b_fortieth_day", "23_sneeze_silence", "24_leaving_gate"]
FLICKER = ["01_diary_desk", "04_hack_work", "06_bobok_whisper", "18_widows_orphans"]
FOCUS = {"01_diary_desk": [[0.4, 0.6], [0.34, 0.45], [0.68, 0.6], [0.8, 0.3]], "02_portrait": [[0.5, 0.45], [0.5, 0.35], [0.22, 0.65], [0.8, 0.65]],
         "07_funeral": [[0.47, 0.55], [0.47, 0.37], [0.75, 0.35], [0.2, 0.75]], "11_cards_underground": [[0.5, 0.6], [0.25, 0.7], [0.75, 0.7], [0.5, 0.3]],
         "12_shopkeeper_lady": [[0.5, 0.6], [0.24, 0.62], [0.75, 0.62]], "19_giggle_spark": [[0.5, 0.65], [0.62, 0.5], [0.76, 0.22]],
         "23_sneeze_silence": [[0.45, 0.6], [0.52, 0.45], [0.72, 0.4]]}
scenes = json.load(open("scenes.json"))

B = {
    "slug": "bobok",
    "prefix": "Bobok",
    "lang": "en",
    "title": "Bobok",
    "author": "Fyodor Dostoevsky",
    "author_ru": "Фёдор Достоевский",
    "year": 1873,
    "title_original": "Бобок",
    "publication_note": "first published on 5 February 1873 in No. 6 of «Гражданин» (The Citizen), as part of Dostoevsky's A Writer's Diary",
    "source_note": "From A Writer's Diary. Russian text from ru.wikisource.org, checked against az.lib.ru. The story's own breaks are kept; the part numbers and titles belong to this edition.",
    "translated_from": "the Russian original",
    "parts": K,
    "names": dict(zip(K, EN)),
    "art": ART,
    "figures": [{"part": p, "after": n, "art": a, "caption": c, "caption_ru": r} for p, n, a, c, r in FIG],
    "scenes": scenes,
    "art_alt": ALT,
    "focus": FOCUS,
    "fx": {**{a: "leaves" for a in LEAVES}, **{a: "flicker" for a in FLICKER}},
    "glossary": [
        ["bobok", "literally “a little bean”; here a meaningless word."],
        ["feuilleton", "a light, topical newspaper piece."],
        ["Suvorin's almanac", "the “Russian Calendar”, a popular yearbook of useful facts."],
        ["collegiate, court, state, privy councillor", "civil ranks, from the middle of the official ladder to near its top."],
        ["that bites", "Russian for “that is expensive”."],
        ["preference, whisting", "a card game; to whist is to play against the declarer."],
        ["toll-houses", "in Orthodox belief, the trials a soul passes through after death."],
        ["fortieth day, kutya", "the memorial forty days after a death, with a dish of boiled grain and honey."],
        ["Valley of Jehoshaphat", "the place of the Last Judgement."],
        ["Ecke, Schultz, Botkin", "Petersburg doctors; S. P. Botkin was the most celebrated."],
        ["polisson", "(French) a scamp, a rake."],
        ["en haut lieu", "(French) in the highest circles."],
        ["grand-père", "(French) grandfather."],
        ["that Jew Zifel", "the original uses an insulting word."],
        ["The Citizen", "the weekly Dostoevsky edited in 1873; his portrait by Perov was then on show."]],
    "thumb_art": "11_cards_underground",
    "thumb_position": "50% 50%",
    "cover_bg": ["#141a38", "#191121"],
    "summary": "A drunken hack writer dozes off on a gravestone and hears the newly buried talking below: cards, quarrels, rank, and a plan to spend what is left of consciousness ashamed of nothing. Dostoevsky's blackest comedy. For adult readers.",
    "site_description": "Ivan Ivanych, a failed man of letters, goes out for a little diversion and ends up at a funeral. Resting on a tombstone, he begins to hear voices under the earth: a general who wants his game of cards, a haughty lady quarrelling with a shopkeeper, a sycophant, an embezzling old privy councillor, a baron without a conscience. They have a few months of consciousness left, and they know how they want to spend them. Dostoevsky's savage cemetery satire of 1873, from A Writer's Diary, in a new English translation with original illustrations. A book for adult readers: the dead talk indecently.",
    "tags": ["Dostoevsky", "Fyodor Dostoevsky", "Bobok", "A Writer's Diary", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "public domain", "satire", "English audiobook"],
    "hashtags": "#Dostoevsky #audiobook #classicliterature #russianliterature #publicdomain",
    "ru": {
        "title": "Бобок",
        "author": "Фёдор Достоевский",
        "names": dict(zip(K, RU)),
        "note": "Рассказ из «Дневника писателя», 1873 год. Издание для чтения с оригинальными иллюстрациями. Для взрослых читателей.",
        "source_note": "Из «Дневника писателя». Текст с ru.wikisource.org, сверен с az.lib.ru. Деление рассказа сохранено; номера и названия частей принадлежат этому изданию.",
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия частей и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Литератор-неудачник Иван Иваныч пошел развлечься и попал на похороны. Присев на могильный камень, он вдруг слышит голоса из-под земли: генерал, которому не хватает преферанса, раздражительная барыня и лавочник, льстивый надворный советник, старый тайный советник-растратчик, барон без всякого стыда. У мертвецов остается несколько месяцев сознания, и они решают, как их провести. Злая и смешная кладбищенская сатира Достоевского из «Дневника писателя» 1873 года. Книга для взрослых читателей: покойники ведут непристойные разговоры.",
        "thumb_sub": "РАССКАЗ<br>АУДИОКНИГА ПО РОЛЯМ",
        "hashtags": "#Достоевский #аудиокнига #русскаяклассика #бобок #общественноедостояние",
        "tags": ["Достоевский", "Фёдор Достоевский", "Бобок", "Дневник писателя", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "сатира", "слушать книгу"],
    },
}
B["thumb_sub"] = "A STORY<br>FULL-CAST AUDIOBOOK"
used = {s["art"] for s in scenes}
assert used >= set(ART.values()) | {f[2] for f in FIG}, used
assert used <= set(ALT)
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures")
