#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json and the row table (build_inputs.py); picture names from make_art.py."""
import json
from make_art import NAMES

K = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII"]
EN = ["The Minister’s Night", "Five in the Dock", "Yanson", "Tsiganok", "The Last Visit", "The Last Day", "Musya and Werner", "Sergei Golovin", "Vasily Kashirin",
      "Werner’s Peace", "The Road in the Night", "The Dawn"]
RU = ["Ночь министра", "Пятеро на скамье", "Янсон", "Цыганок", "Последнее свидание", "Последний день", "Муся и Вернер", "Сергей Головин", "Василий Каширин",
      "Покой Вернера", "Дорога в ночи", "Рассвет"]
ALT = {
    "01_minister_report": "The minister in a white coat at his desk hears a report from an official in a peaked cap; a clock on the wall",
    "02_minister_bedroom": "A night bedroom with a barred-moon window: the old minister lies awake in bed, his face pale on the pillow",
    "03_gramophones": "The minister awake in bed while a row of black gramophone horns stands in the dark beside him",
    "04_minister_armchair": "The minister sits alone in a deep red armchair under a ring of lamps in a large grey room",
    "05_minister_window": "The minister stands at a window at night looking out over dark houses with a few lit panes",
    "06_palace_shadows": "A dim hall where four tall dark silhouettes stand under three gold lamps, their shadows reaching across the floor",
    "07_courtroom_window": "A courtroom with a high window: three judges behind a table, Sergei and Musya seated and soldiers with rifles on each side",
    "08_five_on_bench": "The five accused sit in a row on a bench in grey gowns, a soldier at each end",
    "09_kashirin_tanya": "Tanya, Vasily and Werner on the bench in the winter light of the window",
    "10_courtroom_dusk": "The courtroom at dusk under hanging lamps: the five accused stand before the judges",
    "11_janson_sleigh": "A snowy road under telegraph wires: Yanson in a red scarf beside a sleigh and a brown horse, a farm in the distance",
    "12_janson_gallop": "Yanson stands in a sleigh drawn at a gallop over a frozen field, the snow flying",
    "13_farm_night": "A farmhouse in the moonlight with one lit window, a barn and a bare tree on the snow",
    "14_janson_court": "Yanson stands in the courtroom in front of three judges, soldiers on both sides",
    "15_janson_cell": "Yanson in a red scarf sits on a chair in his stone cell, a window with bars above the cot",
    "16_warder_laughs": "A warder with a key laughs at Yanson, who stands bewildered in the cell",
    "17_janson_night": "Yanson sits in the moonlit cell while a tall black shadow stands against the wall",
    "18_janson_soup": "Yanson with a bowl of steaming soup on the floor, the warder watching from the door side",
    "19_tsiganok_court": "Tsiganok, black-bearded, stands in the courtroom before the judges between two soldiers",
    "20_tsiganok_whistle": "Tsiganok whistles with his fingers at his lips, rings of sound crossing the courtroom",
    "21_tsiganok_cell": "Tsiganok stands in his cell, the peephole of the door lit from outside",
    "22_tsiganok_market": "Tsiganok in a red shirt addresses a crowd on a sunlit market square, horses and houses behind",
    "23_tsiganok_howl": "In the lamplit cell a dark crouching shape throws its head back and howls",
    "24_golovin_cell": "Sergei Golovin, fair and bearded, stands in his stone cell beside the cot",
    "25_parents_visit": "In the visiting room Sergei’s old father and mother come to him, a soldier by the wall",
    "26_parents_silence": "Across a plain table the mother, the father and Sergei sit and stand in silence",
    "27_parents_parting": "The father holds his son at parting while the mother stands weeping to one side",
    "28_kashirin_mother": "Vasily’s mother in black stands beside her son in the visiting room",
    "29_mother_garden": "A mother in black sits on a bench in a bare winter garden by a prison wall",
    "30_belltower": "A night sky with birds and a lit clock tower above a dark wall",
    "31_tanya_cell": "Tanya sits on her cot in the moonlit cell, one hand to her breast",
    "32_musya_pacing": "Musya walks in her cell in the grey light of the barred window",
    "33_musya_immortal": "Musya stands in a blaze of rays from the window, small dim figures at either side",
    "34_musya_werner_road": "Musya and Werner, pale in the moonlight, walk on a night road lined with lamps",
    "35_musya_music": "Musya sits on her cot, the window glowing with warm light and music in the air",
    "36_musya_birds": "Musya sits on the cot against a night city with lit windows and flocks of white birds",
    "37_sergei_breakfast": "Sergei, Werner and Tanya at a table with a samovar in the morning light",
    "38_sergei_gymnastics": "Sergei in his shirt does his morning exercises with raised arms in the cell",
    "39_sergei_night": "Sergei sits on the cot at night, his head bowed under the moonlit window",
    "40_sergei_shadow": "Sergei with raised arm by the wall lamp, a huge shadow of him on the wall",
    "41_vasily_pacing": "Vasily stands in the cell, a dark shape behind him, a lamp on the wall",
    "42_vasily_furniture": "In a dark room the furniture looks back with small round eyes at Vasily",
    "43_vasily_prayer": "Vasily stands before a glowing icon on the cell wall",
    "44_werner_cell": "Werner sits quietly on a stool in the cell at night",
    "45_werner_chess": "Werner stands before a great chessboard laid out in the dim cell",
    "46_werner_vision": "A man stands with raised arms on the peak of a dark mountain between a sunlit blue sea and a violet one",
    "47_waiting_room": "The five wait in a stone hall under arches, a gendarme and a soldier by the door",
    "48_werner_musya": "Werner and Musya reach their hands to each other in a burst of light",
    "49_courtyard_thaw": "A snowy night courtyard with two dark carriages and soldiers beneath a lamp",
    "50_carriage_two": "Werner, Yanson and a gendarme ride in a dark carriage",
    "51_station_platform": "A night station: soldiers and the five in grey on the platform, a train waiting",
    "52_railcar_tsiganok": "Inside the railway car under a lamp, Tsiganok, Werner, Musya and the others sit among their guards",
    "53_train_night": "A train with lit windows crosses the snowy plain under the moon",
    "54_railcar_cigarette": "Yanson smokes a cigarette in the railcar among Sergei, Tanya and Werner",
    "55_forest_road": "A column of dark figures walks with lanterns between bare winter trees",
    "56_clearing_sea": "In a clearing two dark figures stand beside a white wall, lanterns and a distant frame in the snow, soldiers waiting",
    "57_dark_lantern": "In a pool of lamplight two hands hold a sheet of paper, dark figures in the background",
    "58_musya_tsiganok": "Tsiganok and Musya stand side by side among bare trees in the cold dawn",
    "59_dawn_soldiers": "Tanya stands among soldiers with rifles in the pale light of dawn among the bare trees",
    "60_sunrise_galosh": "A pale sunrise over a snowy field; in the snow a single galosh lies, a cart far away",
}
D = [[0.5, 0.55], [0.3, 0.62], [0.72, 0.6]]
FOCUS = {n: D for n in ALT}
FX = {"05_minister_window": "flicker", "04_minister_armchair": "flicker", "11_janson_sleigh": "snow", "12_janson_gallop": "snow", "13_farm_night": "snow",
      "29_mother_garden": "snow", "49_courtyard_thaw": "rain", "55_forest_road": "snow", "56_clearing_sea": "snow", "59_dawn_soldiers": "snow", "58_musya_tsiganok": "snow",
      "53_train_night": "snow", "47_waiting_room": "flicker", "43_vasily_prayer": "flicker", "17_janson_night": "flicker", "23_tsiganok_howl": "flicker"}

