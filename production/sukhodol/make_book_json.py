#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json and the row table (build_inputs.py); picture names from make_art.py."""
import json
from make_art import NAMES

K = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"]
EN = ["The Family Tale", "Aunt Tonya", "The Children of Sukhodol", "Grandfather’s Last Years", "Pyotr Petrovich", "The Feast", "The Soshki Road", "The Return", "Yushka", "The Old Woman’s Winter"]
RU = ["Семейное предание", "Тётя Тоня", "Дети Суходола", "Последние годы дедушки", "Пётр Петрович", "Пир", "Дорога в Сошки", "Возвращение", "Юшка", "Зима старой Натальи"]

ALT = {
    "01_natalya_questions": "In a dim low room the old servant Natalya sits by the stove with the children of the house, who ask her about the past, a lamp on the table",
    "02_dinner_with_whips": "A long dinner table in candlelight, gentlemen in long coats at their meal, borzoi hounds at their feet and whips hanging on the walls",
    "03_father_guitar": "The master Arkady Petrovich sits in a bright room with a guitar, the steppe seen through the window",
    "04_willow_hive_road": "A steppe road with willows, a bee-hive and a few huts at dusk, a small carriage on its way to the estate",
    "05_peasants_kiss": "In the old manor hall the master and a bearded peasant greet each other with a kiss, the icon corner behind them",
    "06_tonya_in_the_rye": "Aunt Tonya in a ragged robe stands in the golden rye under a stormy sky, a cow nearby",
    "07_manor_porches": "The old low manor of Sukhodol with its thatched roof and two porches under a grey sky, a woman on the porch, rain beginning",
    "08_mercurius_icon": "An old dark icon of the warrior saint Mercurius with a candle burning before it, two children sitting on the floor",
    "09_balcony_butterfly": "On the balcony of the manor the children watch butterflies over the flowers and the steppe, birches and poplars beyond",
    "10_owl_in_the_barn": "Night: an owl on a barn roof, a lit hut below, Aunt Tonya in the yard with a hand raised in fear",
    "12_natalya_prays": "Natalya kneels before the icon in the dark, moonlight in the window, two children behind her",
    "13_night_talk": "At night the children sit on a bench and listen to old Natalya, moonlight in the window and an owl on the sill",
    "14_estate_by_day": "The Sukhodol estate on a summer day: the low manor, poplars, hens, a cow and a hut in the yard",
    "15_grandfather_gold": "By lamplight old Pyotr Kirillych counts gold coins on a table, a heavy chest beside him",
    "17_thunder_scissors": "A thunderstorm over the manor; in the yard scissors hang open on a string, a child beside them, lightning in the sky",
    "18_french_lessons": "A schoolroom: the French tutor sits at the table with two children, a window with a sunny garden",
    "19_barrel_down_the_hill": "A barrel rolls down the steppe slope while children and the house-serf Gervaska watch from above",
    "20_empty_house_storm": "The dark empty manor in a storm, rain across the yard, a child in the foreground",
    "21_gervaska_kneels": "In the manor room the young serf Gervaska kneels before the old master; the master’s long shadow on the floor",
    "23_madeira_dinner": "Pyotr Petrovich dines with his father, Natalya and Tonya at a candlelit table, a green bottle of Madeira on the cloth",
    "24_mirror_in_the_bathhouse": "In a steamy bathhouse Pyotr Petrovich studies himself in a great mirror, lamplight on the wooden walls",
    "25_dung_cart": "A dung cart on the road, Yevsey driving, Pyotr Petrovich in a grey coat looking on, poplars behind",
    "26_square_and_cathedral": "A town square with a white cathedral, townsfolk walking and Pyotr Petrovich with Tonya in the middle",
    "27_prison_windows": "The barred windows of the town prison at dusk, Pyotr Petrovich and Tonya in the street below",
    "28_tonya_polonaise": "Tonya dances a polonaise with Pyotr Petrovich in a lamplit drawing room, an upright piano and the old master looking on",
    "29_officer_in_the_troika": "A moonlit road: a troika carries an officer in a dark coat, tracks in the snow behind",
    "30_stars_on_the_cart": "Night under stars: a peasant cart on the steppe, Tonya and Natalya sitting on it, Yevsey beside the horse",
    "31_young_master": "The young master Pyotr Petrovich on the path before the manor with a hound, Natalya, and the serf Gervaska",
    "32_grandfather_welcomes": "Grandfather welcomes his son at a table with a samovar and cups, the icon corner on the wall",
    "33_tonya_sobbing": "Tonya sobs on a bed in the dark room, rain on the window, a small lamp on the stool",
    "34_gervaska_portrait": "The tall thin serf Gervaska stands in the dim kitchen before the stove, a small icon on the wall above him",
    "35_gervaska_asks_to_be_flogged": "Gervaska kneels in the room in front of the young master, who stands turned away in the lamplight",
    "36_kitchen_before_the_feast": "The busy kitchen before the feast: a cook at the table, a hen, a big stove glowing, Yevsey at the door",
    "37_grandfather_complains": "At night grandfather sits at the table with an icon lamp and complains to his son, who stands opposite",
    "38_candles_after_the_feast": "The table after the feast: burning candles, empty plates, a few guests still sitting, a child in the corner",
    "40_frost_morning": "A frosty morning at the manor, bare birches, snow in the yard, Gervaska going out in a blue coat",
    "41_shadow_on_the_floor": "A cold room with moonlight from the window, a long dark shadow lying across the floor",
    "42_cart_home": "A cart carries Natalya and Tonya across the golden steppe toward home, Yevsey walking beside",
    "43_klavdiya_summons": "The stout Klavdiya Markovna at a table with a samovar gives orders to a maid",
    "44_hair_pulled": "Klavdiya in a rage and a maid bent before her, a room in lamplight",
    "45_soshki_hut": "Dusk: a hut at Soshki with a lit window among birches, a woman and a man outside",
    "46_marina_sings": "Marina the singer sits by the table and sings, two children listening by the stove",
    "47_gervaska_farewell": "At dawn on the road Gervaska says farewell to Natalya, a small bundle in his hand, poplars behind",
    "48_pilgrims_rest": "Two old pilgrims with staffs rest under a willow by the road while a girl listens",
    "49_dream_dwarf": "A dream: a small dwarf in a red cap in the moonlight before a hut, a white goat, a girl frightened",
    "50_bodulya_cart_dust": "A cart in clouds of golden dust on the road, Yevsey Bodulya driving, old Natalya seated beside him",
    "51_returning_to_the_house": "The old house in grey weather, the garden overgrown, Natalya arriving in a cart",
    "51b_hall_memories": "The old hall remembered in light: tall windows, lamps, a piano, ladies and gentlemen",
    "52_nursery_song": "A nurse sings by the lamp, a child in a small bed with a pale blanket, a window with night stars",
    "53_klim_arrives": "The old man Klim arrives at dusk with a staff and a bundle on the road to the manor",
    "54_klim_spell_in_the_dark": "In the dark room Klim mutters a spell by candlelight, two children listening, stars beyond",
    "55_letter_from_the_crimea": "A letter from the Crimea lies before the grey-haired Natalya, behind it a blue sea, cypresses and a white house",
    "56_dronya_the_fool": "The red-haired fool Dronya stands in the field with his arms raised, hens at his feet, a hut behind",
    "57_timosha": "Old Timosha sits by the stove in the hut, a staff beside him, a child watching",
    "58_storm_and_icons": "A storm over the manor; in the foreground Natalya and a child hold up an icon, lightning in the sky",
    "59_yushka_the_monk": "The red-haired monk Yushka on the road with a staff and a sack, a willow behind him",
    "60_yushka_in_the_entry": "In the entry Yushka stands with a candle before a young girl, a bench and a sack in the corner",
    "60b_corridor_night": "A dark corridor with a closed door, a frightened girl in the dark and a tall shadow",
    "61_night_of_lightning": "A night of lightning over the manor, Tonya in the yard with her arms raised, Gervaska at the gate",
    "62_house_on_fire": "The manor of Sukhodol burns in the night, flames and smoke, Natalya small in the yard",
    "63_pilgrimage_to_voronezh": "A winter road: a cart with Natalya and Yevsey drives toward Voronezh over snow, bare birches",
    "64_dead_horses": "In deep snow lie two dead horses by a road, Natalya in the distance, black birds in the sky",
    "65_sledge_in_the_fog": "A sledge with a horse moves slowly in thick white fog, Yevsey and Natalya aboard",
    "66_natalya_in_the_snow": "The old Natalya stands alone in falling snow on an empty road",
    "68_the_old_chest": "Natalya kneels by an old chest in the dim room, with a folded cloth, an icon corner and a window",
    "69_winter_hut_and_lamp": "A snowy night: a small hut with a lit window, bare birches, stars and an old woman at the door",
    "70_cherkizovo_graveyard": "The graveyard at Cherkizovo in winter, wooden crosses in the snow and Natalya before one of them",
    "71_old_white_nag": "An old white horse stands in the snow before a hut; Natalya beside it, bare birches behind",
}
D = [[0.5, 0.55], [0.3, 0.62], [0.72, 0.6]]
FOCUS = {n: D for n in ALT}
FOCUS.update({
    "01_natalya_questions": [[0.4, 0.62], [0.6, 0.5], [0.3, 0.7]], "03_father_guitar": [[0.4, 0.72], [0.45, 0.55], [0.7, 0.4]], "08_mercurius_icon": [[0.35, 0.55], [0.7, 0.72], [0.5, 0.5]],
    "15_grandfather_gold": [[0.45, 0.72], [0.75, 0.75], [0.55, 0.55]], "21_gervaska_kneels": [[0.33, 0.78], [0.57, 0.7], [0.87, 0.4]], "26_square_and_cathedral": [[0.3, 0.55], [0.5, 0.88], [0.7, 0.6]],
    "28_tonya_polonaise": [[0.45, 0.65], [0.78, 0.6], [0.6, 0.6]], "33_tonya_sobbing": [[0.3, 0.6], [0.55, 0.85], [0.7, 0.5]], "41_shadow_on_the_floor": [[0.5, 0.88], [0.7, 0.3], [0.2, 0.8]],
    "46_marina_sings": [[0.62, 0.65], [0.3, 0.6], [0.5, 0.55]], "49_dream_dwarf": [[0.35, 0.65], [0.56, 0.7], [0.17, 0.82]], "54_klim_spell_in_the_dark": [[0.5, 0.65], [0.18, 0.88], [0.78, 0.88]],
    "55_letter_from_the_crimea": [[0.4, 0.92], [0.62, 0.7], [0.19, 0.9]], "62_house_on_fire": [[0.5, 0.5], [0.19, 0.95], [0.65, 0.4]], "65_sledge_in_the_fog": [[0.47, 0.75], [0.26, 0.85], [0.6, 0.73]],
    "66_natalya_in_the_snow": [[0.56, 0.88], [0.2, 0.5], [0.8, 0.6]], "70_cherkizovo_graveyard": [[0.45, 0.88], [0.78, 0.65], [0.2, 0.7]],
})
FX = {"06_tonya_in_the_rye": "rain", "07_manor_porches": "rain", "17_thunder_scissors": "rain", "20_empty_house_storm": "rain", "58_storm_and_icons": "rain", "61_night_of_lightning": "rain",
      "40_frost_morning": "snow", "63_pilgrimage_to_voronezh": "snow", "64_dead_horses": "snow", "65_sledge_in_the_fog": "snow", "66_natalya_in_the_snow": "snow", "69_winter_hut_and_lamp": "snow",
      "70_cherkizovo_graveyard": "snow", "71_old_white_nag": "snow", "33_tonya_sobbing": "rain", "62_house_on_fire": "flicker",
      "01_natalya_questions": "flicker", "02_dinner_with_whips": "flicker", "08_mercurius_icon": "flicker", "12_natalya_prays": "flicker", "13_night_talk": "flicker", "15_grandfather_gold": "flicker",
      "23_madeira_dinner": "flicker", "28_tonya_polonaise": "flicker", "35_gervaska_asks_to_be_flogged": "flicker", "37_grandfather_complains": "flicker", "38_candles_after_the_feast": "flicker",
      "46_marina_sings": "flicker", "52_nursery_song": "flicker", "54_klim_spell_in_the_dark": "flicker", "60_yushka_in_the_entry": "flicker", "68_the_old_chest": "flicker"}

