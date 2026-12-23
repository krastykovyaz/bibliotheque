#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json and the row table (build_inputs.py); picture names from make_art.py."""
import json
from make_art import NAMES

K = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII", "XVIII", "XIX", "XX", "XXI", "XXII", "XXIII", "XXIV", "XXV", "XXVI", "XXVII", "XXVIII"]
EN = ["Fellow Passengers", "What Is Love?", "I Will Tell You", "How It Began", "The Muddle", "Dress", "Caught", "The Match", "The Power of Women", "The Betrothal", "The Honeymoon", "The First Quarrel", "Hatred", "The Education of Women",
      "Jealousy", "The Children", "Hostility", "Country and Town", "The Dangerous Years", "Quarrels", "Trukhachevsky", "Jealousy and Peace", "The Evening of Music", "The Journey", "The Night Train", "The Return", "The Door", "Forgive Me"]
RU = ["Попутчики", "Что такое любовь", "Я расскажу вам", "С чего всё началось", "Путаница", "Наряды", "Поймали", "Сватовство", "Власть женщин", "Жених", "Медовый месяц", "Первая ссора", "Ненависть", "Воспитание женщин",
      "Ревность", "Дети", "Вражда", "Деревня и город", "Опасные годы", "Ссоры", "Трухачевский", "Ревность и примирение", "Вечер с музыкой", "Отъезд", "Ночной поезд", "Возвращение", "Дверь", "Простите"]

