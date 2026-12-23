#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json and the row table (build_inputs.py); picture names from make_art.py."""
import json
from make_art import NAMES

K = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII", "XVIII", "XIX", "XX", "XXI", "XXI-B"]
EN = ["The Young Landowner", "The Hayfield", "The Ravine", "The Thicket", "The Ball", "Mother’s Plans", "The Wedding", "Coffee on the Terrace", "Housekeeping", "The Mothers Visit",
      "The Estate Office", "Trinity Day", "The Burning Finger", "The Fall in the Meadow", "Hard Labour", "Rain", "The Uncle’s Confession", "The Crimea", "The Elections", "The Brooding",
      "Afterwards", "The Other Ending"]
RU = ["Молодой помещик", "Покос", "Овраг", "Чаща", "Бал", "Планы матери", "Свадьба", "Кофе на террасе", "Хозяйство", "Приезд матерей", "Контора", "Троицын день", "Обожжённый палец",
      "Падение на лугу", "Тяжёлая работа", "Дождь", "Признание дяди", "Крым", "Выборы", "Раздумья", "После", "Другой конец"]

ALT = {
    "01_manor_dusk": "Dusk at the manor of Semyonovskoe: Yevgeny in his dark coat before the cream-coloured house, lit windows and rooks over the garden",
    "02_building_yard": "Yevgeny with a book among planks and a building frame; the steward and a carpenter talk and a horse and cart stand by",
    "03_haymaking_glance": "A golden hayfield: Yevgeny stands under an apple tree and looks across at the women in bright kerchiefs raking",
    "04_forest_lodge": "At the forest lodge Yevgeny speaks to the old forester beside a log hut and a bay horse",
    "05_ravine_nettles": "A green ravine with nettles: Yevgeny on the path and a red-kerchiefed young woman among the trees",
    "06_letter_desk": "Yevgeny at his desk by lamp and candle, a letter and an open book before him, a window with evening hills",
    "06b_gardeners_hothouse": "By the glasshouse the gardener, the steward and a lad stand with the old mother in violet",
    "07_forest_thicket": "A sunlit birch wood: the red-kerchiefed woman stands among the trunks, Yevgeny a little way off",
    "07b_broken_saplings": "Young birch saplings broken in the grass; Yevgeny stands at the edge of the wood",
    "07c_village_husband": "On the village street the peasant husband in a cap and blue coat speaks to Yevgeny in front of two huts",
    "08_annensky_parlour": "The Annensky parlour: Liza on a sofa, Yevgeny, her mother with a white cap and the samovar lit",
    "09_liza_ball": "A ball under chandeliers: Yevgeny and Liza in white dance among the couples",
    "10_mother_patience": "Yevgeny’s mother lays out a game of patience at the card table while he sits opposite",
    "11_church_road": "On the road to the village church: Yevgeny in a carriage, two women walking, one in red, the white church behind",
    "13_ledger_debts": "Yevgeny at his desk with the account books, Liza in pale blue standing near the lamp",
    "13b_wagonette_horse": "Autumn: Liza on a country cart with a brown horse, yellow trees round them",
    "13c_liza_window": "Liza sits indoors with a letter; through the window, far off, Yevgeny walks in the garden",
    "14_terrace_coffee": "Coffee on the glazed terrace: the two mothers, Liza, Yevgeny and the old uncle round the samovar",
    "15_house_cleaning": "A carpet airing on a frame in the yard, a woman beating it, Yevgeny and a lad before the house",
    "15b_doorway_pail": "A woman in a red kerchief with a pail stands in a bright doorway; Yevgeny turns his eyes away",
    "16_terrace_mothers": "On the rainy terrace the two mothers, Liza and Yevgeny sit at the table",
    "17_study_smoking": "Yevgeny smokes in his study; far out of the window a red kerchief passes in the garden",
    "18_estate_office": "In the estate office the steward with a ledger, a clerk and Yevgeny stand by the samovar",
    "19_trinity_roundelay": "Trinity Day: women in bright dresses dance a round in the meadow before the house, children and guests look on",
    "19b_window_watching": "Yevgeny at the window watching the round dance on the green below",
    "20_match_finger": "Yevgeny sits at night by a table and burns his finger on a match, smoke rising",
    "21_steward_tea": "Tea at the steward’s: the steward, his wife and a guest at the samovar while Yevgeny stands in the doorway",
    "22_meadow_fall": "In a meadow of wild flowers Liza has fallen and Yevgeny bends to her, a nurse far off",
    "22b_drawing_room_varvara": "In the drawing room by lamplight Yevgeny talks with the old nurse Varvara, a door half open",
    "23_knitting_lamp": "A moonlit bedroom: Yevgeny at the bedside while the old woman knits under a red lamp",
    "23b_bedside_hands": "A close view of a baby sleeping in a cot and the father’s hands, in lamplight",
    "24_bedside_reading": "Yevgeny sits reading by the bed where Liza lies asleep, a window with evening trees",
    "24b_hazel_bush": "In a hazel wood women with baskets pick nuts, Yevgeny standing near",
    "24c_hard_labour": "A golden wheat field: Yevgeny with a scythe, two labourers working behind him",
    "25_rain_village": "Rain over the village: women drive cows between the huts under a grey sky",
    "26_hut_in_rain": "Yevgeny sits under the roof of a hut and watches the rain pour down",
    "27_liza_doorway": "Evening: Liza in white at an open door with a lamp, Yevgeny talking to her",
    "27b_uncle_confession": "By a red lamp the grey-haired uncle sits with Yevgeny at a small round table",
    "27c_rain_window": "Rain at the window: a woman’s figure far off in the downpour, Yevgeny and the uncle inside",
    "28_crimea_coast": "The Crimean coast: Liza with a red parasol and Yevgeny in white, sailing boats and cypresses",
    "29_election_road": "An autumn road: a peasant and a woman in red talk, Yevgeny rides by in a carriage",
    "30_threshing_barn": "A threshing barn with a cart and straw: Yevgeny, the woman in red and two peasant women",
    "31_garden_brooding": "An autumn garden: Yevgeny stands among yellow leaves, a lone figure far away on the lawn",
    "31b_study_lamp": "Yevgeny sits in his study late at night under a red lamp, papers on the desk",
    "32_cabinet_door": "A tall wardrobe stands closed in the study; Liza in white at the door asks him something",
    "33_wife_asks": "Liza asks Yevgeny a question in the drawing room, a table with papers between them",
    "34_mourning_house": "The manor at night under a moon, the windows lit, a small cart at the gate",
    "35_icon_prayer": "Yevgeny stands praying before an icon with a small red lamp",
    "36_barn_threshing": "In the barn the woman in red and Yevgeny face one another by the threshing machine, light slanting from above",
    "37_prison_road": "A snowy road: a dark cart and a horse leave the manor, a woman in black stands before the house",
}
D = [[0.5, 0.55], [0.3, 0.62], [0.72, 0.6]]
FOCUS = {n: D for n in ALT}
FOCUS.update({
    "01_manor_dusk": [[0.5, 0.55], [0.78, 0.7], [0.25, 0.5]], "03_haymaking_glance": [[0.2, 0.5], [0.75, 0.6], [0.55, 0.65]], "05_ravine_nettles": [[0.3, 0.65], [0.85, 0.55], [0.55, 0.8]],
    "07_forest_thicket": [[0.6, 0.6], [0.2, 0.7], [0.5, 0.3]], "15b_doorway_pail": [[0.65, 0.6], [0.3, 0.55], [0.7, 0.85]], "20_match_finger": [[0.5, 0.6], [0.6, 0.45], [0.3, 0.7]],
    "23b_bedside_hands": [[0.3, 0.55], [0.7, 0.55], [0.5, 0.7]], "28_crimea_coast": [[0.3, 0.45], [0.6, 0.65], [0.85, 0.5]], "32_cabinet_door": [[0.3, 0.55], [0.7, 0.6], [0.5, 0.4]],
    "34_mourning_house": [[0.5, 0.55], [0.82, 0.2], [0.3, 0.7]], "37_prison_road": [[0.5, 0.6], [0.85, 0.5], [0.3, 0.7]], "35_icon_prayer": [[0.25, 0.4], [0.75, 0.6], [0.3, 0.8]],
})
FX = {"25_rain_village": "rain", "26_hut_in_rain": "rain", "27c_rain_window": "rain", "16_terrace_mothers": "rain", "37_prison_road": "snow", "29_election_road": "leaves",
      "31_garden_brooding": "leaves", "13b_wagonette_horse": "leaves", "06_letter_desk": "flicker", "20_match_finger": "flicker", "23_knitting_lamp": "flicker", "23b_bedside_hands": "flicker",
      "27_liza_doorway": "flicker", "27b_uncle_confession": "flicker", "31b_study_lamp": "flicker", "35_icon_prayer": "flicker", "22b_drawing_room_varvara": "flicker"}