SRC_EN = ("Russian text from lib.ru (the Moshkov library, the text after Andreyev’s Collected Works), compared word for word with a copy on ru.wikisource.org; "
          "five misprints of the copy were not taken over and the readings of lib.ru were kept. The story has twelve numbered chapters and a dedication to Leo Tolstoy; the chapter titles were made for this edition. "
          "The English translation was made for this edition, paragraph for paragraph.")
SRC_RU = ("Текст из библиотеки lib.ru (по Собранию сочинений Андреева), сверенный слово в слово с копией в русской Викитеке; пять опечаток копии не перенесены. "
          "В рассказе двенадцать пронумерованных глав и посвящение Л. Н. Толстому; названия глав сделаны для этого издания. Перевод на английский сделан для этого издания, абзац за абзацем.")

rows = json.load(open("The_Seven_Who_Were_Hanged_voice_script.json"))
byid = {r["id"]: r for r in rows}
scenes = json.load(open("scenes.json"))
first_para = {}
for s in scenes:
    first_para.setdefault(s["art"], (byid[s["id"]]["part"], byid[s["id"]]["paragraph"]))


def fig(art, cap, cap_ru):
    part, p = first_para[art]
    return {"part": part, "after": max(1, p - 1), "art": art, "caption": cap, "caption_ru": cap_ru}


