#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json and the row table (build_inputs.py); picture names from make_art.py."""
import json
from make_art import NAMES

K = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII", "XVIII", "XIX", "XX", "XXI", "XXII", "XXIII", "XXIV", "XXV", "XXVI",
     "XXVII", "XXVIII", "XXIX"]
EN = ["The Ninth of March", "Two Katyas", "The Examination", "Spring Finery", "The Parting", "The Station", "The Night Train", "The Country House", "Memories of Spring", "The Owl",
      "The Eve of Spring", "The Letter", "Blossom and Silence", "The Orchard Girls", "The Mirror", "Moonlit Nights", "The Headman", "Katya Everywhere", "The Bargain", "Alyonka",
      "Sunday", "The Telegram", "The Forester’s Lodge", "The Ravine", "The Eve", "An Empty House", "The Hut in the Hollow", "The Rain", "The Night"]
RU = ["Девятое марта", "Две Кати", "Экзамен", "Весенние наряды", "Прощание", "Вокзал", "Ночной поезд", "Родной дом", "Воспоминания о весне", "Сыч", "Канун весны", "Письмо",
      "Цвет и молчание", "Девки в саду", "Зеркало", "Лунные ночи", "Староста", "Катя повсюду", "Уговор", "Аленка", "Воскресенье", "Телеграмма", "Караулка", "Овраг", "Канун",
      "Пустой дом", "Шалаш в лощине", "Дождь", "Ночь"]

