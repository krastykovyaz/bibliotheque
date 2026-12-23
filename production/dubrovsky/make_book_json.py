#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json and the row table (build_inputs.py); picture names from make_art.py."""
import json
from make_art import NAMES

K = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII", "XVIII", "XIX"]
EN = ["Two Neighbours", "The Lawsuit", "The Young Guardsman Comes Home", "Troekurov’s Remorse", "The Funeral and the Court", "The Fire", "The Robbers", "The French Tutor", "The Feast at Pokrovskoye",
      "The Night in the Dark Wing", "The Road and the Ten Thousand", "The Arbour", "Prince Vereisky", "The Betrothal", "The Hollow Oak", "The Prince’s Letter", "The Boy Sasha", "The Wedding", "The Robbers’ Camp"]
RU = ["Два соседа", "Тяжба", "Возвращение гвардейца", "Раскаяние Троекурова", "Похороны и приказные", "Пожар", "Разбойники", "Французский учитель", "Праздник в Покровском",
      "Ночь в тёмном флигеле", "Дорога и десять тысяч", "Беседка", "Князь Верейский", "Сговор", "Дупло", "Письмо князя", "Мальчик Саша", "Венчание", "Разбойничий стан"]

ALT = {
    "01_troekurov_manor": "The great manor of Troekurov on a bright day: a stout landowner on the terrace and his hounds on the lawn",
    "02_two_neighbours": "Two old friends at a table in a candle-lit room: the loud Troekurov and the quiet Andrei Dubrovsky",
    "03_kennel": "The kennel of Pokrovskoye: hounds in their pens, Troekurov among them and a huntsman beside him",
    "04_the_letter": "In the study Troekurov and his clerk Shabashkin bend over a desk and a letter by lamplight",
    "05_shabashkin": "The thin clerk Shabashkin shows Troekurov papers across a table, scratching out a plan",
    "06_petitions": "Shabashkin and another clerk at a desk heaped with petitions and legal papers",
    "07_courtroom": "The district court: judges behind a long table under the emblem, old Dubrovsky standing with his papers",
    "08_decree_paper": "A clerk holds up the decree with its red seal before old Dubrovsky",
    "09_deed_of_sale": "In a records office old Dubrovsky reads a deed of sale on a desk, the clerks beside him",
    "10_the_judgment": "The judges read out the decision; Troekurov stands pleased, Dubrovsky stunned",
    "11_dubrovsky_outburst": "Old Dubrovsky starts up in the courtroom with a wild gesture, Troekurov and the judges turning to him",
    "12_nanny_dictates": "Nurse Yegorovna dictates a letter by lamplight while a servant waits",
    "13_petersburg_officers": "Vladimir, a young guardsman, with his fellow officers at a table in Petersburg, a letter before them",
    "14_post_road_anton": "A coach on the high road at dusk with the old coachman Anton and Vladimir on his way home",
    "15_kistenyovka_return": "Vladimir comes home to Kistenyovka in a coach; the old servants gather at the gate",
    "16_troekurov_remorse": "Troekurov sits alone at night in his study, troubled by what he has done",
    "17_old_dubrovsky_stroke": "Old Dubrovsky lies in bed at night, Vladimir and the nurse at his side, a candle burning",
    "18_funeral_procession": "A funeral procession from the manor to the church: the coffin on a cart, peasants following in black",
    "19_funeral_dinner": "The funeral dinner in the hall; the mourners at the long table and Vladimir in black",
    "20_ravine_stream": "A wooded ravine with a stream; Vladimir stands by his horse and a peasant watches",
    "21_court_arrives": "The court officials arrive in carts at Kistenyovka while the peasants and Arkhip stand grim",
    "22_portrait_of_mother": "Vladimir alone in the house before the portrait of his mother, a candle burning",
    "23_arkhip_with_the_axe": "At night in the hall Arkhip the blacksmith crouches with an axe while Vladimir confronts him",
    "24_night_yard": "A moonlit night in the yard of the old manor: Vladimir and the blacksmith Arkhip",
    "25_the_burning_house": "The old Dubrovsky house on fire in the night: flames and sparks, small figures of peasants standing far off",
    "26_burnt_ruins": "The charred ruins of the manor in the grey morning, peasants standing among the blackened chimneys",
    "27_robbers_on_the_road": "Robbers stop a coach on the forest road at dusk",
    "28_masha_library": "Masha sits reading among the shelves of her father’s library",
    "29_french_tutor": "The new French tutor in Troekurov’s hall with Masha and Troekurov listening",
    "30_bear_baiting": "A tame bear in the yard of Pokrovskoye with hounds and Troekurov looking on",
    "31_bear_room": "At night in the tutor’s room a bear stands up; the tutor faces it with a pistol",
    "32_church_festival": "A church festival at Pokrovskoye: the crowd in bright dress before the white church",
    "33_great_dinner": "The great dinner at Troekurov’s: the guests at a long table under candles",
    "34_dinner_talk": "Table talk at Troekurov’s dinner; the host, the tutor and the fat Spitsyn",
    "35_anna_story": "At the dinner old Anna Savishna tells her tale while the ladies listen",
    "36_false_general": "Troekurov’s guests hear the tale of a fraud who passed himself off as a general",
    "37_captain_reads": "The police captain reads aloud from a paper before Troekurov and his guests",
    "38_misha_toast": "A toast at the table with raised glasses; Troekurov and the tutor in the middle",
    "39_the_ball": "The ball at Pokrovskoye: dancers under candles, a piano at the side",
    "40_spitsyn_asks": "The stout Spitsyn speaks to the French tutor at the ball while Troekurov listens",
    "41_dark_wing": "The dark wing of Troekurov’s house at night; Spitsyn creeps along with one window lit",
    "42_post_station": "A post station on the road in grey weather: coaches, horses and a traveller",
    "43_officer_and_frenchman": "In the post-house room a young traveller talks with a Frenchman by candlelight",
    "44_ten_thousand": "At the table, a casket of money between the traveller and the Frenchman",
    "45_new_tutor": "Troekurov takes the new tutor to Masha in the library",
    "46_the_note": "Masha in the garden finds a note, the little arbour behind her",
    "47_arbour": "In the garden arbour under green leaves the tutor tells Masha his secret",
    "48_search_for_tutor": "Troekurov’s men search the grounds with lanterns at dusk",
    "49_prince_visits": "Prince Vereisky visits Troekurov; Masha stands between them",
    "50_carriage_ruins": "Troekurov drives Masha past the burnt ruins of the Dubrovsky house",
    "51_arbatovo": "The estate of Arbatovo on a bright day; Troekurov, Masha and Prince Vereisky outside",
    "52_betrothal": "Masha stands pale as her father and the old prince settle her betrothal",
    "53_moonlit_meeting": "Masha and Dubrovsky meet in the moonlit garden by the fence",
    "54_hollow_oak": "A hollow oak at night; Masha leans over it and a boy stands by",
    "55_princes_letter": "Troekurov reads the prince’s letter at his desk while Masha waits",
    "56_pleading": "Masha kneels and pleads with her father in the lamplit room",
    "57_sasha_window": "The boy Sasha at a window of the manor looking out at the yard",
    "58_boys_wrestle": "Two boys wrestle on the grass before the house, a dog watching",
    "59_questioning_the_boy": "Troekurov questions the small boy at his desk, the clerk standing by",
    "60_captain_and_boy": "The police captain with soldiers and the boy on the road beside a cart",
    "61_mitya_runs_home": "The boy Mitya runs along the village road at dusk with a dog at his heels",
    "62_the_wedding": "The wedding in the church at night: the bride in white, the old prince and the priest before the icon",
    "63_stopped_carriage": "The wedding carriage stopped in a dark forest road by robbers, Vladimir in the road",
    "64_robbers_camp": "The robbers’ camp in the forest at night round a fire",
    "65_the_rampart": "Vladimir on the rampart of the camp, the robbers at their posts in the moonlight",
    "66_leader_departs": "At dawn the robbers part with their leader on the forest road",
}
D = [[0.5, 0.55], [0.3, 0.62], [0.72, 0.6]]
FOCUS = {n: D for n in NAMES}
FOCUS.update({
    "01_troekurov_manor": [[0.75, 0.62], [0.4, 0.5], [0.2, 0.75]], "03_kennel": [[0.52, 0.65], [0.2, 0.7], [0.8, 0.65]], "25_the_burning_house": [[0.48, 0.5], [0.35, 0.35], [0.7, 0.8]],
    "26_burnt_ruins": [[0.5, 0.6], [0.2, 0.75], [0.85, 0.8]], "30_bear_baiting": [[0.35, 0.7], [0.75, 0.75], [0.85, 0.65]], "31_bear_room": [[0.3, 0.7], [0.55, 0.65], [0.65, 0.5]],
    "53_moonlit_meeting": [[0.36, 0.65], [0.6, 0.65], [0.8, 0.2]], "62_the_wedding": [[0.5, 0.3], [0.4, 0.7], [0.62, 0.7]], "64_robbers_camp": [[0.5, 0.8], [0.2, 0.7], [0.75, 0.65]],
    "27_robbers_on_the_road": [[0.4, 0.75], [0.75, 0.7], [0.15, 0.7]], "46_the_note": [[0.45, 0.65], [0.5, 0.35], [0.8, 0.8]],
})
FX = {"12_nanny_dictates": "flicker", "04_the_letter": "flicker", "16_troekurov_remorse": "flicker", "17_old_dubrovsky_stroke": "flicker", "22_portrait_of_mother": "flicker",
      "23_arkhip_with_the_axe": "flicker", "25_the_burning_house": "flicker", "31_bear_room": "flicker", "33_great_dinner": "flicker", "35_anna_story": "flicker", "39_the_ball": "flicker",
      "44_ten_thousand": "flicker", "55_princes_letter": "flicker", "56_pleading": "flicker", "62_the_wedding": "flicker", "64_robbers_camp": "flicker", "48_search_for_tutor": "flicker",
      "14_post_road_anton": "snow" if False else "flicker"}
