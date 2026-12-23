#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json (build_inputs.py)."""
import json

K = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV", "XV"]
EN = ["The Merchant's House", "The Scales", "A Book to Read", "The Storeroom", "Mushrooms", "Under the Apple Tree", "The Husband Comes Home",
      "Before Daybreak", "The Heir", "The Eve of the Feast", "The Knocking", "The Sentence", "The Convict Road", "The Blue Stockings", "The Ferry"]
RU = ["Купеческий дом", "Весы", "Книжечку почитать", "Кладовая", "Грибки", "Под яблоней", "Возвращение мужа",
      "До зари", "Наследник", "Под праздник", "Стук в окна", "Приговор", "Этап", "Синие чулки", "Паром"]
ART = ["01_house", "04_dam", "07_dusk_town", "10_nights_cellar", "13_mushrooms", "17_appletree_night", "20_cat", "24_open_window",
       "29_cart_monastery", "31_frost_yard", "34_door_lamp", "37_church_vigil", "41_gates_road", "46_blue_stockings", "50_volga_ferry"]
# chapter openings that differ from the first scene of the chapter in the video are added to it as scenes anyway, so every picture is drawn
ALT = ["A merchant's house behind a high fence at night, one window lit under the roof", "A watermill and a broken dam", "A small town at twilight, domes and lit windows",
       "A bottle, two glasses and sweets on a table by candlelight", "A bowl of mushrooms and a candle on a table", "Two figures on a carpet under a blossoming apple tree at night",
       "A big grey cat with shining eyes on a bed", "A window flung open on a moonlit night, the curtain blowing", "An empty cart on the river bank below a monastery",
       "A child in a fur coat in a frosty yard", "A half-open door with lamplight behind it", "A lit church on a snowy evening, crowds at the doors",
       "Prisoners with bundles leaving the prison gates", "A pair of blue woollen stockings with red clocks", "A ferry crowded with prisoners on the dark Volga in falling snow"]
SNOW = ["31_frost_yard", "36_crowd_fence", "37_church_vigil", "38_shutter_light", "40_prison", "47_sleet_gate", "50_volga_ferry", "51_waves"]
RAIN = ["48_drum_column", "49_black_mud"]
FLICKER = ["08_bedroom_evening", "09_watch", "10_nights_cellar", "12_storeroom", "13_mushrooms", "22_candle_room", "23_silver_watch", "23b_door",
           "26_cellar_hatch", "30_samovar_night", "32_boy_book", "33_empty_rooms_night", "34_door_lamp", "39_cold_house", "42_corridor_lamp"]
LEAVES = []
scenes = json.load(open("scenes.json"))
FOCUS = {"01_house": [[0.5, 0.35], [0.2, 0.55], [0.6, 0.8]], "06_yard_scales": [[0.45, 0.45], [0.24, 0.7], [0.72, 0.7]],
         "09_watch": [[0.5, 0.55], [0.5, 0.3], [0.4, 0.8]], "11_post_night": [[0.62, 0.62], [0.87, 0.2], [0.16, 0.2]],
         "17_appletree_night": [[0.55, 0.8], [0.57, 0.3], [0.18, 0.2]], "20_cat": [[0.6, 0.6], [0.25, 0.25], [0.82, 0.28]],
         "46_blue_stockings": [[0.4, 0.5], [0.6, 0.55], [0.5, 0.7]], "50_volga_ferry": [[0.5, 0.65], [0.84, 0.46], [0.3, 0.85]],
         "37_church_vigil": [[0.48, 0.55], [0.5, 0.85], [0.8, 0.7]], "32_boy_book": [[0.4, 0.62], [0.16, 0.3], [0.77, 0.3]]}