ALT = {
    "01_tverskoy_spring": "Moscow on the first warm day of March: Mitya and Katya walk along Tverskoy Boulevard past the Pushkin monument, slush and bare birches, tall houses behind",
    "02_kislovka_room": "Katya’s sitting-room at night: Katya, Mitya and Katya’s mother, rouged and crimson-haired, smoking, round a table with a candle, a piano in the corner",
    "02a_december_moscow": "A frosty December in Moscow: Katya and Mitya in the snow under hoar-frosted birches, a low red sun over the roofs",
    "03_exam_stage": "The examination: Katya in white recites in a spotlight on the platform, the dark audience below and the director seated in the front row",
    "04_corridor_veil": "Mitya’s dark corridor with its doors and a hanging lamp: Katya in a blue-grey dress walks towards him with a little veil",
    "05_packing_protasov": "Mitya ties up his suitcase while his friend Protasov watches, grinning, in the student lodging",
    "06a_cab_through_moscow": "A grey rainy Moscow street: Mitya rides on a cab with his luggage, the horse plodding through puddles",
    "06_station_platform": "The Kursk station platform: Katya waits in her blue hat while Mitya leans out of the train carriage",
    "07_train_dusk": "At dusk in the railway carriage Mitya stands by the rattling window, a candle lantern lit, rain clouds over the fields outside",
    "08_night_village_rain": "A dark village in warm rain: the tarantass with Mitya rolls past smoke-blackened cottages, one window lit",
    "09_estate_morning": "The old country house on a spring morning among blossoming trees: Mitya in the yard and Parasha the maid at the corner",
    "10_parasha_floors": "In the sunny hall with its floors just washed, Parasha barefoot with a pail speaks to Mitya, a bright window behind",
    "11_spring_ride": "Mitya rides a bay horse across the black ploughland towards a bare wood in early spring, larks overhead",
    "12_owl_night": "A dark garden at night: a screech-owl with glowing eyes on a bough above, Mitya listening below among black trees",
    "13_coffin_lid_porch": "The porch on a bright spring day: Mitya before the tall gold-brocade coffin lid that stands by the door",
    "14_window_rooks": "Mitya sits by the open drawing-room window with a book, rooks wheeling over the bare birches, the river meadow behind",
    "15_letter_in_orchard": "In the white orchard Mitya, a letter in his hand, stands among the blossoming trees, a nightingale’s song in the air",
    "16_garden_bloom": "The garden in full bloom: white fruit trees, a huge green maple and the old house behind, flowers in the grass",
    "17_library_journals": "In the library, old icon and bookcase behind, Mitya sits in an armchair reading old journals",
    "18_orchard_girls": "Under the blossoming trees Glashka digs, red-haired Sonka and Mitya speak, spruce wood behind",
    "18d_cuckoo_fir": "A cuckoo sits on a branch among the dark spruces while Mitya, startled, turns away and Sonka looks on",
    "19_mirror_balcony": "Mitya before a tall mirror in the hall; Parasha with the samovar looks over her shoulder",
    "19b_mothers_room": "In Olga Petrovna’s cluttered, bluish room Mitya stands by the door while his mother sits with her knitting beside a lamp and an icon",
    "20_evening_pacing": "Evening in the long row of rooms, the windows red with sunset: Mitya paces from room to room, his earlier steps fading behind him",
    "21_moon_night": "A moonlit night: Mitya at the open window, the garden white with blossom, the moon and light clouds over it",
    "22_spruce_avenue": "A deserted old estate at sunset: Mitya rides up the avenue of black spruces towards the house among jasmine",
    "23_balcony_headman": "On the sunny balcony Mitya sits with a book while the headman on his stallion talks to him from the yard",
    "24_morning_wallpaper": "Mitya’s room in the morning, yellow wallpaper, a window full of sun: he holds Katya’s photograph in his hands",
    "25_racing_droshky": "Mitya and the headman jolt along a field road in a light racing droshky behind a bay horse",
    "25c_belfry_evening": "In the evening light Mitya and the headman stand before the village belfry with its gold cross",
    "26_orchard_alyonka": "In the orchard Glashka and Anyutka work, the headman and Mitya in a yellow silk shirt stand near, Alyonka in her pink kerchief with a fork",
    "26c_girls_lunch": "Under the dark wall of spruces the girls sit on the grass at their lunch, the headman and Mitya looking on",
    "28_church_path": "A sunny Sunday morning: Mitya walks along the path through the garden towards the village church",
    "29_balcony_telegram": "After dinner Mitya lies on the wicker sofa on the balcony while the headman rides up on his horse",
    "30_gallop_rye": "The colt gallops with the racing trap across the ripening rye, larks above, the forest blue ahead",
    "31_foresters_lodge": "The forester’s lodge in the forest: Alyonka stands before the log house, little dogs at her feet, flowers in the grass",
    "32_forest_evening": "Evening light in the forest: Mitya on a rise, Alyonka below among the trees calling into the wood",
    "33_return_dusk": "Twilight in the fields on the way home: the headman, drunk, drives the trap, summer lightning flickers in the east",
    "35_empty_house_dusk": "The empty house at sunset: Mitya in the hall with its three tall windows, the floors golden and still",
    "36_dusk_garden_crescent": "In the evening garden with its dark trees Mitya stops under a thin new moon, moths hovering",
    "36b_hut_moths": "The garden hut of straw among the dark trees at dusk, pale moths circling, Mitya waiting",
    "36c_hut_antares": "Looking out of the hut through its triangular frame: black apple branches, the dark blue sky and the single red star Antares",
    "37_rain_garden": "Mitya, drenched, walks in the pouring rain through the dripping garden",
    "38_dark_room_rain": "A dark room, the bed with its blue quilt, rain streaming down the window",
    "39_night_window_rain": "A dark room at night, the window streaming with rain, a figure sitting hunched at the edge of the bed",
}
D = [[0.5, 0.55], [0.3, 0.62], [0.72, 0.6]]
FOCUS = {n: D for n in ALT}
FOCUS.update({
    "01_tverskoy_spring": [[0.4, 0.55], [0.66, 0.4], [0.5, 0.75]], "02_kislovka_room": [[0.5, 0.65], [0.3, 0.6], [0.78, 0.6]], "03_exam_stage": [[0.5, 0.5], [0.2, 0.75], [0.5, 0.9]],
    "04_corridor_veil": [[0.6, 0.55], [0.5, 0.2], [0.7, 0.8]], "06_station_platform": [[0.35, 0.65], [0.65, 0.5], [0.5, 0.8]], "07_train_dusk": [[0.8, 0.5], [0.25, 0.4], [0.7, 0.8]],
    "12_owl_night": [[0.65, 0.3], [0.2, 0.55], [0.5, 0.75]], "13_coffin_lid_porch": [[0.62, 0.55], [0.34, 0.6], [0.5, 0.9]], "15_letter_in_orchard": [[0.5, 0.65], [0.5, 0.82], [0.8, 0.3]],
    "18d_cuckoo_fir": [[0.55, 0.38], [0.35, 0.62], [0.7, 0.6]], "21_moon_night": [[0.52, 0.28], [0.2, 0.6], [0.8, 0.8]], "36c_hut_antares": [[0.5, 0.52], [0.3, 0.3], [0.7, 0.75]],
    "36b_hut_moths": [[0.55, 0.55], [0.35, 0.4], [0.7, 0.55]], "37_rain_garden": [[0.45, 0.4], [0.25, 0.6], [0.7, 0.8]], "38_dark_room_rain": [[0.4, 0.75], [0.78, 0.3], [0.5, 0.6]],
    "39_night_window_rain": [[0.5, 0.35], [0.5, 0.9], [0.8, 0.9]], "35_empty_house_dusk": [[0.85, 0.7], [0.3, 0.4], [0.55, 0.5]],
})
FX = {"02a_december_moscow": "snow", "06a_cab_through_moscow": "rain", "08_night_village_rain": "rain", "37_rain_garden": "rain", "38_dark_room_rain": "rain", "39_night_window_rain": "rain",
      "02_kislovka_room": "flicker", "19b_mothers_room": "flicker", "36b_hut_moths": "flicker", "07_train_dusk": "flicker", "12_owl_night": "flicker",
      "16_garden_bloom": "leaves", "15_letter_in_orchard": "leaves", "18_orchard_girls": "leaves"}