SRC_EN = ("Russian text from ru.wikisource.org (Tolstoy, “The Devil”, written 1889, published 1911), compared word for word with lib.ru; only plain scan errors were mended, and the editors’ "
          "bracketed notes were left out. Tolstoy left two endings and the standard edition prints both: the first ending closes chapter XXI (here part XXI), and the second ending "
          "follows as a separate last part, marked XXI-B (“The Other Ending”). The English translation was made for this edition, paragraph for paragraph.")
SRC_RU = ("Текст из русской Викитеки (Л. Н. Толстой, «Дьявол», написано в 1889, издано в 1911), сверенный слово в слово с lib.ru; исправлены только явные опечатки распознавания, "
          "примечания редакторов опущены. У Толстого два конца, и обычное издание печатает оба: первый заканчивает XXI главу (здесь часть XXI), второй идёт отдельной последней частью XXI-B "
          "(«Другой конец»). Перевод на английский сделан для этого издания, абзац за абзацем.")

rows = json.load(open("The_Devil_voice_script.json"))
byid = {r["id"]: r for r in rows}
scenes = json.load(open("scenes.json"))
first_para = {s["art"]: (byid[s["id"]]["part"], byid[s["id"]]["paragraph"]) for s in scenes}


def fig(art, cap, cap_ru):
    part, p = first_para[art]
    return {"part": part, "after": max(1, p - 1), "art": art, "caption": cap, "caption_ru": cap_ru}