B = {
    "slug": "lady-macbeth-of-mtsensk",
    "prefix": "Lady_Macbeth_of_Mtsensk",
    "lang": "en",
    "title": "Lady Macbeth of the Mtsensk District",
    "author": "Nikolai Leskov",
    "author_ru": "Николай Лесков",
    "year": 1865,
    "title_original": "Леди Макбет Мценского уезда",
    "publication_note": "first published in the journal «Эпоха», 1865, No. 1, as «Леди Макбет нашего уезда»",
    "source_note": "Text from ru.wikisource.org, after N. S. Leskov, Collected Works in 11 volumes, Moscow, 1956, vol. 1 (the author's 1889 text, with misprints corrected from the editions of 1865 and 1867).",
    "translated_from": "the Russian original",
    "parts": K,
    "names": dict(zip(K, EN)),
    "art": dict(zip(K, ART)),
    "scenes": scenes,
    "art_alt": dict(zip(ART, ALT)),
    "focus": FOCUS,
    "fx": {**{a: "snow" for a in SNOW}, **{a: "rain" for a in RAIN}, **{a: "flicker" for a in FLICKER}},
    "episodes": [
        {"title": "The Merchant House", "from_part": "I", "to_part": "VI", "thumb_art": "17_appletree_night",
         "blurb": "Five years of silence in a rich merchant's house, and then a spring when the mill dam breaks and the master is away. Katerina Lvovna meets the new clerk Sergei.",
         "title_ru": "Купеческий дом", "blurb_ru": "Пять лет тишины в богатом купеческом доме, а потом весна, когда прорвало мельничную плотину и хозяин уехал. Катерина Львовна знакомится с новым приказчиком Сергеем."},
        {"title": "Husband and Heir", "from_part": "VII", "to_part": "XI", "thumb_art": "20_cat",
         "blurb": "The husband comes home in the night. Later a boy arrives from Livny with a claim on the family money, and winter comes to the house.",
         "title_ru": "Муж и наследник", "blurb_ru": "Ночью возвращается муж. А потом из Ливен приезжает мальчик, у которого есть права на семейный капитал, и в дом приходит зима."},
        {"title": "The Convict Road", "from_part": "XII", "to_part": "XV", "thumb_art": "50_volga_ferry",
         "blurb": "The town learns the truth. Katerina and Sergei set out with a convict party towards Siberia, by way of Nizhny and Kazan to the crossing of the Volga.",
         "title_ru": "Этап", "blurb_ru": "Город узнаёт правду. Катерина и Сергей идут по этапу в Сибирь, через Нижний и Казань, к переправе через Волгу."}],
    "glossary": [
        ["Mtsensk", "a district town in the Oryol province, south of Moscow."],
        ["Ilvovna", "the way the servants say the patronymic Lvovna."],
        ["Seryozha, Seryoga", "familiar forms of the name Sergei."],
        ["clerk", "here a merchant's hired man, who looks after barns, goods and workers."],
        ["pood, pound", "Russian weights: a pood is 40 pounds, about 16 kilograms."],
        ["verst", "about 1.07 kilometres (two thirds of a mile)."],
        ["Kiev Caves", "the “Lives of the Fathers” of the Kiev monastery, a pious old book."],
        ["samovar", "a metal urn that boils water for tea."],
        ["icon lamp", "a small oil lamp kept burning before the holy images."],
        ["name day", "the feast of the saint a person is named after."],
        ["quitrent bailiff", "the manager of an estate whose peasants paid rent in money."],
        ["Epiphany water", "water blessed at the feast of Epiphany, kept against evil."],
        ["Presentation", "the Presentation of the Virgin in the Temple, a great feast late in November."],
        ["halting station", "a prison house on the road where convict parties spent the night."],
        ["Old Believer", "a member of the church that broke away over the reforms of the 17th century."]],
    "thumb_art": "01_house",
    "thumb_position": "50% 50%",
    "cover_bg": ["#10142e", "#171020"],
    "summary": "A young merchant's wife, bored to numbness in a locked house, falls in love with her husband's clerk, and will let nothing stand in the way. Leskov's tale of passion and crime in provincial Russia, told without mercy and without comment.",
    "site_description": "Katerina Lvovna Izmailova has spent five childless years in a rich, silent merchant's house in the Mtsensk district, married to a man more than twice her age. When the mill dam breaks and her husband goes away, she meets the clerk Sergei. What begins as an escape from boredom becomes a passion that will stop at nothing, and ends on the convict road to Siberia. Leskov's dark masterpiece of 1865, the source of Shostakovich's opera. A book for adult readers: it contains murder, including the murder of a child.",
    "tags": ["Leskov", "Nikolai Leskov", "Lady Macbeth of Mtsensk", "Lady Macbeth of the Mtsensk District", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "public domain", "English audiobook"],
    "hashtags": "#Leskov #audiobook #classicliterature #russianliterature #publicdomain",
    "ru": {
        "title": "Леди Макбет Мценского уезда",
        "author": "Николай Лесков",
        "names": dict(zip(K, RU)),
        "note": "Очерк, напечатанный в 1865 году. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": "Текст с ru.wikisource.org, по изданию: Н. С. Лесков, Собрание сочинений в 11 томах, М.: Гослитиздат, 1956, т. 1.",
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия глав и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Молодая купчиха Катерина Львовна Измайлова пять лет скучает в богатом и пустом доме за немолодым мужем. Когда муж уезжает на прорванную плотину, она сходится с приказчиком Сергеем, и ради этой любви уже не останавливается ни перед чем. Мрачный очерк Лескова 1865 года, по которому Шостакович написал оперу. Книга для взрослых: в ней есть убийства, в том числе убийство ребёнка.",
        "thumb_sub": "ОЧЕРК<br>АУДИОКНИГА ПО РОЛЯМ",
        "hashtags": "#Лесков #аудиокнига #русскаяклассика #ледимакбет #общественноедостояние",
        "tags": ["Лесков", "Николай Лесков", "Леди Макбет Мценского уезда", "Катерина Измайлова", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "повесть", "слушать книгу"],
    },
}
used = {s["art"] for s in scenes}
assert used >= set(ART) - set(), set(ART) - used
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes")