del FX["14_post_road_anton"]

SRC_EN = ("Russian text from ru.wikisource.org (after the ten-volume Collected Works, Moscow, 1959-62), compared word for word with lib.ru; the two copies agree, and no change was made to the text. "
          "The two volumes and the numbered chapters are kept as published. The novel is unfinished: Pushkin left it in 1833 and it was first printed in 1841, after his death; "
          "the last chapter breaks off in a manuscript gap. Chapter titles were made for this edition. The English translation was made for this edition, paragraph for paragraph.")
SRC_RU = ("Текст из русской Викитеки (по десятитомному Собранию сочинений, М., 1959-62), сверенный слово в слово с lib.ru; тексты совпали, в текст изменений не вносилось. "
          "Два тома и нумерованные главы сохранены как в издании. Роман не окончен: Пушкин оставил его в 1833 году, впервые он напечатан в 1841-м, после смерти автора; "
          "последняя глава обрывается на пропуске в рукописи. Названия глав сделаны для этого издания. Перевод на английский сделан для этого издания, абзац за абзацем.")

rows = json.load(open("Dubrovsky_voice_script.json"))
byid = {r["id"]: r for r in rows}
scenes = json.load(open("scenes.json"))
first_para = {s["art"]: (byid[s["id"]]["part"], byid[s["id"]]["paragraph"]) for s in scenes}