ART = dict(zip(K, ["01_manor_dusk", "03_haymaking_glance", "05_ravine_nettles", "07_forest_thicket", "09_liza_ball", "11_church_road", "13b_wagonette_horse", "14_terrace_coffee",
                   "15_house_cleaning", "16_terrace_mothers", "18_estate_office", "19_trinity_roundelay", "20_match_finger", "22_meadow_fall", "24_bedside_reading", "25_rain_village",
                   "27b_uncle_confession", "28_crimea_coast", "29_election_road", "31_garden_brooding", "34_mourning_house", "35_icon_prayer"]))
FIGS = [fig("04_forest_lodge", "The forest lodge", "Лесная сторожка"), fig("06_letter_desk", "The letter", "Письмо"), fig("07b_broken_saplings", "Broken saplings", "Сломанные деревца"),
        fig("10_mother_patience", "Patience", "Пасьянс"), fig("13c_liza_window", "At the window", "У окна"), fig("15b_doorway_pail", "The doorway", "В дверях"),
        fig("19b_window_watching", "From the window", "Из окна"), fig("23_knitting_lamp", "The night nurse", "Ночная няня"), fig("24c_hard_labour", "The harvest", "Жатва"),
        fig("26_hut_in_rain", "Rain on the hut", "Дождь над шалашом"), fig("30_threshing_barn", "The threshing barn", "Молотильный сарай"), fig("36_barn_threshing", "The barn", "Сарай")]
FIGS = [f for f in FIGS if f["art"] not in ART.values()]