SRC_EN = ("Russian text from az.lib.ru (Ivan Bunin, “Sukhodol”, 1911), compared with a second copy from ilibrary.ru and with Wikisource; only obvious scanning errors were mended (they are listed in the working notes), "
          "the old spellings and the author’s own punctuation were kept, and the ten numbered chapters stand as published. The English translation was made for this edition, paragraph for paragraph. "
          "The chapter titles were made for this edition.")
SRC_RU = ("Текст с az.lib.ru (И. А. Бунин, «Суходол», 1911), сверенный со второй копией с ilibrary.ru и с Викитекой; исправлены только очевидные ошибки распознавания, "
          "старое написание и авторская пунктуация сохранены, десять пронумерованных глав даны как в издании. Перевод на английский сделан для этого издания, абзац за абзацем. "
          "Названия глав сделаны для этого издания.")

rows = json.load(open("Sukhodol_voice_script.json"))
byid = {r["id"]: r for r in rows}
scenes = json.load(open("scenes.json"))
first_para = {s["art"]: (byid[s["id"]]["part"], byid[s["id"]]["paragraph"]) for s in scenes}


def fig(art, cap, cap_ru):
    part, p = first_para[art]
    return {"part": part, "after": max(1, p - 1), "art": art, "caption": cap, "caption_ru": cap_ru}


