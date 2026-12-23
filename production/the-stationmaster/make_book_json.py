#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json (build_inputs.py)."""
import json
from make_art import PICTURES

P = "The_Stationmaster"
K = ["I", "II", "III"]
EN = ["The Station", "Samson Vyrin's Tale", "The Grave"]
RU = ["Станция", "Рассказ Самсона Вырина", "Могила"]
PRODIGAL = ["04_prodigal_1", "05_prodigal_2", "06_prodigal_3", "07_prodigal_4", "08_prodigal_5"]
ALT = {
    "01_post_station": "A post station at sunset: a bearded traveller in a blue coat shakes his fist at a small stationmaster in a green coat before the log house, a courier's three horses wait by a striped verst post",
    "02_road_rain": "A young traveller in a cart in pouring rain on the post road, the station and a striped verst post ahead",
    "03_station_room": "The stationmaster's room: Dunya in a blue sarafan, her father in a green coat with three medals, the narrator, and five small framed prints of the prodigal son on the wall above a whitewashed stove and a bed with a motley curtain",
    "04_prodigal_1": "German print, the first of five: a father in a nightcap and dressing-gown blesses his son, who takes a bag of money, before the family house",
    "05_prodigal_2": "German print, the second: the young man at a table with false friends and women in bright dresses, glasses raised",
    "06_prodigal_3": "German print, the third: the ruined youth in rags and a three-cornered hat among pigs, looking sad",
    "07_prodigal_4": "German print, the fourth: the father runs out to meet his son, who kneels in rags with raised hands",
    "08_prodigal_5": "German print, the fifth: a cook kills the fatted calf and the elder brother asks a servant about the rejoicing, the house hung with festive lights",
    "09_tea": "Dunya brings a tray with tea to the table where the young traveller and her father sit by the samovar",
    "10_entry_farewell": "In the dark entry Dunya stands before the young traveller, her father waving behind them, the sunny yard with the cart and horse in the open door",
    "11_vyrin_old": "The same room years later, shabby and dusty, no flowers on the sill: the old stationmaster sleeps on a bench under a sheepskin while the traveller stands by",
    "12_punch": "By candlelight the old stationmaster, white-haired and talkative, sits at the table with the traveller over glasses of punch",
    "13_hussar_arrives": "A winter night: a young hussar in a greatcoat and tall fur cap raises his whip, Dunya sews by the stove, her father stands with a book",
    "14_hussar_ill": "The hussar lies feigning illness on the bench while the stationmaster spreads his hands and Dunya wrings hers, snow outside the window",
    "15_sickbed": "Dunya sits with her sewing by the hussar's bed with a vinegar-soaked kerchief on his head, the doctor feels his pulse and the stationmaster looks on",
    "16_kibitka": "Sunday morning: the hussar hands Dunya towards his kibitka, her father waves from his doorway, a village church far off",
    "17_church": "The village church after the service: candles, the sexton, two old women, the priest, and the stationmaster searching for his daughter",
    "17b_vyrin_bed": "The stationmaster in a fever in the same bed, a candle on a stool beside him",
    "18_on_foot": "The old stationmaster walks the autumn road with a staff and a bundle, the spires of Petersburg on the horizon",
    "19_antechamber": "In Captain Minsky's antechamber a servant cleans a boot while the old stationmaster waits with his cap in his hands",
    "20_minsky_study": "Minsky in a dressing-gown and red skullcap listens in his study to the old stationmaster who pleads with clasped hands",
    "21_banknotes": "On a Petersburg street the old stationmaster has thrown the banknotes down and stamps on them, while a young man jumps into a cab",
    "22_liteinaya": "Evening on the Liteinaya: the stationmaster questions Minsky's coachman beside a droshky before a lit three-storeyed house",
    "23_dunya_room": "In a rich room Dunya in a blue dress sits on the arm of Minsky's chair, and the old stationmaster stands in the dark doorway",
    "24_vyrin_alone": "Alone in his shabby station room, the old stationmaster sits by a single candle",
    "25_autumn_road": "An autumn road with falling red and yellow leaves, the narrator's cart and horses, the old posting house at the edge of the village",
    "26_vanka": "A ragged red-haired boy, Vanka, leads the narrator along the path out of the village at sunset",
    "27_lady_carriage": "A beautiful lady in a dark hat beside a great carriage drawn by six horses, her three children at the windows, a black pug at her feet, and the boy watching",
    "28_graveyard": "A bare cemetery of wooden crosses under a grey sky: the boy on a heap of sand beside a black cross with a brass icon, the narrator with bowed head",
    "29_lady_on_grave": "Seen from behind a fence by the boy: far off, a lady in dark clothes lies on the stationmaster's grave, her carriage waiting",
    "plate_prodigal": "The five German prints of the prodigal son in gilt frames: the blessing, the revelry, the swine, the return, the fatted calf",
}
FOCUS = {
    "01_post_station": [[.33, .55], [.45, .45], [.8, .6]], "02_road_rain": [[.17, .55], [.4, .6], [.78, .45]],
    "03_station_room": [[.42, .55], [.65, .55], [.45, .15]], "04_prodigal_1": [[.3, .55], [.5, .55], [.77, .4]],
    "05_prodigal_2": [[.5, .55], [.3, .6], [.75, .6]], "06_prodigal_3": [[.45, .55], [.8, .8], [.5, .2]],
    "07_prodigal_4": [[.35, .55], [.6, .55], [.8, .3]], "08_prodigal_5": [[.2, .7], [.5, .7], [.75, .4]],
    "09_tea": [[.45, .7], [.28, .7], [.65, .7]], "10_entry_farewell": [[.5, .75], [.18, .75], [.85, .55]],
    "11_vyrin_old": [[.25, .62], [.72, .78], [.7, .2]], "12_punch": [[.48, .7], [.35, .75], [.67, .75]],
    "13_hussar_arrives": [[.74, .8], [.5, .75], [.2, .78]], "14_hussar_ill": [[.55, .7], [.25, .8], [.6, .62]],
    "15_sickbed": [[.5, .55], [.3, .8], [.8, .85]], "16_kibitka": [[.4, .75], [.15, .75], [.75, .8]],
    "17_church": [[.5, .4], [.75, .7], [.15, .8]], "17b_vyrin_bed": [[.45, .55], [.8, .75], [.3, .45]],
    "18_on_foot": [[.47, .92], [.3, .42], [.55, .6]], "19_antechamber": [[.35, .88], [.85, .8], [.5, .3]],
    "20_minsky_study": [[.35, .9], [.65, .88], [.2, .4]], "21_banknotes": [[.4, .9], [.82, .9], [.3, .4]],
    "22_liteinaya": [[.3, .9], [.6, .4], [.75, .82]], "23_dunya_room": [[.55, .85], [.1, .85], [.85, .3]],
    "24_vyrin_alone": [[.45, .75], [.46, .65], [.8, .5]], "25_autumn_road": [[.3, .75], [.55, .8], [.8, .65]],
    "26_vanka": [[.35, .85], [.2, .85], [.85, .62]], "27_lady_carriage": [[.62, .8], [.3, .55], [.85, .88]],
    "28_graveyard": [[.55, .65], [.25, .85], [.7, .85]], "29_lady_on_grave": [[.63, .7], [.16, .88], [.9, .67]]}