B = {
    "slug": "the-devil",
    "prefix": "The_Devil",
    "lang": "en",
    "title": "The Devil",
    "author": "Leo Tolstoy",
    "author_ru": "Лев Толстой",
    "year": 1911,
    "title_original": "Дьявол",
    "publication_note": "written in 1889, first published after the author’s death in 1911; for adult readers: an affair, jealousy and a violent end",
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
        ["Semyonovskoe", "the estate Yevgeny inherits from his father, and the scene of the whole story."],
        ["marshal of nobility", "the elected head of the nobility of a district; the elections of the later chapters are for this office."],
        ["Trinity Day", "the Russian Whitsun, a spring feast kept with green boughs, round dances and a good deal of dressing up."],
        ["steward", "the manager of an estate; here Danila and others run the farm for the master."],
        ["verst", "an old Russian measure of distance, about a kilometre."],
        ["wagonette", "a light open carriage with seats facing each other, drawn by one or two horses."],
        ["patience", "the solitaire card game Yevgeny’s mother plays in the evenings."],
        ["samovar", "a metal urn with a tap and a chimney in which water is kept hot for tea."],
        ["sazhen", "an old Russian measure of about two metres."],
        ["the Crimea", "the southern peninsula on the Black Sea where Yevgeny and Liza are sent for a rest."]],
    "thumb_art": "07_forest_thicket",
    "thumb_position": "50% 65%",
    "thumb_sub": "A NOVELLA<br>FULL-CAST AUDIOBOOK",
    "cover_bg": ["#12060a", "#3a0f18"],
    "summary": "A young landowner marries a good woman and swears off the peasant woman he once kept. But the old desire does not die, and it gradually takes his mind. Tolstoy’s short, merciless study of passion, written for himself and published after his death, in two endings.",
    "site_description": "Yevgeny Irtenev inherits the family estate, ends his hidden affair with the peasant woman Stepanida and marries the gentle Liza. For a time all is well. Then a chance meeting in the fields, a glimpse in a doorway, and he finds that what he took for a finished sin is still alive. Tolstoy wrote this story in 1889 and kept it back; it appeared only after his death and is printed with two endings, both included here. Adult themes: sexual desire, jealousy, and a violent end.",
    "tags": ["Tolstoy", "Leo Tolstoy", "The Devil", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "novella", "public domain", "English audiobook"],
    "hashtags": "#Tolstoy #audiobook #classicliterature #russianliterature #novella #publicdomain",
    "episodes": [
        {"title": "The Young Landowner", "from_part": "I", "to_part": "VI", "thumb_art": "07_forest_thicket",
         "blurb": "Yevgeny comes home, takes the estate in hand, and puts an end to his affair with a village woman. He is introduced to the Annenskys and his mother’s plans move forward.",
         "title_ru": "Молодой помещик",
         "blurb_ru": "Евгений возвращается домой, берётся за хозяйство и порывает со связью с деревенской женщиной. Знакомство с Анненскими, и планы матери подвигаются вперёд."},
        {"title": "Married Life", "from_part": "VII", "to_part": "XIV", "thumb_art": "15b_doorway_pail",
         "blurb": "The wedding and the first quiet year. Then a glimpse in a doorway, Trinity Day, a burnt finger, and a fall in the meadow: the old desire comes back.",
         "title_ru": "Семейная жизнь",
         "blurb_ru": "Свадьба и первый спокойный год. Потом мелькнувшее в дверях лицо, Троицын день, обожжённый палец и падение на лугу: старая страсть возвращается."},
        {"title": "Two Endings", "from_part": "XV", "to_part": "XXI-B", "thumb_art": "31b_study_lamp",
         "blurb": "Work, rain, an uncle’s confession and the Crimea cannot cure him. Tolstoy’s first ending, and then the second, which he wrote as another way out.",
         "title_ru": "Два конца",
         "blurb_ru": "Работа, дожди, признание дяди и Крым не лечат его. Первый конец Толстого, а затем второй, написанный как другой выход."},
    ],
    "ru": {
        "title": "Дьявол",
        "author": "Лев Толстой",
        "names": dict(zip(K, RU)),
        "note": "Повесть 1889 года, изданная в 1911-м после смерти автора. Для взрослых читателей. Издание для чтения с оригинальными иллюстрациями; оба конца повести напечатаны.",
        "source_note": SRC_RU,
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия глав и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Евгений Иртенев получает в наследство имение, прекращает тайную связь с крестьянкой Степанидой и женится на кроткой Лизе. Сначала всё хорошо. Но случайная встреча в поле, мелькнувшее в дверях лицо — и он видит, что то, что считал оконченным грехом, живо. Толстой написал повесть в 1889 году и не печатал; она вышла после его смерти с двумя концами, оба здесь. Для взрослых: страсть, ревность и насильственный конец.",
        "thumb_sub": "ПОВЕСТЬ<br>АУДИОКНИГА ПО РОЛЯМ",
        "hashtags": "#Толстой #аудиокнига #русскаяклассика #повесть #общественноедостояние",
        "tags": ["Толстой", "Лев Толстой", "Дьявол", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "повесть"],
    },
}
used = {s["art"] for s in scenes}
assert used == set(NAMES) == set(ALT) == set(FOCUS), (used ^ set(NAMES), set(ALT) ^ used)
assert set(B["art"].values()) <= used and set(FX) <= used and {f["art"] for f in B["figures"]} <= used
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures,", len(FIGS), "figures")