ALT = {
 "01_carriage_spring": "A railway compartment in early spring: a smoking lady and a lawyer on one bench, the narrator and a grey-haired man with bright eyes on the other",
 "02_station_tea": "A station platform at dusk: the lawyer and the lady with tea glasses, the grey-haired man with his kettle, a lit train behind",
 "03_merchant_debate": "In the carriage at dusk an old merchant in a fur coat and a clerk argue with the lady and the lawyer",
 "04_merchant_lecture": "The old merchant raises a hand and lectures the lady on the fear a wife should have of her husband",
 "05_merchant_leaves": "At a small station the merchant walks off with his sack while the grey-haired man watches from the carriage",
 "06_debate_love": "The lady and the lawyer talk of marriage and love while the grey-haired man listens tensely, the clerk behind him",
 "07_grey_man_laughs": "A close view of the grey-haired man, eyes bright, one hand raised, in the dark carriage",
 "08_pozdnyshev_tea": "Night in the carriage: Pozdnyshev offers the narrator tea, two glasses on the little table between them",
 "09_young_landowner": "A young landowner with a university degree in his study, a lamp, books and a framed diploma",
 "10_schoolboy_night": "A schoolboy at a night window looking at a street lamp and a red lantern, an empty bed behind him",
 "11_street_lamps": "A night street of lit windows and lamps, a red lantern at the end and a lone boy walking",
 "12_bachelor_rooms": "A young bachelor alone on a sofa in his rooms with wine, cards and a cigarette",
 "13_mothers_matchmaking": "Three mothers present their daughters in white dresses to a young gentleman at a tea table",
 "14_ball_dresses": "A ballroom under chandeliers, couples dancing, the women in bright gowns",
 "15_embankment": "Peasant labourers on a railway embankment in spring, a train passing in the distance",
 "16_courtship_visit": "A drawing room: the young man bows to the girl at the tea table, her mother seated beside the samovar",
 "17_tea_in_bag": "Pozdnyshev packs tea and sugar into his bag in the carriage while the narrator watches",
 "18_shop_windows": "Dusk shop windows full of dresses and hats, two women walking past",
 "19_boat_moon": "A moonlit lake: the young man and his betrothed together in a boat",
 "20_honeymoon_room": "A shuttered room by one candle: the young husband sits miserable, his wife stands away by the bed",
 "21_night_carriage_talk": "Night in the carriage: Pozdnyshev leans forward and gestures as he speaks, the narrator listens",
 "22_carriage_outside_night": "A night train with lit windows crossing the fields under the moon",
 "23_dinner_two": "A husband and wife dine in silence at opposite ends of a long table",
 "24_two_lamps": "Two rooms, two lamps: the wife with her sewing, the husband with a newspaper, a dark wall between",
 "25_passengers_settle": "Two new passengers settle on the far bench of the night carriage while Pozdnyshev talks on",
 "26_dressing_mirror": "A woman at her dressing table before an oval mirror, jewellery and a lamp",
 "27_priests_of_science": "A doctor's study with shelves of jars and a skull, the doctor at his desk and a woman patient",
 "28_girls_schooled": "Young girls in white at a piano lesson with a governess, their mother watching",
 "29_cradle_nurse": "A nursery by lamplight: the mother, a bearded doctor and the nurse around a cradle",
 "30_jealous_window": "A man seen from behind at a night window, a carriage with a lit lamp in the street below",
 "31_empty_nursery": "A morning nursery with two empty beds and toys on the floor",
 "32_children_play": "A bright nursery: the mother and three children at play, a rocking horse",
 "33_sickbed": "A child in a sickbed at night, the mother at the bedside and a doctor beside her",
 "34_nursery_quarrel": "In the nursery the father gestures angrily, the mother stands apart with the frightened children",
 "35_two_rooms": "A house at night with two lit windows: the husband alone in one, the wife and child in the other",
 "36_district_session": "A long green-clothed table where officials of a district board sit over papers",
 "37_moving_cart": "A loaded cart with a samovar and a horse on a muddy road, the family walking beside it",
 "38_peasant_family": "A peasant woman with a baby and a man with a scythe in a sunlit field, two children near",
 "39_dawn_window": "Dawn in the carriage: Pozdnyshev by the window with a cigarette, grey-pink light on the fields",
 "40_trukhachevsky_portrait": "A portrait of Trukhachevsky, slim, with a pomaded moustache, holding his violin, musical notes in the dark",
 "41_quarrel_medal": "A husband and wife quarrel across a table with a lamp, a little medal on the cloth between them",
 "42_waiting_house": "The household waits: nurse and footman, the sister-in-law arriving, the husband at the window",
 "43_door_bolt": "A husband forces a bedroom door, light through the crack, children and the nurse behind him",
 "44_trukhachevsky_arrives": "In the hall Trukhachevsky with his violin case is greeted by the husband, the wife in the doorway",
 "45_first_duet": "The wife at the piano and Trukhachevsky with his violin by candlelight, the husband listening",
 "46_the_eyes": "Close faces of Trukhachevsky and the wife, their eyes meeting in a red-lit dark",
 "47_return_home": "A hall at night: a dark coat and a violin case on the bench, light under the drawing-room door",
 "48_hall_leaving": "In the hall the husband sees Trukhachevsky out, politely, the wife behind",
 "49_sofa_cigarette": "On a sofa the husband turns away smoking, the wife leans toward him",
 "50_fury_shadows": "Two huge shadows on a lamp-lit wall, one with a raised arm, an empty chair",
 "51_guests_gather": "Dinner guests around a lit table, Trukhachevsky in a dress coat, a piano behind",
 "52_kreutzer_playing": "The wife at the piano and Trukhachevsky playing the violin, candles, the dark heads of listeners",
 "53_music_waves": "A sheet of music-staves and notes sweeping like flames over a piano and a violinist",
 "54_farewell_wife": "In the morning hall the husband in travelling coat takes leave of his wife, a carriage waits outside",
 "55_faces_remembered": "A man lying awake at night, two faces with bright eyes floating in the dark above him",
 "56_tarantass_road": "A tarantass with two horses on a spring road at dawn, melting snow and puddles",
 "57_old_man_grandson": "An old man with a white beard and his small grandson on a station bench",
 "58_railway_dread": "Night in the carriage: Pozdnyshev alone, hunched, rain streaking the black window",
 "59_last_station": "A night platform: a conductor with tickets, a traveller with his bag, a train steaming behind",
 "61_corridor_hall": "A dark corridor with a line of light under a door and a man standing in it",
 "62_nursery_night": "A night nursery: three beds, sleeping boys, the nurse stirring, a man at the door",
 "63_dark_study": "A dark study by moonlight: a man on the sofa with a hand on his heart, weapons on the wall",
 "64_door_light": "A man in stocking feet before a door with a golden line of light, his boots left on the floor",
 "65_shadows_on_wall": "Dark shadows on a lit wall, a piano and two figures, one with a raised arm",
 "66_dropped_violin": "A violin and bow dropped on the carpet, a music stand and an overturned chair, a long shadow",
 "67_locked_study": "The locked study: the man on a sofa smoking, a key in the door, light beneath it",
 "68_familiar_rooms": "A man in slippers walks through dark familiar rooms toward one lit bedroom",
 "69_deathbed": "A candlelit bedroom: the husband beside the bed, the sister-in-law and two children at the door",
 "70_coffin": "A coffin among candles and flowers beneath an icon, the husband standing with bowed head",
 "71_dawn_station": "Morning in the carriage: the narrator takes leave of Pozdnyshev, who lies under a plaid",
}
D = [[0.5, 0.55], [0.3, 0.62], [0.72, 0.6]]
FOCUS = {n: D for n in ALT}
FOCUS.update({"07_grey_man_laughs": [[0.5, 0.3], [0.52, 0.5], [0.6, 0.35]], "40_trukhachevsky_portrait": [[0.5, 0.3], [0.58, 0.62], [0.5, 0.5]], "46_the_eyes": [[0.3, 0.35], [0.75, 0.35], [0.5, 0.4]],
              "66_dropped_violin": [[0.42, 0.78], [0.75, 0.7], [0.3, 0.5]], "50_fury_shadows": [[0.62, 0.35], [0.38, 0.5], [0.2, 0.8]], "65_shadows_on_wall": [[0.55, 0.35], [0.2, 0.6], [0.9, 0.8]],
              "53_music_waves": [[0.5, 0.3], [0.8, 0.6], [0.3, 0.7]], "52_kreutzer_playing": [[0.2, 0.5], [0.62, 0.5], [0.5, 0.9]]})
