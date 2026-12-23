#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json (build_inputs.py). The story is about an hour long, so there are no episodes."""
import json

K = ["I", "II", "III", "IV", "V"]
EN = ["The Little House", "From Morning to Night", "Guests", "The Little Grey Cat", "Five Years Later"]
RU = ["Низенький домик", "С утра до вечера", "Гости", "Серенькая кошечка", "Пять лет спустя"]
ART = ["01_homestead", "07_jam_cauldron", "14_guests_arrive", "18_grey_cat", "27_return"]
ALT = {
    "01b_deserted_pond": "A choked pond and a heap of fallen huts where the little house once stood",
    "03_rain_balcony": "The old couple on their gallery in a summer shower, a rainbow behind the garden",
    "04_stoves": "A whitewashed tiled stove, straw for the fire and a wall of old portraits",
    "06_maids_room": "Girls in striped petticoats in the maids' room, flies thick on the window",
    "08_oak_forest": "The old woman drives in her droshky through a forest full of fresh oak stumps",
    "08b_steward": "The old woman questions her moustached steward among the stumps",
    "09_morning_coffee": "The old couple drink their morning coffee while a door sings",
    "11_watermelon": "The old man tastes a slice of watermelon under the awning in the yard",
    "12_night_stove": "Night: the old man asleep on the stove bench, his wife in her bed, the cat curled by the stove",
    "15_war_talk": "The old man, dreaming aloud of sabre and lance, alarms his wife before a guest",
    "17_appetisers": "A table spread with salted mushrooms, pies, dumplings and dried fish",
    "19b_cat_returns": "The thin grey cat comes back and is fed on the floor before her mistress",
    "20_pensive": "The old woman sits sad and thoughtful by candlelight",
    "21_last_wishes": "The old woman tells her husband her last wishes, her grey gown laid out on a chest",
    "22_yavdokha": "From her bedside the old woman charges the housekeeper to look after the master",
    "23_deathbed": "The old man keeps watch by his wife's bed by candlelight",
    "25_empty_chair": "The old widower weeps alone in the room, where only the marks of her chair remain",
    "26_card_table": "A young man plays cards in a lighted drawing room, his young wife beside him",
    "28_napkin": "A serving girl looks after the old man at table, a napkin tied round him",
    "29_mnishki": "The old man weeps over a plate of curd fritters, a broken plate on the floor",
    "31_deserted_estate": "The heir with his new sickles before the leaning, numbered huts",
    "01_homestead": "A low white house under a thatched roof among fruit trees, with geese, a wattle fence and a carriage in the yard",
    "02_old_couple": "An old man and an old woman sit facing each other in a warm low room, a grey cat asleep on the rug",
    "05_singing_doors": "Three wooden doors, each singing its own notes, and a grey cat in the passage",
    "07_jam_cauldron": "An old woman stirs a copper cauldron of jam over a fire under an apple tree, while the coachman tends a still",
    "10_dinner": "The old couple at a dinner table crowded with pots, plates and pies",
    "13_what_if_fire": "By candlelight the old man teases his wife, picturing the little house on fire",
    "14_guests_arrive": "At dusk the old couple welcome guests who have driven up to their lighted house",
    "16_decanters": "The old woman shows a guest a row of decanters with coloured home-made vodkas",
    "18_grey_cat": "The old woman sits with a little grey cat curled at her feet while her husband teases her",
    "19_wild_cats": "At night the little grey cat meets lean wild cats at the edge of a dark forest",
    "24_funeral": "A bright summer day by a village church: the old widower stands by a fresh grave among the mourners",
    "27_return": "Five years later: the bent old man comes out of his leaning house to greet a visitor, the fence in ruins",
    "30_voice_in_garden": "The old man stops on a sunny garden path, hearing someone call his name"}
FIG = [("I", 9, "05_singing_doors", "Each door had its own particular voice.", "Каждая дверь имела свой особенный голос."),
       ("II", 12, "10_dinner", "At dinner the talk turned on subjects closely connected with dinner.", "За обедом шел разговор о предметах, самых близких к обеду."),
       ("II", 44, "13_what_if_fire", "“And if our house were suddenly to catch fire?”", "«А что, если бы вдруг загорелся дом наш?»"),
       ("III", 15, "16_decanters", "Pulkheria Ivanovna and her whole apothecary's shop.", "Пульхерия Ивановна и вся ее аптека."),
       ("IV", 6, "19_wild_cats", "In this forest lived wild cats.", "В этом лесу обитали дикие коты."),
       ("IV", 23, "24_funeral", "The sun shone, and larks sang.", "Солнце светило, жаворонки пели."),
       ("V", 6, "30_voice_in_garden", "“Afanasy Ivanovich!”", "«Афанасий Иванович!»")]
FOCUS = {"01_homestead": [[0.5, 0.55], [0.5, 0.45], [0.37, 0.85], [0.7, 0.82], [0.12, 0.35]], "02_old_couple": [[0.5, 0.55], [0.3, 0.55], [0.72, 0.55], [0.78, 0.9]],
         "07_jam_cauldron": [[0.5, 0.65], [0.36, 0.55], [0.82, 0.75], [0.15, 0.6]], "14_guests_arrive": [[0.4, 0.6], [0.2, 0.6], [0.68, 0.75]],
         "18_grey_cat": [[0.45, 0.65], [0.5, 0.85], [0.35, 0.45], [0.75, 0.55]], "27_return": [[0.5, 0.55], [0.57, 0.6], [0.38, 0.85]]}