def fig(art, cap, cap_ru):
    part, p = first_para[art]
    return {"part": part, "after": max(1, p), "art": art, "caption": cap, "caption_ru": cap_ru}


ART = {"I": "01_troekurov_manor", "II": "07_courtroom", "III": "15_kistenyovka_return", "IV": "17_old_dubrovsky_stroke", "V": "18_funeral_procession", "VI": "25_the_burning_house",
       "VII": "27_robbers_on_the_road", "VIII": "31_bear_room", "IX": "33_great_dinner", "X": "41_dark_wing", "XI": "44_ten_thousand", "XII": "47_arbour", "XIII": "51_arbatovo",
       "XIV": "52_betrothal", "XV": "53_moonlit_meeting", "XVI": "56_pleading", "XVII": "59_questioning_the_boy", "XVIII": "62_the_wedding", "XIX": "64_robbers_camp"}
FIGS = [fig("03_kennel", "The kennel", "Псарня"), fig("10_the_judgment", "The judgment", "Решение суда"), fig("22_portrait_of_mother", "The portrait of his mother", "Портрет матери"),
        fig("30_bear_baiting", "The bear", "Медведь"), fig("39_the_ball", "The ball", "Бал"), fig("54_hollow_oak", "The hollow oak", "Дупло старого дуба"),
        fig("63_stopped_carriage", "The wedding carriage stopped", "Остановленная карета"), fig("66_leader_departs", "The leader departs", "Атаман прощается")]