FLICK = ("08_pozdnyshev_tea", "12_bachelor_rooms", "20_honeymoon_room", "21_night_carriage_talk", "23_dinner_two", "24_two_lamps", "26_dressing_mirror", "29_cradle_nurse", "33_sickbed", "35_two_rooms",
         "45_first_duet", "49_sofa_cigarette", "51_guests_gather", "52_kreutzer_playing", "62_nursery_night", "69_deathbed", "70_coffin", "50_fury_shadows", "65_shadows_on_wall", "66_dropped_violin", "67_locked_study", "04_merchant_lecture")
FX = {n: "flicker" for n in FLICK}
FX.update({"58_railway_dread": "rain", "56_tarantass_road": "rain"})

SRC_EN = ("Russian text from ru.wikisource.org («Крейцерова соната (Толстой)», a copy of the az.lib.ru text), compared word for word with az.lib.ru: all differences were scanning errors of lib.ru, so the Wikisource text is used as it stands. "
          "The footnotes of the Wikisource editors were left out. The 28 chapters keep Tolstoy’s numbering; their titles were made for this edition. The Afterword («Послесловие к Крейцеровой сонате»), a separate piece, is not included. "
          "The English translation was made for this edition, paragraph for paragraph.")
SRC_RU = ("Текст из русской Викитеки («Крейцерова соната (Толстой)», копия текста az.lib.ru), сверенный слово в слово с az.lib.ru: все расхождения оказались ошибками распознавания на lib.ru, поэтому взят текст Викитеки без правок. "
          "Примечания составителей Викитеки опущены. 28 глав сохраняют нумерацию Толстого; названия глав сделаны для этого издания. «Послесловие к Крейцеровой сонате» — отдельное произведение — не включено. "
          "Перевод на английский сделан для этого издания, абзац за абзацем.")

rows = json.load(open("The_Kreutzer_Sonata_voice_script.json"))
byid = {r["id"]: r for r in rows}
scenes = json.load(open("scenes.json"))
first_scene_in = {}
for s in scenes:
    first_scene_in.setdefault(byid[s["id"]]["part"], s["art"])
ART = {p: first_scene_in[p] for p in K}


def fig(art, cap, cap_ru, after):
    sc = next(s for s in scenes if s["art"] == art)
    return {"part": byid[sc["id"]]["part"], "after": after, "art": art, "caption": cap, "caption_ru": cap_ru}