ART = {"I": "01_natalya_questions", "II": "06_tonya_in_the_rye", "III": "09_balcony_butterfly", "IV": "14_estate_by_day", "V": "23_madeira_dinner", "VI": "31_young_master",
       "VII": "42_cart_home", "VIII": "50_bodulya_cart_dust", "IX": "59_yushka_the_monk", "X": "68_the_old_chest"}
FIGS = [fig("03_father_guitar", "The master and his guitar", "Барин с гитарой"), fig("05_peasants_kiss", "The kiss", "Поцелуй"), fig("08_mercurius_icon", "The icon of Saint Mercurius", "Образ Меркурия Смоленского"),
        fig("13_night_talk", "Natalya tells", "Рассказывает Наталья"), fig("15_grandfather_gold", "The old master’s gold", "Дедушкино золото"), fig("21_gervaska_kneels", "Gervaska", "Герваська"),
        fig("26_square_and_cathedral", "The town square", "Городская площадь"), fig("28_tonya_polonaise", "The polonaise", "Полонез"), fig("33_tonya_sobbing", "Tonya in the dark", "Тоня в темноте"),
        fig("41_shadow_on_the_floor", "The shadow", "Тень на полу"), fig("46_marina_sings", "Marina sings", "Поёт Марина"), fig("49_dream_dwarf", "The dream", "Сон"),
        fig("54_klim_spell_in_the_dark", "Klim’s spell", "Климов заговор"), fig("60_yushka_in_the_entry", "Yushka in the entry", "Юшка в сенях"), fig("62_house_on_fire", "The fire", "Пожар"),
        fig("65_sledge_in_the_fog", "In the fog", "В тумане"), fig("70_cherkizovo_graveyard", "Cherkizovo", "Черкизово")]