RAIN = ["03_rain_balcony"]
FLICKER = ["04_stoves", "05_singing_doors", "12_night_stove", "13_what_if_fire", "15_war_talk", "20_pensive", "22_yavdokha", "23_deathbed", "26_card_table", "29_mnishki"]
scenes = json.load(open("scenes.json"))

B = {
    "slug": "old-world-landowners",
    "prefix": "Old_World_Landowners",
    "lang": "en",
    "title": "Old World Landowners",
    "author": "Nikolai Gogol",
    "author_ru": "Николай Гоголь",
    "year": 1835,
    "title_original": "Старосветские помещики",
    "publication_note": "first published in 1835, opening Gogol's collection «Миргород» (Mirgorod)",
    "source_note": "Russian text from ilibrary.ru, checked against ru.wikisource.org. The story has no chapters: the five parts and their titles belong to this edition.",
    "translated_from": "the Russian original",
    "parts": K,
    "names": dict(zip(K, EN)),
    "art": dict(zip(K, ART)),
    "figures": [{"part": p, "after": n, "art": a, "caption": c, "caption_ru": r} for p, n, a, c, r in FIG],
    "scenes": scenes,
    "art_alt": ALT,
    "focus": FOCUS,
    "fx": {**{a: "rain" for a in RAIN}, **{a: "flicker" for a in FLICKER}},
    "glossary": [
        ["Little Russia", "the name then used in the Russian Empire for much of Ukraine."],
        ["old-world", "in Russian “starosvetsky”: people who live as their grandparents did."],
        ["britzka", "a light travelling carriage with a folding hood."],
        ["Barbos, Brovko, Zhuchka", "common names for yard dogs."],
        ["Philemon and Baucis", "the loving old couple of Greek legend who wished to die together."],
        ["the letter v", "a surname ending in -o was “Russified” by adding v, as one rose in the service."],
        ["camlet", "a close woollen cloth."],
        ["volunteer horse", "mounted volunteer companies raised in Ukraine in the 18th century."],
        ["second major", "an officer's rank, abolished in 1798."],
        ["Duchess de La Vallière", "a favourite of Louis XIV, a popular subject for prints."],
        ["verst", "about a kilometre."],
        ["droshky", "a light open carriage."],
        ["appetisers", "the Russian table of salted and pickled titbits taken with vodka."],
        ["stove bench", "a ledge of the big masonry stove, used for sleeping."],
        ["Father Ivan", "a village priest."],
        ["kutya", "sweetened boiled grain eaten at funerals."],
        ["Memory eternal", "the closing chant of the Orthodox funeral service."],
        ["petite ouverte", "a bid in the card game Boston: to play the hand open and take no tricks."],
        ["trusteeship", "state guardianship over a mismanaged estate."]],
    "thumb_art": "02_old_couple",
    "thumb_position": "50% 50%",
    "cover_bg": ["#1f2a50", "#3d4a2c"],
    "summary": "In a low thatched house in the Ukrainian countryside two old people eat, doze, tease each other and love each other, until a little grey cat runs away. Gogol's gentlest and saddest story.",
    "site_description": "Afanasy Ivanovich and Pulkheria Ivanovna have lived together for thirty years in a low little house with singing doors, a storeroom bursting with preserves and a guest always welcome at the table. Nothing happens to them, and they ask for nothing to happen. Then Pulkheria Ivanovna's little grey cat goes off into the forest, and she takes it for a sign. Gogol's tale of 1835, from the collection Mirgorod, is a comedy of pies and mushrooms that turns into one of the great stories of married love and loss. A new English translation with original illustrations.",
    "tags": ["Gogol", "Nikolai Gogol", "Old World Landowners", "Mirgorod", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "public domain", "English audiobook"],
    "hashtags": "#Gogol #audiobook #classicliterature #russianliterature #publicdomain",
    "ru": {
        "title": "Старосветские помещики",
        "author": "Николай Гоголь",
        "names": dict(zip(K, RU)),
        "note": "Повесть из сборника «Миргород», 1835 год. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": "Текст с ilibrary.ru, сверен с ru.wikisource.org. Деление на пять частей и их названия принадлежат этому изданию.",
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия частей и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Афанасий Иванович и Пульхерия Ивановна тридцать лет живут душа в душу в низеньком домике с поющими дверями, с кладовой, полной солений и варений, и с радушным столом для всякого гостя. С ними ничего не происходит, и они ничего другого не желают. Но однажды серенькая кошечка Пульхерии Ивановны уходит в лес, и старушка принимает это за знак. Повесть Гоголя из сборника «Миргород» начинается как веселая идиллия о пирожках и рыжиках, а становится одним из самых пронзительных рассказов о супружеской любви и утрате.",
        "thumb_sub": "ПОВЕСТЬ<br>АУДИОКНИГА ПО РОЛЯМ",
        "hashtags": "#Гоголь #аудиокнига #русскаяклассика #старосветскиепомещики #общественноедостояние",
        "tags": ["Гоголь", "Николай Гоголь", "Старосветские помещики", "Миргород", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "слушать книгу", "повести Гоголя"],
    },
}
used = {s["art"] for s in scenes}
assert used >= set(ART) and used >= set(ALT), (set(ART) | set(ALT)) - used
assert used == set(ALT), used ^ set(ALT)
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes")
