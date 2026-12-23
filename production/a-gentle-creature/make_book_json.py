#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json and the row table (build_inputs.py); picture names from make_art.py."""
import json
from make_art import NAMES

K = ["0", "1.I", "1.II", "1.III", "1.IV", "1.V", "1.VI", "2.I", "2.II", "2.III", "2.IV"]
EN = ["From the Author", "Who I Was and Who She Was", "The Proposal", "The Noblest of Men, but I Don’t Believe It Myself", "Nothing but Plans", "The Gentle One Rebels",
      "The Terrible Memory", "The Dream of Pride", "The Veil Suddenly Fell", "I Understand Too Well", "Only Five Minutes Late"]
RU = ["От автора", "Кто был я и кто была она", "Брачное предложение", "Благороднейший из людей, но сам же и не верю", "Все планы и планы", "Кроткая бунтует",
      "Страшное воспоминание", "Сон гордости", "Пелена вдруг упала", "Слишком понимаю", "Всего только пять минут опоздал"]

ALT = {
    "00_authors_desk": "A writer’s study at night in winter: a lamp on a desk with sheets of manuscript, a pen and inkwell, bookshelves and a snowy window",
    "01_vigil_hall": "A dim drawing-room at night: two card tables joined under a white cloth with a candle at each end, and a lean man in a dark coat standing apart, his hand to his head",
    "02_pawn_counter": "In the pawnshop a slight, fair-haired girl in a blue-grey dress lays two small earrings on the counter before the pawnbroker behind the grille",
    "04_amber_holder": "The girl, flushed, puts an amber cigar-holder on the counter before the pawnbroker, under the lamp and the icon-case",
    "05_voice_adverts": "The pawnbroker holds out the newspaper “Golos” to the girl, who turns away, her cheeks red",
    "06_icon_shrine": "At the counter the pawnbroker and the girl with an old icon of the Mother of God in a silver-gilt cover, the lamp glowing red in the icon-case behind",
    "07_lukerya_bribed": "In the back passage by the stove the pawnbroker presses coins into the hand of the servant Lukerya",
    "08_aunts_shopkeeper": "The aunts’ parlour: a stout shopkeeper with a box of sweets courts the downcast girl at the tea table, the aunts and small cousins looking on",
    "09_gate_proposal": "At a gateway at dusk under a lantern the pawnbroker speaks to the girl while Lukerya waits by the wall",
    "11_wait_thinking": "The girl, large in the foreground, hand to her chin, thinks hard under the gate lantern while the pawnbroker waits",
    "14_aunts_roubles": "The pawnbroker puts roubles into the hands of the two aunts, the stout one and the thin one, by a lamp on a table",
    "15_system_money": "At a table with a ledger and coins the pawnbroker lectures on money while the girl listens with wide eyes",
    "16_the_smile": "The girl crosses the threshold of the pawnbroker’s apartment, a faint mistrustful smile on her lips, as he holds the door",
    "17_marriage_rooms": "The two rooms of the apartment: the hall with the counter and the icon-case where the girl works, and the living room where the pawnbroker sits by the bed and cupboard",
    "18_silent_table": "The married pair at opposite ends of a long table with a samovar and a clock, each in silence",
    "19_crimea_dream": "The pawnbroker’s dream: a sunlit Crimean hillside with vineyards, a small white house, cypresses and the sea, seen through a dark frame",
    "20_pacing_blame": "At night the pawnbroker stands by the window, hand to his head, the moon outside and a clock ticking beside a lamp",
    "21_captains_widow": "In the pawnshop an old captain’s widow in black pledges a medallion while the young wife behind the counter takes it in",
    "22_aunt_bribed": "On a dim stair the pawnbroker passes banknotes to the thin old aunt, who whispers to him",
    "23_foot_on_rug": "The wife sits on the bed, mocking, tapping her little foot on the rug, while her husband stands stiffly before her",
    "24_behind_the_door": "In a dark side room the pawnbroker listens behind a half-open door to a lit room where his wife sits at a table with the officer Yefimovich",
    "26_revolver_table": "A night room: a revolver lies on the table by a candle, the wife sits watching it, her husband lies on the bed with his back turned",
    "27_waking_morning": "Early morning: the husband lies in bed with his eyes shut while his wife stands by the table in the pale light of the window",
    "28_eyes_closed": "A close view of the sleeping husband’s face on the pillow, eyes tightly shut, and the dark shadow of his wife falling across the wall",
    "29_iron_bed_screen": "In the hall an iron bedstead behind a folding screen, the husband standing and the wife seated at the table looking at him",
    "31_nurse_bedside": "A sickroom: the fevered young wife in the bed, a nurse in white, Lukerya at the foot of the bed and the husband standing apart",
    "32_theatre_buffet": "The theatre buffet under gaslight: a loud hussar and his companions by the tables while the narrator in an officer’s uniform stands apart",
    "34_her_little_table": "A winter evening: the wife sews at her little table by the lamp and the snowy window while her husband watches her covertly from his desk",
    "35_april_sun": "April sunlight in bright bundles across the silent rooms: the wife sews at her table and the husband stands by the counter with a ledger",
    "36_dr_schroeder": "The stout, bearded Dr Schroeder in a dark coat visits the wife, who looks from the doctor to her husband in surprise",
    "37_she_sings": "Through a doorway the wife sits sewing in the sunlit room, singing softly, while her husband at his desk in the dark room turns to listen",
    "38_street_cab": "A sunny St Petersburg street by a bridge: a cab and horse stand waiting while the pawnbroker, hat in hand, pays the driver and hurries home",
    "39_at_her_feet": "In the sunlit room the husband kneels at the feet of his wife, who has half risen from her sewing in alarm",
    "40_night_cot": "At night by candlelight the husband bends over the iron cot where his wife sleeps, while Lukerya watches from the kitchen door",
    "41_confession": "Morning at the table with the samovar: the husband pours out his confession with open hands while his wife listens with her hand on his",
    "42_boulogne_gil_blas": "The couple on the sofa under a poster of Boulogne, passports and a book on the table; the wife laughs, remembering Gil Blas",
    "43_samovar_vow": "At the samovar the wife stands before her husband with folded hands, promising to be his faithful wife, while he rises to embrace her",
    "44_window_open": "An empty room in evening light: an open window with white curtains blowing, an icon of the Mother of God on the table, Lukerya in the doorway",
    "45_crowd_at_gate": "In the courtyard gate at dusk a crowd seen from behind, a tradesman pointing at the ground and the husband arriving with his hat in his hand",
    "46_hall_candle": "A night drawing-room: two card tables under a white cloth with a candle at each end, the husband standing at a distance, his hand to his face",
    "47_pendulum": "The pawnbroker’s dark rooms: a tall wall clock with its pendulum, shelves of pledges, the icon-case and the man alone by the lamp",
    "48_boots_by_cot": "By an empty iron cot a pair of small boots, moonlight at the window and the husband sitting with bowed head",
}
D = [[0.5, 0.55], [0.3, 0.62], [0.72, 0.6]]
FOCUS = {n: D for n in ALT}
FOCUS.update({
    "00_authors_desk": [[0.5, 0.6], [0.5, 0.52], [0.78, 0.35]], "01_vigil_hall": [[0.5, 0.6], [0.35, 0.62], [0.82, 0.55]], "02_pawn_counter": [[0.5, 0.55], [0.3, 0.55], [0.67, 0.45]],
    "06_icon_shrine": [[0.5, 0.55], [0.56, 0.62], [0.3, 0.55]], "07_lukerya_bribed": [[0.5, 0.6], [0.36, 0.55], [0.64, 0.55]], "09_gate_proposal": [[0.5, 0.55], [0.36, 0.5], [0.6, 0.5]],
    "11_wait_thinking": [[0.48, 0.5], [0.47, 0.33], [0.78, 0.55]], "17_marriage_rooms": [[0.5, 0.55], [0.2, 0.55], [0.72, 0.6]], "19_crimea_dream": [[0.5, 0.55], [0.7, 0.65], [0.1, 0.9]],
    "26_revolver_table": [[0.5, 0.6], [0.36, 0.7], [0.82, 0.7]], "28_eyes_closed": [[0.4, 0.62], [0.36, 0.6], [0.72, 0.4]], "40_night_cot": [[0.5, 0.6], [0.62, 0.62], [0.35, 0.7]],
    "44_window_open": [[0.5, 0.5], [0.2, 0.65], [0.5, 0.3]], "45_crowd_at_gate": [[0.5, 0.6], [0.7, 0.55], [0.9, 0.6]], "48_boots_by_cot": [[0.45, 0.75], [0.7, 0.62], [0.24, 0.9]],
    "38_street_cab": [[0.5, 0.6], [0.33, 0.55], [0.78, 0.62]], "39_at_her_feet": [[0.5, 0.65], [0.34, 0.7], [0.48, 0.55]], "47_pendulum": [[0.5, 0.55], [0.8, 0.4], [0.26, 0.6]],
})
FX = {"00_authors_desk": "flicker", "01_vigil_hall": "flicker", "05_voice_adverts": "flicker", "06_icon_shrine": "flicker", "07_lukerya_bribed": "flicker", "09_gate_proposal": "flicker",
      "11_wait_thinking": "flicker", "15_system_money": "flicker", "18_silent_table": "flicker", "24_behind_the_door": "flicker", "26_revolver_table": "flicker", "34_her_little_table": "flicker",
      "40_night_cot": "flicker", "46_hall_candle": "flicker", "47_pendulum": "flicker", "48_boots_by_cot": "flicker"}