FIGS = [f for f in FIGS if f["art"] not in ART.values()]

B = {
    "slug": "dubrovsky",
    "prefix": "Dubrovsky",
    "lang": "en",
    "title": "Dubrovsky",
    "author": "Alexander Pushkin",
    "author_ru": "Александр Пушкин",
    "year": 1833,
    "title_original": "Дубровский",
    "publication_note": "written in 1832-33, left unfinished and first published in 1841, four years after the author’s death; based on the true story of the Belarusian nobleman Ostrovsky",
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
        ["Kirila Petrovich Troekurov", "a rich, overbearing landowner of Catherine’s time; everyone in the district fears him, and his word is law."],
        ["Pokrovskoye, Kistenyovka", "Troekurov’s estate and the small Dubrovsky estate next to it, with its peasants (the ‘souls’)."],
        ["soul, serf", "a peasant bound to the land and to his master; estates were counted by the number of ‘souls’. Dubrovsky’s lands carry about seventy of them."],
        ["court clerk, ‘inkpot’", "the low-paid officials of the district court, who lived on bribes and favours; Shabashkin is one."],
        ["guardsman", "an officer of the elite Guards regiment in Petersburg; Vladimir serves as a cornet there."],
        ["cornet", "the lowest officer rank in the cavalry, here in the Guards."],
        ["ispravnik", "the district police captain, who executes the court’s orders."],
        ["tutor, outchitel", "a hired teacher in a noble house; the French ones were often impostors, as the story shows."],
        ["troika", "a carriage drawn by three horses abreast, the usual means of fast travel in winter and summer."],
        ["verst", "an old Russian measure of distance, about a kilometre."],
        ["rouble", "the Russian coin; ten thousand roubles was a large fortune for a country gentleman."],
        ["Lieutenant-General, Prince Vereisky", "an old, rich dignitary who has lived abroad and wants to marry Masha; a fictional figure."]],
    "thumb_art": "25_the_burning_house",
    "thumb_position": "50% 55%",
    "thumb_sub": "A NOVEL<br>FULL-CAST AUDIOBOOK",
    "cover_bg": ["#1c0e12", "#0c0a10"],
    "summary": "When a rich bully takes his neighbour’s estate by a crooked lawsuit, the old man dies of the blow and his son Vladimir, a young guardsman, burns the house down and goes into the forests as a robber. Then he falls in love with the tyrant’s daughter.",
    "site_description": "Two old friends, one rich and loud, the other poor and proud, fall out over a servant’s quarrel. The rich man, Troekurov, has a clerk build a case that takes Andrei Dubrovsky’s estate, and the old man’s mind and heart give way. His son Vladimir comes home from Petersburg, sets fire to the house as the court officers sleep inside, and takes to the woods with his serfs. Soon the robber Dubrovsky is the terror of the district. Yet he has gone to Troekurov’s own house disguised as a French tutor, and there he meets Masha, Troekurov’s daughter. Pushkin’s unfinished adventure story of 1833, in two volumes and nineteen chapters.",
    "tags": ["Pushkin", "Alexander Pushkin", "Dubrovsky", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "novel", "adventure", "public domain", "English audiobook"],
    "hashtags": "#Pushkin #Dubrovsky #audiobook #classicliterature #russianliterature #publicdomain",
    "episodes": [
        {"title": "Two Neighbours", "from_part": "I", "to_part": "V", "thumb_art": "01_troekurov_manor",
         "blurb": "Troekurov and old Dubrovsky are friends until one careless word. A lawsuit takes the Dubrovsky estate, the old man collapses, and his son Vladimir comes home from Petersburg to bury his father and meet the court.",
         "title_ru": "Два соседа",
         "blurb_ru": "Троекуров и старик Дубровский дружат, пока не вырывается одно неосторожное слово. Тяжба отнимает у Дубровских имение, старик падает без сил, а сын Владимир возвращается из Петербурга, чтобы похоронить отца и встретить суд."},
        {"title": "The Fire and the Tutor", "from_part": "VI", "to_part": "XI", "thumb_art": "25_the_burning_house",
         "blurb": "The house burns, Vladimir and his men vanish into the forest, and a French tutor arrives at Troekurov’s. A bear in a bedroom, a ball, a dinner of tales, and a long night on the road end the second part.",
         "title_ru": "Пожар и учитель",
         "blurb_ru": "Дом горит, Владимир и его люди уходят в лес, а к Троекурову приезжает французский учитель. Медведь в спальне, бал, обед с рассказами и долгая ночь в пути завершают вторую часть."},
        {"title": "The Wedding", "from_part": "XII", "to_part": "XIX", "thumb_art": "62_the_wedding",
         "blurb": "The tutor’s secret is out, an old prince asks for Masha’s hand, and a note is left in a hollow oak. Then comes the wedding, the stopped carriage, and the robbers’ camp in the forest.",
         "title_ru": "Венчание",
         "blurb_ru": "Тайна учителя раскрыта, старый князь просит руки Маши, а в дупле дуба оставлена записка. Затем венчание, остановленная карета и разбойничий стан в лесу."}],
    "ru": {
        "title": "Дубровский",
        "author": "Александр Пушкин",
        "names": dict(zip(K, RU)),
        "note": "Роман 1832-33 годов, не оконченный; впервые напечатан в 1841 году. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU,
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия глав и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Два старых приятеля, богатый и шумный Троекуров и бедный гордый Андрей Дубровский, ссорятся из-за слуги. Подьячий Шабашкин строит дело, и имение Дубровского переходит к Троекурову; старик не переживает удара. Его сын Владимир, молодой гвардеец, возвращается из Петербурга, поджигает дом, в котором ночуют приказные, и уходит в леса с крестьянами. Скоро имя разбойника Дубровского наводит страх на всю губернию. Но он сам поселяется в доме Троекурова под видом французского учителя и там встречает Машу, дочь своего врага. Неоконченный роман Пушкина, два тома, девятнадцать глав.",
        "thumb_sub": "РОМАН<br>АУДИОКНИГА ПО РОЛЯМ",
        "hashtags": "#Пушкин #Дубровский #аудиокнига #русскаяклассика #общественноедостояние",
        "tags": ["Пушкин", "Александр Пушкин", "Дубровский", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "роман", "приключения", "общественное достояние"],
    },
}
used = {s["art"] for s in scenes}
assert used == set(NAMES) == set(ALT) == set(FOCUS), (used ^ set(NAMES), set(ALT) ^ used)
assert set(B["art"].values()) <= used and set(FX) <= used and {f["art"] for f in B["figures"]} <= used
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures,", len(FIGS), "figures")