ART = {"I": "01_minister_report", "II": "07_courtroom_window", "III": "11_janson_sleigh", "IV": "19_tsiganok_court", "V": "25_parents_visit", "VI": "29_mother_garden",
       "VII": "33_musya_immortal", "VIII": "38_sergei_gymnastics", "IX": "42_vasily_furniture", "X": "46_werner_vision", "XI": "53_train_night", "XII": "59_dawn_soldiers"}
FIGS = [fig("04_minister_armchair", "The minister alone", "Министр один"), fig("22_tsiganok_market", "Tsiganok in the market", "Цыганок на базаре"),
        fig("26_parents_silence", "Parents and son", "Родители и сын"), fig("34_musya_werner_road", "Musya and Werner", "Муся и Вернер"),
        fig("45_werner_chess", "Werner’s chessboard", "Шахматная доска Вернера"), fig("52_railcar_tsiganok", "The railway car", "Вагон"), fig("55_forest_road", "The forest road", "Лесная дорога")]
FIGS = [f for f in FIGS if f["art"] not in ART.values()]

B = {
    "slug": "the-seven-who-were-hanged",
    "prefix": "The_Seven_Who_Were_Hanged",
    "lang": "en",
    "title": "The Seven Who Were Hanged",
    "author": "Leonid Andreyev",
    "author_ru": "Леонид Андреев",
    "year": 1908,
    "title_original": "Рассказ о семи повешенных",
    "publication_note": "written in 1908 and first published in 1908; dedicated to Leo Tolstoy. A story about five young revolutionaries and two criminals waiting for execution",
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
        ["Minister", "the high official who is told of the plot against his life; the story never names him. The attempt on him is stopped by the police."],
        ["Yanson, Tsiganok", "the two condemned who are not revolutionaries: Yanson, an Estonian farm-hand, and Tsiganok (‘the Gypsy’), a robber who has killed."],
        ["Terrorists", "the five young people (Sergei, Musya, Werner, Vasily and Tanya) condemned for planning to kill the minister with bombs."],
        ["N.N.", "the writer’s placeholder for a name the story does not give; the original has two letters, shown here as ‘N.N.’."],
        ["District military court", "a military court of the time that tried the terrorists, Yanson and Tsiganok quickly and in secret; its death sentences were carried out within days or weeks."],
        ["Galosh", "a rubber overshoe worn over a boot; one of them is left behind in the last scene."],
        ["Tolstoy", "Leo Tolstoy, to whom the story is dedicated, argued against the death penalty."],
        ["verst", "an old Russian measure of distance, about a kilometre."]],
    "thumb_art": "56_clearing_sea",
    "thumb_position": "50% 60%",
    "thumb_sub": "A STORY<br>FULL-CAST AUDIOBOOK",
    "cover_bg": ["#0c0a14", "#1c1830"],
    "summary": "Seven people wait for the day of their execution: five young revolutionaries and two common criminals. A famous, dark story about fear, courage and the value of human life. For mature listeners: state executions and terrorism.",
    "site_description": "A minister is told that he is to be killed by bombs, and the plotters are caught. The court sentences five young revolutionaries and two criminals, an Estonian farm-hand and a robber, to death by hanging. For days they wait, each in their own way: Sergei Golovin, Musya, Werner, Vasily, Tanya, Yanson, Tsiganok. Then they are taken to the place of execution. Andreyev’s 1908 story, dedicated to Tolstoy, is one of the great Russian works against the death penalty. It deals with state executions and terrorism and is for a mature audience.",
    "tags": ["Andreyev", "Leonid Andreyev", "The Seven Who Were Hanged", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "short story", "public domain", "English audiobook"],
    "hashtags": "#Andreyev #audiobook #classicliterature #russianliterature #publicdomain #mature",
    "episodes": [
        {"title": "The Verdict", "from_part": "I", "to_part": "III", "thumb_art": "07_courtroom_window",
         "blurb": "A minister is warned of a bomb plot against him; the plotters are caught and tried, and five young revolutionaries are sentenced to hang. Two weeks earlier the same court has condemned Yanson, an Estonian farm-hand who stabbed his master.",
         "title_ru": "Приговор",
         "blurb_ru": "Министра предупреждают о готовящемся покушении; заговорщиков ловят и судят, пятеро молодых революционеров приговорены к повешению. За две недели до них тот же суд приговорил Янсона, эстонского батрака, ударившего хозяина ножом."},
        {"title": "The Waiting", "from_part": "IV", "to_part": "VII", "thumb_art": "25_parents_visit",
         "blurb": "Tsiganok, a robber and murderer, is condemned by the same court. The five are told they will hang on Friday at dawn; Sergei and Vasily see their families for the last time, and the others wait in their cells.",
         "title_ru": "Ожидание",
         "blurb_ru": "Тот же суд приговаривает разбойника и убийцу Цыганка. Пятерым ясно, что казнь будет в пятницу на рассвете; Сергей и Василий в последний раз видятся с родными, остальные ждут в камерах."},
        {"title": "Alone with Death", "from_part": "VIII", "to_part": "X", "thumb_art": "46_werner_vision",
         "blurb": "Sergei, Vasily and Werner, each alone in a cell, spend the last day and night before the execution in their own way.",
         "title_ru": "Наедине со смертью",
         "blurb_ru": "Сергей, Василий и Вернер, каждый один в своей камере, проводят последние сутки перед казнью по-своему."},
        {"title": "The Last Road", "from_part": "XI", "to_part": "XII", "thumb_art": "56_clearing_sea",
         "blurb": "At night the seven are taken by carriage and train to a wood by the sea. At dawn, by the light of lanterns, they are led to the gallows two by two, the last one alone, and hanged.",
         "title_ru": "Последняя дорога",
         "blurb_ru": "Ночью семерых везут в каретах и поездом в лес у моря. На рассвете, при свете фонарей, их ведут на виселицу по двое, последнюю одну, и вешают."}],
    "ru": {
        "title": "Рассказ о семи повешенных",
        "author": "Леонид Андреев",
        "names": dict(zip(K, RU)),
        "note": "Рассказ 1908 года, посвящённый Л. Н. Толстому. Издание для чтения с оригинальными иллюстрациями. Тема: смертная казнь и терроризм; для взрослых читателей.",
        "source_note": SRC_RU,
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия глав и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Министру сообщают, что на него готовится покушение; заговорщиков арестовывают и судят. К повешению приговорены пятеро молодых революционеров и двое уголовных: эстонский батрак Янсон и разбойник Цыганок. Несколько дней они ждут казни, каждый по-своему: Сергей Головин, Муся, Вернер, Василий, Таня, Янсон, Цыганок. Рассказ 1908 года, посвящённый Толстому, — одно из самых сильных русских выступлений против смертной казни. Тема: казнь и терроризм; для взрослой аудитории.",
        "thumb_sub": "РАССКАЗ<br>АУДИОКНИГА ПО РОЛЯМ",
        "hashtags": "#Андреев #аудиокнига #русскаяклассика #общественноедостояние #18плюс",
        "tags": ["Андреев", "Леонид Андреев", "Рассказ о семи повешенных", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "слушать книгу"],
    },
}
used = {s["art"] for s in scenes}
assert used == set(NAMES) == set(ALT) == set(FOCUS), (used ^ set(NAMES), set(ALT) ^ used)
assert set(B["art"].values()) <= used and set(FX) <= used and {f["art"] for f in B["figures"]} <= used
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures,", len(FIGS), "figures")