SRC_EN = ("Russian text from ru.wikisource.org («Кроткая», the text of ilibrary.ru), compared word for word with ilibrary.ru; ten obvious scan errors and two stray footnote numbers were corrected, "
          "the Wikisource templates were left out. The author’s preface and the chapters are kept as published (two parts with numbered chapters; the chapter titles are Dostoevsky’s own). "
          "The English translation was made for this edition, paragraph for paragraph.")
SRC_RU = ("Текст из русской Викитеки («Кроткая», текст ilibrary.ru), сверенный слово в слово с ilibrary.ru; исправлены десять явных ошибок распознавания и убраны два случайных номера сносок, "
          "служебные шаблоны Викитеки опущены. Предисловие «От автора» и главы даны как в издании (две главы с нумерованными подглавами; названия подглав принадлежат Достоевскому). "
          "Перевод на английский сделан для этого издания, абзац за абзацем.")

rows = json.load(open("A_Gentle_Creature_voice_script.json"))
byid = {r["id"]: r for r in rows}
scenes = json.load(open("scenes.json"))
first_para = {s["art"]: (byid[s["id"]]["part"], byid[s["id"]]["paragraph"]) for s in scenes}


def fig(art, cap, cap_ru):
    part, p = first_para[art]
    return {"part": part, "after": max(1, p - 1), "art": art, "caption": cap, "caption_ru": cap_ru}