FX = {"02_road_rain": "rain", "25_autumn_road": "leaves", "12_punch": "flicker", "24_vyrin_alone": "flicker", "17_church": "flicker", "17b_vyrin_bed": "flicker"}

SRC_EN = ("Russian text from ru.wikisource.org (after the Russian Virtual Library edition, 1959), compared word for word with az.lib.ru (the two differ only in "
          "spelling; no text fix was needed). The author does not divide the tale: the three parts and their titles were made for this edition. "
          "The English translation was made for this edition.")
SRC_RU = ("Текст из русской Викитеки (по изданию РВБ, 1959), сверен слово в слово с az.lib.ru (различия только в орфографии, исправлений в тексте не потребовалось). "
          "У автора повесть не делится на части: три части и их названия сделаны для этого издания.")

scenes = json.load(open("scenes.json"))
B = {
    "slug": "the-stationmaster",
    "prefix": P,
    "lang": "en",
    "title": "The Stationmaster",
    "author": "Alexander Pushkin",
    "author_ru": "Александр Пушкин",
    "year": 1831,
    "title_original": "Станционный смотритель",
    "publication_note": "written at Boldino in September 1830; first published in 1831 in «Повести покойного Ивана Петровича Белкина» (The Tales of the Late Ivan Petrovich Belkin), where it is told by Titular Counsellor A. G. N.",
    "source_note": SRC_EN,
    "translated_from": "the Russian original",
    "parts": K,
    "names": dict(zip(K, EN)),
    "art": {"I": "01_post_station", "II": "11_vyrin_old", "III": "28_graveyard"},
    "figures": [
        {"part": "I", "after": 6, "art": "plate_prodigal", "caption": "The pictures of the prodigal son", "caption_ru": "Картинки о блудном сыне"},
        {"part": "I", "after": 8, "art": "10_entry_farewell", "caption": "Dunya saw me to the cart", "caption_ru": "Дочь проводила до телеги"},
        {"part": "II", "after": 5, "art": "15_sickbed", "caption": "Dunya sat with her sewing by his bed", "caption_ru": "Дуня села с шитьём у его кровати"},
        {"part": "II", "after": 9, "art": "20_minsky_study", "caption": "“What has fallen from the cart is lost”", "caption_ru": "«Что с возу упало, то пропало»"},
        {"part": "II", "after": 12, "art": "23_dunya_room", "caption": "“Who is there?”", "caption_ru": "«Кто там?»"},
        {"part": "III", "after": 9, "art": "27_lady_carriage", "caption": "“A beautiful lady”", "caption_ru": "«Прекрасная барыня»"},
        {"part": "III", "after": 12, "art": "29_lady_on_grave", "caption": "“She lay down here”", "caption_ru": "«Она легла здесь»"},
    ],
    "picture_cycle": {"name": "The Prodigal Son", "name_ru": "Блудный сын", "pictures": PRODIGAL, "plate": "plate_prodigal",
                      "note": "five hand-coloured German prints on the stationmaster's wall, drawn small on the wall of every room scene and in full as scenes of their own"},
    "scenes": scenes,
    "art_alt": ALT,
    "focus": FOCUS,
    "fx": FX,
    "glossary": [
        ["stationmaster", "the official in charge of a post station on a main road, who kept the horses, the drivers and the travellers' book. He held the fourteenth and lowest class of the Table of Ranks."],
        ["collegiate registrar", "the rank of the fourteenth class, the lowest of the fourteen in the Table of Ranks. Titular counsellor, the rank of the narrator (A. G. N.), is the ninth; “official of the sixth class” is a collegiate counsellor."],
        ["your Honour", "the form of address to an officer or an official of rank (vysokoblagorodie, “high-born”). Vyrin gives it to the hussar and to Minsky."],
        ["post station, post road", "a station on a state road where travellers changed horses. Horses were issued by rank and by the road warrant: a man of petty rank who paid for two horses came last, a general or a government courier first."],
        ["travel warrant (podorozhnaya)", "the written order for post-horses, entered by the stationmaster in his book. A courier's warrant was served at once."],
        ["fateful book", "the complaint book that every station had to hand to any traveller who demanded it, to write down his grievance."],
        ["post-horses, troika", "travellers drove with horses changed at every station (na perekladnykh). A troika is a team of three; the courier's troika was kept for government messengers."],
        ["verst", "a Russian measure, about 1.07 kilometres. The striped posts along the road marked the versts."],
        ["kibitka, droshky", "the kibitka is a light covered cart or sleigh for the road; the droshky is a small open town carriage."],
        ["Prince Vyazemsky", "the poet Pyotr Vyazemsky (1792–1878), whose poem “The Station” (1825) calls the stationmaster a “dictator”; Pushkin changed his “provincial registrar” to “collegiate registrar”."],
        ["Terentyich in Dmitriev's ballad", "an old servant who wipes away his tears with the skirt of his coat, in Ivan Dmitriev's poem “The Caricature” (1791)."],
        ["The Prodigal Son", "the parable of Luke 15:11–32. Coloured German prints of its scenes hung in many Russian inns and post stations. Pushkin describes them in a few sentences; in this edition they are drawn as five pictures: the blessing, the revelry, the swine, the return and the fatted calf with the elder brother. They return on the wall of the room whenever the story returns to it."],
        ["Izmailovsky quarter, Demuth's inn, Liteinaya", "places in St Petersburg: a district of soldiers' quarters, a well-known hotel, and a long avenue."]],
    "thumb_art": "03_station_room",
    "thumb_position": "50% 50%",
    "thumb_sub": "A TALE<br>FULL-CAST AUDIOBOOK",
    "cover_bg": ["#1c2040", "#2a2a1c"],
    "summary": "A traveller who has crossed Russia for twenty years tells of the stationmaster Samson Vyrin and his daughter Dunya, a girl who made the whole post road kinder, and of what became of them after a hussar fell ill at their station.",
    "site_description": "Everyone has cursed a stationmaster, says the narrator, a titular counsellor who has travelled the post roads of Russia for twenty years, and he asks us to look at them with more pity. He tells of one of them: Samson Vyrin, a widower of the fourteenth class, and his fourteen-year-old daughter Dunya, whom every traveller admires, in a neat little house where five German pictures of the prodigal son hang on the wall. Years later the narrator finds the old man shabby and drunk, and hears from him what happened on the day a young hussar fell ill at the station, and how he walked to Petersburg to bring his daughter home. One of the five tales of Belkin (1831), written at Boldino in the autumn of 1830, and one of the most loved short stories in Russian.",
    "tags": ["Pushkin", "Alexander Pushkin", "The Stationmaster", "Belkin Tales", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "short story", "public domain", "English audiobook", "The Prodigal Son"],
    "hashtags": "#Pushkin #audiobook #classicliterature #russianliterature #publicdomain",
    "ru": {
        "title": "Станционный смотритель",
        "author": "Александр Пушкин",
        "names": dict(zip(K, RU)),
        "note": "Повесть 1831 года из «Повестей Белкина». Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU,
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия частей и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Кто не проклинал станционных смотрителей? Рассказчик, титулярный советник А. Г. Н., двадцать лет изъездивший почтовые тракты России, просит взглянуть на них с состраданием и вспоминает одного из них: Самсона Вырина, вдовца четырнадцатого класса, и его дочь Дуню, которой любуются все проезжающие, в опрятном домике, где на стене висят немецкие картинки о блудном сыне. Спустя годы рассказчик находит старика опустившимся и узнаёт, что случилось в тот день, когда на станции занемог молодой гусар, и как отец пошёл пешком в Петербург за своей дочерью. Одна из «Повестей Белкина» (1831), написанная осенью 1830 года в Болдине.",
        "thumb_sub": "ПОВЕСТЬ<br>АУДИОКНИГА ПО РОЛЯМ",
        "hashtags": "#Пушкин #аудиокнига #русскаяклассика #станционныйсмотритель #общественноедостояние",
        "tags": ["Пушкин", "Александр Пушкин", "Станционный смотритель", "Повести Белкина", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "повесть", "слушать книгу", "Блудный сын"],
    },
}
used = {s["art"] for s in scenes}
assert used == set(FOCUS) == set(PICTURES) - {"plate_prodigal"} and set(PICTURES) == set(ALT), (used ^ set(FOCUS), set(PICTURES) ^ set(ALT))
assert set(B["art"].values()) <= used and set(FX) <= used and {f["art"] for f in B["figures"]} <= set(PICTURES)
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures")