SRC_EN = ("Russian text from ilibrary.ru, compared word for word with the az.lib.ru copy (Moshkov’s library); where one copy has an evident scan or typing error the other reading was "
          "taken, the colons that one copy turned into semicolons were restored, and the date and place line at the end comes from az.lib.ru. Bunin’s chapters are numbered 1-29 "
          "(here I-XXIX); the chapter titles were made for this edition. The English translation was made for this edition, paragraph for paragraph.")
SRC_RU = ("Текст с сайта ilibrary.ru, сверенный слово в слово с копией az.lib.ru (библиотека Мошкова); где в одной из копий явная ошибка набора или распознавания, взято чтение другой, "
          "двоеточия, которые одна копия превратила в точки с запятой, восстановлены, строка с датой и местом в конце взята из az.lib.ru. Главы у Бунина пронумерованы 1-29 "
          "(здесь I-XXIX); названия глав сделаны для этого издания. Перевод на английский сделан для этого издания, абзац за абзацем.")

rows = json.load(open("Mityas_Love_voice_script.json"))
byid = {r["id"]: r for r in rows}
scenes = json.load(open("scenes.json"))
first_para = {}
for s in scenes:
    first_para.setdefault(s["art"], (byid[s["id"]]["part"], byid[s["id"]]["paragraph"]))


def fig(art, cap, cap_ru):
    part, p = first_para[art]
    return {"part": part, "after": max(1, p - 1), "art": art, "caption": cap, "caption_ru": cap_ru}


ART = {"I": "01_tverskoy_spring", "II": "02_kislovka_room", "III": "03_exam_stage", "IV": "04_corridor_veil", "V": "05_packing_protasov", "VI": "06_station_platform",
       "VII": "07_train_dusk", "VIII": "10_parasha_floors", "IX": "11_spring_ride", "X": "12_owl_night", "XI": "14_window_rooks", "XII": "15_letter_in_orchard", "XIII": "16_garden_bloom",
       "XIV": "18_orchard_girls", "XV": "19b_mothers_room", "XVI": "21_moon_night", "XVII": "23_balcony_headman", "XVIII": "24_morning_wallpaper", "XIX": "25_racing_droshky",
       "XX": "26_orchard_alyonka", "XXI": "28_church_path", "XXII": "29_balcony_telegram", "XXIII": "31_foresters_lodge", "XXIV": "32_forest_evening", "XXV": "33_return_dusk",
       "XXVI": "35_empty_house_dusk", "XXVII": "36b_hut_moths", "XXVIII": "37_rain_garden", "XXIX": "39_night_window_rain"}