ART = {"0": "00_authors_desk", "1.I": "02_pawn_counter", "1.II": "09_gate_proposal", "1.III": "15_system_money", "1.IV": "17_marriage_rooms", "1.V": "24_behind_the_door",
       "1.VI": "28_eyes_closed", "2.I": "34_her_little_table", "2.II": "39_at_her_feet", "2.III": "43_samovar_vow", "2.IV": "48_boots_by_cot"}
FIGS = [fig("06_icon_shrine", "The icon in pawn", "Образ в закладе"), fig("08_aunts_shopkeeper", "The shopkeeper with the sweets", "Лавочник с конфетами"),
        fig("19_crimea_dream", "The dream of the Crimea", "Мечта о Крыме"), fig("23_foot_on_rug", "The little foot on the rug", "Ножка на коврике"),
        fig("26_revolver_table", "The revolver on the table", "Револьвер на столе"), fig("29_iron_bed_screen", "The iron bed behind the screen", "Железная кровать за ширмами"),
        fig("32_theatre_buffet", "In the theatre buffet", "В театральном буфете"), fig("37_she_sings", "She sings", "Она поёт"), fig("44_window_open", "The open window", "Открытое окно")]
FIGS = [f for f in FIGS if f["art"] not in ART.values()]

B = {
    "slug": "a-gentle-creature",
    "prefix": "A_Gentle_Creature",
    "lang": "en",
    "title": "A Gentle Creature",
    "author": "Fyodor Dostoevsky",
    "author_ru": "Фёдор Достоевский",
    "year": 1876,
    "title_original": "Кроткая",
    "publication_note": "subtitled «A fantastic story»; first published in November 1876 in Dostoevsky’s monthly «A Writer’s Diary», which that month consisted of this tale alone",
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
        ["loan office (pawnshop)", "the narrator’s trade: he lends money against pledged goods, taking only gold and silver. The Russian word for him, zakladchik, can also mean the person who pledges; the context decides."],
        ["pledge, redeem", "to pawn a thing is to leave it as security for a loan; to redeem it is to pay the loan back and take it again."],
        ["roubles and kopecks", "a rouble is a hundred kopecks. Twenty kopecks was a small coin, ten a smaller one: the girl’s trinkets are worth that, and no more."],
        ["the “Golos” (the Voice)", "a St Petersburg daily paper, where the girl pays to print her advertisements for a post as governess."],
        ["personal nobleman, staff-captain", "a personal nobleman was ennobled for his own service and could not pass the rank to his children. A staff-captain was a junior officer, one step below a captain."],
        ["the icon and its lamp", "a family icon of the Mother of God, with a silver-gilt cover, stood in the corner of a room with a small lamp always burning before it. The girl pledges it, cover and all."],
        ["Mephistopheles, Faust", "the narrator quotes the devil’s words to Faust in Goethe’s play: part of that power which always wills evil and always works good."],
        ["Mill", "John Stuart Mill, the English thinker who argued for the equality of women; the narrator brushes him aside."],
        ["Gil Blas and the Archbishop of Granada", "a scene in Lesage’s novel “Gil Blas”: the young secretary is asked to say honestly what he thinks of his master’s sermons, tells him they have grown weak, and is dismissed. The girl laughs at it."],
        ["the duel and the regiment", "an officer who would not fight when his comrades judged his honour hurt could be pressed to leave the regiment; the narrator’s refusal is the wound of his life."],
        ["the Haymarket, Vyazemsky’s house", "the Haymarket (Sennaya) was a poor, rough quarter of St Petersburg, and the Vyazemsky house in it a notorious doss-house and slum."],
        ["Boulogne", "Boulogne-sur-Mer, a French seaside resort on the Channel, where the narrator wants to take his wife to bathe in the sea."],
        ["Hugo’s “Last Day of a Condemned Man”", "Victor Hugo’s short novel of 1829, the notes of a man on the eve of his execution; Dostoevsky’s preface compares his own device to it."]],
    "thumb_art": "06_icon_shrine",
    "thumb_position": "50% 65%",
    "thumb_sub": "A STORY<br>AUDIOBOOK",
    "cover_bg": ["#0e1020", "#0a0810"],
    "summary": "A pawnbroker walks through his rooms in the night, trying to gather his thoughts to a point: why did the young wife he took from poverty leave him, when they were so close to beginning again? Dostoevsky’s most intimate monologue, a confession that slowly turns into the truth.",
    "site_description": "A retired officer who keeps a small pawnshop in St Petersburg talks to himself through a long night in the rooms where his young wife lies. He tells how a shy, proud sixteen-year-old girl came to pledge her earrings and an icon, how he married her out of pity, pride and love, and how he met her with a cold, “noble” severity that he took for a system, until the silence between them could not be mended. As the hours pass, the justifications fall away. Dostoevsky called this 1876 story “fantastic” because it supposes a stenographer who wrote down a man’s thoughts as they came; it is one of his shortest and most piercing works. Content note: the story deals with a young woman’s suicide, which is never shown.",
    "tags": ["Dostoevsky", "Fyodor Dostoevsky", "A Gentle Creature", "The Meek One", "audiobook", "Russian literature", "classic literature", "short story", "novella", "public domain", "English audiobook"],
    "hashtags": "#Dostoevsky #audiobook #classicliterature #russianliterature #publicdomain",
    "episodes": [
        {"title": "A Marriage of Silence", "from_part": "0", "to_part": "1.V", "thumb_art": "06_icon_shrine",
         "blurb": "The author explains his “fantastic” tale. Then a pawnbroker begins to tell how a poor girl came to pledge her earrings, how he won her, and how a marriage that began in silence turned into quarrels.",
         "title_ru": "Брак молчания",
         "blurb_ru": "Автор объясняет, почему называет рассказ «фантастическим». Затем закладчик рассказывает, как бедная девушка приходила закладывать серёжки, как он на ней женился и как брак, начатый молчанием, обернулся ссорами."},
        {"title": "Five Minutes Late", "from_part": "1.VI", "to_part": "2.IV", "thumb_art": "48_boots_by_cot",
         "blurb": "A morning in which two people stand on the edge, a long winter of waiting, and the spring day when the veil falls from his eyes, a few days too late.",
         "title_ru": "Всего пять минут",
         "blurb_ru": "Утро, когда двое стоят на краю, долгая зима ожидания и весенний день, когда пелена падает с его глаз, на несколько дней позже, чем нужно."}],
    "ru": {
        "title": "Кроткая",
        "author": "Фёдор Достоевский",
        "names": dict(zip(K, RU)),
        "note": "Фантастический рассказ 1876 года. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU,
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Ночь. В комнатах небогатой квартиры на столе лежит молодая жена, а муж, отставной офицер, содержатель небольшой кассы ссуд, ходит из угла в угол и пытается «собрать мысли в точку». Он рассказывает, как робкая шестнадцатилетняя девушка приходила закладывать серёжки и образ, как он женился на ней из жалости, гордости и любви и как приучал её к молчанию, пока всё не обернулось бедой. Достоевский назвал рассказ «фантастическим», потому что представил себе стенографа, записавшего мысли человека по мере их рождения. Предупреждение: в рассказе речь идёт о самоубийстве молодой женщины; оно нигде не показано.",
        "thumb_sub": "РАССКАЗ<br>АУДИОКНИГА",
        "hashtags": "#Достоевский #аудиокнига #русскаяклассика #общественноедостояние",
        "tags": ["Достоевский", "Фёдор Достоевский", "Кроткая", "аудиокнига", "аудиокнига на русском", "русская классика", "рассказ", "слушать книгу"],
    },
}
used = {s["art"] for s in scenes}
assert used == set(NAMES) == set(ALT) == set(FOCUS), (used ^ set(NAMES), set(ALT) ^ used)
assert set(B["art"].values()) <= used and set(FX) <= used and {f["art"] for f in B["figures"]} <= used
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures,", len(FIGS), "figures")