FIGS = [f for f in FIGS if f["art"] not in ART.values()]

B = {
    "slug": "sukhodol",
    "prefix": "Sukhodol",
    "lang": "en",
    "title": "Sukhodol",
    "author": "Ivan Bunin",
    "author_ru": "Иван Бунин",
    "year": 1911,
    "title_original": "Суходол",
    "publication_note": "written in 1911 and first published the same year in «Современный мир»; Bunin’s dark chronicle of a decaying Russian gentry family, told through the memory of the old servant Natalya",
    "source_note": SRC_EN,
    "translated_from": "the Russian original",
    "parts": K,
    "names": dict(zip(K, EN)),
    "art": ART,
    "figures": FIGS,
    "scenes": scenes,
    "art_alt": ALT,
    "focus": FOCUS,
    "fx": FX,
    "glossary": [
        ["Sukhodol", "‘dry valley’: the name of the Khrushchov estate, a poor gentry holding in the central Russian steppe."],
        ["serf", "a peasant legally bound to the estate and its owner; until 1861 serfs could be beaten, sold or sent as soldiers, and the house-serfs of Sukhodol live wholly at the masters’ will."],
        ["barin, barchuk", "‘master’ and ‘young master’, the way servants address the gentry."],
        ["kazakin", "a long fitted peasant coat; Gervaska wears a blue one."],
        ["Saint Mercurius of Smolensk", "a warrior saint who is shown carrying his own severed head; the old icon of him hangs in the family’s house."],
        ["tarantass", "a long springless carriage on poles, used on Russian country roads."],
        ["troika", "a carriage drawn by three horses abreast."],
        ["Madeira", "a strong sweet wine, the drink of a gentleman’s feast."],
        ["borzoi", "a Russian hunting hound with a long narrow head."],
        ["pilgrims and holy fools", "wandering believers who walk from shrine to shrine and are given bread and a night’s shelter; some, like Yushka and Dronya, are half-mad."],
        ["Voronezh", "the provincial city where the relics of Saint Mitrofan lie; Natalya makes her pilgrimage there."],
        ["verst", "an old Russian measure of distance, about a kilometre."]],
    "thumb_art": "62_house_on_fire",
    "thumb_position": "50% 55%",
    "thumb_sub": "A NOVELLA<br>FULL-CAST AUDIOBOOK",
    "cover_bg": ["#2a1830", "#1a1008"],
    "summary": "The old servant Natalya remembers the vanished house of Sukhodol and the family that lived in it: proud, hot-blooded, poor and cruel, and as cruel to itself as to its serfs. A dark and beautiful chronicle of a Russian gentry family’s decline.",
    "site_description": "Bunin’s Sukhodol is the story of one family and one dry, sunburnt estate, told through the memories of Natalya, who was born a serf in the manor and grew old in it. She remembers the grandfather with his gold and his temper, the mad Aunt Tonya, the handsome and unhappy Pyotr Petrovich, and the quiet, terrible bond between masters and servants that neither side could break. When the house burns and the family disperses, only memory is left. A classic of Russian prose of the early twentieth century, full of fire, thunder, song and sorrow. This edition has a full cast of voices, illustrations and a reading edition in A5 and A4. Note: the story contains cruelty to serfs and a murder, shown only as shadow and suggestion.",
    "tags": ["Bunin", "Ivan Bunin", "Sukhodol", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "novella", "Nobel Prize", "public domain", "English audiobook"],
    "hashtags": "#Bunin #audiobook #classicliterature #russianliterature #Sukhodol #publicdomain",
    "episodes": [
        {"title": "The Dry Valley", "from_part": "I", "to_part": "IV", "thumb_art": "15_grandfather_gold",
         "blurb": "Natalya tells the children about the old days at Sukhodol: the grandfather with his gold and his whips, the mad Aunt Tonya, the thunder, and the house-serf Gervaska on his knees.",
         "title_ru": "Суходол",
         "blurb_ru": "Наталья рассказывает детям о старых днях в Суходоле: дедушка с его золотом и плетьми, безумная тётя Тоня, гроза и стоящий на коленях дворовый Герваська."},
        {"title": "The Young Master", "from_part": "V", "to_part": "VII", "thumb_art": "28_tonya_polonaise",
         "blurb": "Pyotr Petrovich comes home from the town; Tonya dances, the feast is held, and Gervaska makes his terrible request. After the shadow on the floor the family scatters along the road to Soshki.",
         "title_ru": "Молодой барин",
         "blurb_ru": "Пётр Петрович возвращается из города; Тоня танцует, справляют пир, и Герваська просит о страшном. После тени на полу семья разъезжается по дороге в Сошки."},
        {"title": "Fire and Snow", "from_part": "VIII", "to_part": "X", "thumb_art": "62_house_on_fire",
         "blurb": "Natalya returns to the old house, where Klim, Dronya and Yushka walk through the rooms. Then come the night of lightning, the fire and a winter pilgrimage, and the old servant is left to remember.",
         "title_ru": "Огонь и снег",
         "blurb_ru": "Наталья возвращается в старый дом, где ходят Клим, Дроня и Юшка. Потом приходят ночь молний, пожар и зимнее паломничество, и старой служанке остаётся одна память."}],
    "ru": {
        "title": "Суходол",
        "author": "Иван Бунин",
        "names": dict(zip(K, RU)),
        "note": "Повесть 1911 года. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU,
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия глав и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "«Суходол» Бунина — история одной семьи и одной сухой, выжженной усадьбы, рассказанная памятью Натальи, которая родилась крепостной в барском доме и состарилась в нём. Она помнит дедушку с его золотом и гневом, безумную тётю Тоню, красивого и несчастного Петра Петровича и тихую страшную связь господ и слуг, которую не могла разорвать ни одна сторона. Когда дом сгорает, а семья разъезжается, остаётся только память. Классика русской прозы начала XX века. В повести есть жестокость к крепостным и убийство, показанные только тенью и намёком.",
        "thumb_sub": "ПОВЕСТЬ<br>АУДИОКНИГА ПО РОЛЯМ",
        "hashtags": "#Бунин #аудиокнига #русскаяклассика #Суходол #общественноедостояние",
        "tags": ["Бунин", "Иван Бунин", "Суходол", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "повесть", "слушать книгу"],
    },
}
used = {s["art"] for s in scenes}
assert used == set(NAMES) == set(ALT) == set(FOCUS), (used ^ set(NAMES), set(ALT) ^ used)
assert set(B["art"].values()) <= used and set(FX) <= used and {f["art"] for f in B["figures"]} <= used
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures,", len(FIGS), "figures")