FIGS = [fig("02a_december_moscow", "A frosty December", "Морозный декабрь"), fig("06a_cab_through_moscow", "The cab to the station", "На вокзал"),
        fig("08_night_village_rain", "The village at night", "Деревня ночью"), fig("13_coffin_lid_porch", "The coffin lid", "Крышка гроба"), fig("17_library_journals", "The old journals", "Старые журналы"),
        fig("18d_cuckoo_fir", "The cuckoo", "Кукушка"), fig("19_mirror_balcony", "The mirror in the hall", "Зеркало в зале"), fig("22_spruce_avenue", "The avenue of black spruces", "Аллея чёрных елей"),
        fig("25c_belfry_evening", "The belfry", "Колокольня"), fig("26c_girls_lunch", "The girls at lunch", "Девки завтракают"), fig("30_gallop_rye", "Through the rye", "Через рожь"),
        fig("36_dusk_garden_crescent", "The new moon", "Молодой месяц"), fig("36c_hut_antares", "Antares", "Антарес"), fig("38_dark_room_rain", "The rain", "Дождь")]
FIGS = [f for f in FIGS if f["art"] not in ART.values()]

B = {
    "slug": "mityas-love",
    "prefix": "Mityas_Love",
    "lang": "en",
    "title": "Mitya’s Love",
    "author": "Ivan Bunin",
    "author_ru": "Иван Бунин",
    "year": 1924,
    "title_original": "Митина любовь",
    "publication_note": "written in the Maritime Alps in 1924 (the story is dated 14 September 1924), in Bunin’s years of exile after the Revolution, and first published in the emigré journal «Современные записки» (Contemporary Annals), Paris",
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
        ["Tverskoy Boulevard", "one of the oldest boulevards of Moscow. In Bunin’s day the Pushkin monument stood at its upper end, facing the Strastnoy Monastery (the monastery was pulled down in 1937)."],
        ["Kislovka, Molchanovka", "streets in old Moscow: Katya lives in Kislovka, Mitya rents a student room in Molchanovka."],
        ["the Art Theatre studio", "the training studio of the Moscow Art Theatre. Katya studies at a private theatre school, whose director Mitya distrusts."],
        ["Domostroy", "a sixteenth-century Russian book of household rules that gave the husband absolute authority over his wife; Katya uses the word for Mitya’s old-fashioned jealousy."],
        ["Othello", "Shakespeare’s jealous husband, who kills his wife."],
        ["Scriabin", "Alexander Scriabin (1872-1915), the fashionable composer of the day; Zimmermann’s was a music shop on Kuznetsky Most, a smart shopping street."],
        ["Strelna", "a famous Moscow restaurant of the time, known for its late suppers and gypsy choirs."],
        ["Werther", "the young hero of Goethe’s novel who shoots himself for love; Protasov teases Mitya with the name."],
        ["“Cadet Schmidt”", "the refrain Protasov quotes comes from a popular song about a cadet who wants to shoot himself with a pistol; Mitya remembers it with dread."],
        ["“Asra”", "Heine’s ballad of the Sultan’s daughter and the slave who is of the race of the Asras, who die when they love; a student sings it in the courtyard."],
        ["Nietzsche", "Protasov quotes his saying that the body is a great reason, to mock Mitya’s lofty talk about love."],
        ["Miskhor", "a Crimean seaside resort west of Yalta, where Katya and her mother are to spend the summer."],
        ["the headman (starosta)", "the estate steward, a peasant or retired soldier who runs the farm for the owner; Mitya’s mother is helped by one."],
        ["droshky, tarantass", "light carriages: the racing droshky is a small open trap for fast driving; the tarantass is a long springless carriage for country roads."],
        ["verst", "an old Russian measure of distance, a little more than a kilometre."],
        ["“There was a king in Thule”", "Margarita’s song from Gounod’s opera Faust. Sobinov and Chaliapin were the great Russian singers of the day, and Katya and Mitya once heard them at the Bolshoi."],
        ["Antares", "the red star in the constellation Scorpius, low in the southern sky on summer evenings."],
        ["Pisemsky", "Alexei Pisemsky (1821-1881), a Russian novelist whose volume Mitya cannot read."]],
    "thumb_art": "15_letter_in_orchard",
    "thumb_position": "50% 60%",
    "thumb_sub": "A NOVELLA<br>FULL-CAST AUDIOBOOK",
    "cover_bg": ["#1c1030", "#5a2a50"],
    "summary": "A Moscow student leaves Moscow for his mother’s country estate to recover from a quarrel-ridden love. Spring comes, the garden whitens, and the letter he waits for does not. Bunin’s great novella of first love, jealousy and desire, for adult listeners.",
    "site_description": "On the ninth of March Mitya, a Moscow student, spends the last happy day of his love for Katya, a young actress in training. Then everything changes: her new world of studios, directors and admirers draws her away, and his jealousy turns his love into torment. At the end of April he leaves for his mother’s estate, where spring comes into bloom and every blossom, every sound and smell is Katya. He waits for a letter. Bunin’s novella (1924), written in exile, is one of the most feverish and exact accounts of first love in Russian literature, and a story that ends in tragedy. For adult listeners: it speaks openly of desire and of a young man’s suicide.",
    "tags": ["Bunin", "Ivan Bunin", "Mitya’s Love", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "novella", "first love", "Nobel Prize in Literature", "public domain", "English audiobook"],
    "hashtags": "#Bunin #audiobook #classicliterature #russianliterature #firstlove #publicdomain",
    "episodes": [
        {"title": "The Last Happy Day", "from_part": "I", "to_part": "IX", "thumb_art": "06_station_platform",
         "blurb": "The ninth of March: a warm day on Tverskoy Boulevard and the last happy hour of Mitya’s love. Katya changes, jealousy grows, and at the end of April he takes the train for the country.",
         "title_ru": "Последний счастливый день",
         "blurb_ru": "Девятое марта: тёплый день на Тверском бульваре и последний счастливый час Митиной любви. Катя меняется, ревность растёт, и в конце апреля Митя уезжает в деревню."},
        {"title": "Spring Without a Letter", "from_part": "X", "to_part": "XVIII", "thumb_art": "18d_cuckoo_fir",
         "blurb": "The garden blooms, the nightingales sing, and the letter does not come. Sonka in the orchard, the mirror, the moonlit nights, the black avenue at Shakhovskoye, and the first thought of the pistol.",
         "title_ru": "Весна без письма",
         "blurb_ru": "Сад цветёт, поют соловьи, а письма всё нет. Сонька в саду, зеркало, лунные ночи, чёрная аллея в Шаховском и первая мысль о револьвере."},
        {"title": "The Hollow and the Rain", "from_part": "XIX", "to_part": "XXIX", "thumb_art": "36b_hut_moths",
         "blurb": "The headman’s offer, Alyonka in the orchard, the forester’s lodge and an evening in the garden hut. Then three days of rain, and a letter from Moscow.",
         "title_ru": "Лощина и дождь",
         "blurb_ru": "Предложение старосты, Аленка в саду, караулка и вечер в шалаше. Потом три дня дождя и письмо из Москвы."}],
    "ru": {
        "title": "Митина любовь",
        "author": "Иван Бунин",
        "names": dict(zip(K, RU)),
        "note": "Повесть 1924 года. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU,
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия глав и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Девятого марта Митя, московский студент, проводит последний счастливый день своей любви к Кате, будущей актрисе. Потом всё меняется: её новый мир студий, режиссёров и поклонников уводит её от него, а ревность превращает любовь в муку. В конце апреля он уезжает в мамино имение, где расцветает весна, и каждый цветок, каждый звук и запах напоминают ему о Кате. Он ждёт письма. Повесть Бунина (1924), написанная в эмиграции, — один из самых лихорадочных и точных рассказов о первой любви в русской литературе и история, которая кончается трагедией. Для взрослых слушателей: в ней открыто говорится о желании и о самоубийстве юноши.",
        "thumb_sub": "ПОВЕСТЬ<br>АУДИОКНИГА ПО РОЛЯМ",
        "hashtags": "#Бунин #аудиокнига #русскаяклассика #перваялюбовь #общественноедостояние",
        "tags": ["Бунин", "Иван Бунин", "Митина любовь", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "повесть", "первая любовь", "слушать книгу"],
    },
}
used = {s["art"] for s in scenes}
assert used == set(NAMES) == set(ALT) == set(FOCUS), (used ^ set(NAMES), set(ALT) ^ used)
assert set(B["art"].values()) <= used and set(FX) <= used and {f["art"] for f in B["figures"]} <= used
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures,", len(FIGS), "figures")