FIGS = [fig("03_merchant_debate", "The merchant and the lady", "Купец и дама", 16), fig("07_grey_man_laughs", "The man with the bright eyes", "Человек с блестящими глазами", 24),
        fig("21_night_carriage_talk", "Night in the carriage", "Ночь в вагоне", 5), fig("33_sickbed", "The sickbed", "У постели больного ребёнка", 2),
        fig("40_trukhachevsky_portrait", "Trukhachevsky", "Трухачевский", 6), fig("46_the_eyes", "Their eyes met", "Их взгляды встретились", 5),
        fig("52_kreutzer_playing", "The Kreutzer Sonata", "Крейцерова соната", 4), fig("58_railway_dread", "Afraid of railway carriages", "Страх вагонов", 4),
        fig("66_dropped_violin", "The dropped violin", "Брошенная скрипка", 12)]
FIGS = [f for f in FIGS if f["art"] not in ART.values()]

B = {
    "slug": "the-kreutzer-sonata", "prefix": "The_Kreutzer_Sonata", "lang": "en", "title": "The Kreutzer Sonata", "author": "Leo Tolstoy", "author_ru": "Лев Толстой", "year": 1889,
    "title_original": "Крейцерова соната",
    "publication_note": "written 1887-1889 and first circulated in 1890; banned in Russia and passed from hand to hand in copies. A novella for adult readers about marriage, jealousy and sexual morality, with a murder told in the narrator’s own words",
    "source_note": SRC_EN, "translated_from": "the Russian original", "parts": K, "names": dict(zip(K, EN)), "art": ART, "figures": FIGS, "scenes": scenes, "art_alt": ALT, "focus": FOCUS, "fx": FX,
    "glossary": [
        ["Pozdnyshev", "the narrator’s fellow passenger, Vasily Pozdnyshev; his name is spoken only once, in chapter II, when he says who he is."],
        ["Kreutzer Sonata", "Beethoven’s Violin Sonata no. 9 in A major, op. 47 (1803), dedicated to the violinist Rodolphe Kreutzer. Its first movement, the presto, is the music of the fatal evening."],
        ["Domostroy", "a sixteenth-century Russian household rule-book that ordered the wife’s obedience; the lady uses its name as an insult for the merchant’s views."],
        ["Kunavino", "a quarter of the Nizhny Novgorod fair, famous for its taverns and loose pleasures."],
        ["marshal of the nobility", "the elected head of the local nobility, a prominent public post; Pozdnyshev had held it."],
        ["Truba, Grachevka", "Moscow districts where licensed brothels stood; Pozdnyshev names them in recalling his youth."],
        ["Rigolboche", "the stage name of a Parisian cancan dancer, here a byword for a fashionable immodest woman."],
        ["Charcot", "Jean-Martin Charcot, the Paris physician who studied hysteria; Pozdnyshev mocks the medical fashion of his time."],
        ["shriekers (klikushi)", "peasant women who fell into screaming fits that the village took for possession by demons."],
        ["magi", "Pozdnyshev’s mocking word for doctors and men of science, whose advice he blames for much that went wrong."],
        ["vint", "a Russian card game, much like bridge, a staple of an evening at home."],
        ["tarantass", "a springless Russian travelling carriage on long wooden poles."],
        ["Ernst’s Elegy", "a famous violin piece by Heinrich Wilhelm Ernst, played in the story as a drawing-room favourite."]],
    "thumb_art": "52_kreutzer_playing", "thumb_position": "50% 60%", "thumb_sub": "A NOVELLA<br>FULL-CAST AUDIOBOOK", "cover_bg": ["#0e0a1a", "#07050e"],
    "summary": "On a night train a grey-haired passenger with bright eyes begins to tell a stranger how he came to kill his wife. A short, fierce confession about marriage, jealousy and the music that undid a household.",
    "site_description": "In early spring, on a long railway journey, a lady, a lawyer and an old merchant argue about love and marriage. A restless grey-haired man listens, then says that he is Pozdnyshev, the man of the “critical episode”, and that he will tell it all. Through the night he tells the narrator of his youth, his wooing, his wedding, the years of quarrels, the children, the violinist Trukhachevsky and the evening they played Beethoven’s Kreutzer Sonata. Tolstoy’s novella, banned in his lifetime, is a harsh and passionate attack on the habits of marriage and desire. It is for adult readers: it speaks openly of sexual morality and ends with a murder, told by the murderer and never shown here, only in shadow and in a dropped violin.",
    "tags": ["Tolstoy", "Leo Tolstoy", "The Kreutzer Sonata", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "novella", "marriage", "public domain", "English audiobook"],
    "hashtags": "#Tolstoy #audiobook #classicliterature #russianliterature #publicdomain",
    "episodes": [
        {"title": "The Man with the Bright Eyes", "from_part": "I", "to_part": "VIII", "thumb_art": "07_grey_man_laughs",
         "blurb": "On a spring train a lady, a lawyer and a merchant argue about love. A grey-haired man with burning eyes joins in, says who he is, and begins to tell the story of his youth.",
         "title_ru": "Человек с блестящими глазами",
         "blurb_ru": "В весеннем поезде дама, адвокат и купец спорят о любви. Седой человек с горящими глазами вступает в разговор, называет себя и начинает рассказ о своей молодости."},
        {"title": "Marriage", "from_part": "IX", "to_part": "XVI", "thumb_art": "19_boat_moon",
         "blurb": "The wooing, the wedding, the honeymoon and the first quarrels; the hatred that grows, the doctors, the jealousy and the children.",
         "title_ru": "Женитьба",
         "blurb_ru": "Сватовство, свадьба, медовый месяц и первые ссоры; растущая ненависть, врачи, ревность и дети."},
        {"title": "The Violinist", "from_part": "XVII", "to_part": "XXII", "thumb_art": "40_trukhachevsky_portrait",
         "blurb": "Years of hostility lead to a new house and a new visitor: Trukhachevsky, a violinist. The wife and he begin to play together, and Pozdnyshev’s jealousy takes hold.",
         "title_ru": "Скрипач",
         "blurb_ru": "Годы вражды приводят к новому дому и новому гостю: скрипачу Трухачевскому. Жена и он начинают играть вместе, и ревность Позднышева овладевает им."},
        {"title": "The Sonata", "from_part": "XXIII", "to_part": "XXVIII", "thumb_art": "52_kreutzer_playing",
         "blurb": "The evening of music, the journey, the night train and the return: the Kreutzer Sonata and what followed, told to the end.",
         "title_ru": "Соната",
         "blurb_ru": "Вечер с музыкой, отъезд, ночной поезд и возвращение: Крейцерова соната и всё, что за ней последовало, — до конца."}],
    "ru": {
        "title": "Крейцерова соната", "author": "Лев Толстой", "names": dict(zip(K, RU)),
        "note": "Повесть 1889 года для взрослых читателей. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU, "contents": "Содержание", "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия глав и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Ранней весной, в поезде, дама, адвокат и старый купец спорят о любви и браке. Седой человек с блестящими глазами слушает, потом называет себя: он Позднышев, тот самый, с кем случился «критический эпизод», и он всё расскажет. За ночь он рассказывает рассказчику о своей молодости, сватовстве, свадьбе, годах ссор, о детях, о скрипаче Трухачевском и о вечере, когда играли «Крейцерову сонату» Бетховена. Повесть Толстого, запрещённая при его жизни, — резкое и страстное обвинение привычкам брака и страсти. Она для взрослых читателей: в ней открыто говорится о половой нравственности, а заканчивается она убийством, о котором рассказывает сам убийца; здесь оно не показано, только тенью и брошенной скрипкой.",
        "thumb_sub": "ПОВЕСТЬ<br>АУДИОКНИГА ПО РОЛЯМ", "hashtags": "#Толстой #аудиокнига #русскаяклассика #общественноедостояние",
        "tags": ["Толстой", "Лев Толстой", "Крейцерова соната", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "повесть", "слушать книгу"],
    },
}
used = {s["art"] for s in scenes}
assert used == set(NAMES) == set(ALT) == set(FOCUS) | set(), (used ^ set(NAMES), set(ALT) ^ used)
assert set(B["art"].values()) <= used and set(FX) <= used and {f["art"] for f in B["figures"]} <= used
for e in B["episodes"]:
    assert e["thumb_art"] in used
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures,", len(FIGS), "figures")
