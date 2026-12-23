#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json and the row table (build_inputs.py); picture names from make_art.py."""
import json
from make_art import NAMES

K = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII"]
EN = ["The Notice", "The Simplest and Most Terrible Life", "The New Flat", "The First Doctor", "I Shall Not Be", "Caius", "Gerasim", "The Lie", "The Voice of the Soul",
      "The Falling Stone", "Not the Right Thing", "The Light"]
RU = ["Известие", "Самая простая и самая ужасная жизнь", "Новая квартира", "Первый доктор", "Меня не будет", "Кай", "Герасим", "Ложь", "Голос души",
      "Падающий камень", "Не то", "Свет"]

ALT = {
    "01_law_courts": "In the study of Ivan Yegorovich Shebek the judges argue; Pyotr Ivanovich holds up the newspaper with its black-bordered notice",
    "02_hall_coffin_lid": "The hall of Ivan Ilyich’s flat: the brocade coffin-lid against the wall, two ladies in black, Schwartz winking from the stairs, Pyotr Ivanovich arriving",
    "03_room_of_the_dead": "The room of the dead man: candles, an icon with its red lamp, the parish clerk at his stand, Gerasim and an old woman; the coffin is shown only from the side",
    "04_coffin_candles": "Pyotr Ivanovich bows and crosses himself beside the candle-lit coffin while Schwartz waits at the door with his top hat",
    "05_pink_drawing_room": "The pink drawing-room: the widow on the sofa with her lace caught on the table, Pyotr Ivanovich struggling on the rebellious pouffe",
    "06_widow_pension": "At the lamp-lit table the widow dabs her eyes with a handkerchief while Pyotr Ivanovich smokes and listens to her questions about the pension",
    "07_dining_room_clock": "The dining-room with the clock: the priest, Pyotr Ivanovich, the daughter in black with her fiancé, the little schoolboy and Gerasim with the coats",
    "08_privy_councillor": "Ilya Yefimovich Golovin, the Privy Councillor, dozes at a desk of papers; a family photograph with three sons on the wall",
    "09_young_departs": "The young Ivan Ilyich with a new trunk and a medallion on his watch-chain, seen off by friends beside a post-carriage",
    "10_examining_magistrate": "Ivan Ilyich the examining magistrate at his desk while a stout, self-important man stands before him to answer questions",
    "11_courtship_dance": "At a ball Ivan Ilyich dances with Praskovya Fyodorovna in a blue dress, other couples behind them under the chandelier",
    "12_marriage_quarrel": "Praskovya Fyodorovna, in a rage, scolds her husband, who sits turned away from her; a cradle stands by the wall",
    "13_prosecutor_court": "Ivan Ilyich the prosecutor speaks in court before the Mirror of Justice, the officials listening in a row",
    "14_estranged_table": "The family at dinner: Ivan Ilyich at one end of the long table, his wife at the other, the daughter and the schoolboy between them",
    "15_terrace_sleepless": "A sleepless night: Ivan Ilyich paces the terrace of the country house under the moon and stars",
    "16_railway_carriage": "In a first-class railway carriage the acquaintance Ilyin shows Ivan Ilyich a telegram; the sunset steppe in the window",
    "17_return_country": "On the veranda Ivan Ilyich tells his wife of his triumph in Petersburg; the samovar and tea on the table",
    "18_curtains_ladder": "In the new flat Ivan Ilyich stands on a step-ladder hanging curtains while the dull upholsterer looks on",
    "19_finished_flat": "The finished flat: the footman opens the door and wife, daughter and son exclaim with pleasure while Ivan Ilyich beams",
    "20_court_day": "A day in court: Ivan Ilyich in uniform at the table with files, petitioners waiting at the side, a clerk with papers",
    "21_evening_party": "An evening party: couples dance in the drawing-room while Ivan Ilyich plays bridge at the card-table",
    "22_soup_quarrel": "At dinner, at the soup, Ivan Ilyich finds fault; his wife sits stiffly, the daughter and the schoolboy keep their eyes down",
    "23_famous_doctor": "In the famous doctor’s consulting-room the doctor, in spectacles, delivers his summing-up to Ivan Ilyich, who stands hat in hand",
    "24_sleigh_home": "Ivan Ilyich drives home through the grey winter town in a sleigh, the houses and passers-by dismal",
    "25_medicine_night": "By lamplight Ivan Ilyich sits at a table of medicine bottles, drops, a spoon and a medical book, pressing his side",
    "26_icon_pills": "At night Ivan Ilyich secretly takes the homeopath’s pills; the lamp glows red before the icon in the corner",
    "27_wife_to_guests": "Praskovya Fyodorovna tells her visitors that her husband will not follow the treatment, while Ivan Ilyich stands wearily at the door",
    "28_whist_slam": "At the bridge table Ivan Ilyich, in pain, loses the slam while his partner Mikhail Mikhailovich politely pushes the tricks toward him",
    "29_mirror": "Ivan Ilyich compares his portrait with his reflection in the mirror, and sees how much he has changed",
    "30_night_caecum": "Night in the little bedroom: Ivan Ilyich lies with Zola’s novel unread on the blanket, a candle burning, music faint beyond the wall",
    "31_dark_candle_fall": "In the dark bedroom the bedside table lies overturned and the candle on the floor; his wife comes in with a light at the door",
    "32_childhood_vanya": "Little Vanya on the nursery floor with the striped leather ball, his mother in her rustling silk dress and the nurse beside him",
    "33_court_pain": "In the oak chair in court Ivan Ilyich grips the arms, pale; his colleagues look at him with surprise",
    "34_curtain_drawing_room": "In the drawing-room he furnished Ivan Ilyich stands by the curtain, a hand at his side, remembering the fall",
    "35_sickroom_night": "The study at night: Ivan Ilyich lying on the sofa under a rug, medicine bottles and a shaded lamp on the table",
    "36_gerasim_enters": "Gerasim, fresh and strong, comes in from the cold in thick boots and a clean apron; Ivan Ilyich sits in the armchair",
    "37_legs_raised": "Ivan Ilyich lies on the sofa with his feet resting on Gerasim’s shoulders, which eases him",
    "38_gerasim_night": "In the small hours Gerasim dozes at the foot of the sofa, still holding his master’s feet, a candle burning beside them",
    "39_footman_morning": "Morning: the footman Pyotr draws back a curtain and puts out the candles; Ivan Ilyich lies on the sofa and tea is waiting",
    "40_washing_mirror": "Helped by Pyotr, Ivan Ilyich washes and looks in the mirror at his hair lying flat on his pale forehead",
    "41_doctor_kneeling": "The doctor kneels on the sofa to listen to the patient’s chest while Praskovya Fyodorovna comes in with a rustle of silk",
    "42_famous_doctor_leaves": "The famous doctor leaves with a grave but not hopeless air; Praskovya Fyodorovna, weeping, holds out the fee; Ivan Ilyich’s hopeful eyes follow",
    "43_theatre_dress": "Praskovya Fyodorovna, her daughter and Fyodor Petrovich in evening dress, with the schoolboy behind, come in before leaving for the theatre",
    "44_silence_visitors": "They sit in an awkward silence round Ivan Ilyich’s sofa, till Liza gets up and says it is time to go",
    "45_weeping_wall": "At night Ivan Ilyich lies with his face to the wall and weeps; Gerasim’s lamp glows in the next room",
    "46_memories_downhill": "Two halves: the bright garden of childhood with a boy, a ball and a nurse, and the grey stair of years going down into the dark",
    "47_sofa_back": "Close view: Ivan Ilyich lying with his face turned to the back of the sofa, to its button and the wrinkles of its leather",
    "48_falling_stone": "A stone falling faster and faster down a dark shaft, the image that sank into Ivan Ilyich’s soul",
    "49_wife_daughter_gaze": "His wife and daughter stand at the door of the sick-room, held by the look he turns on them",
    "50_gerasim_face_night": "Gerasim’s sleepy, good-natured face by lamplight, and in the dark above it Ivan Ilyich’s wide-open eyes",
    "51_priest_communion": "The priest brings the chalice to the sofa, his wife holds a candle, the icon lamp glows in the corner",
    "52_closed_doors": "A row of closed doors in the corridor, lamplight beneath the last, the family sitting quietly behind them",
    "53_son_kisses_hand": "At the bedside the schoolboy kneels and presses his father’s hand to his lips; his wife, tearful, stands by; dawn at the window",
    "54_light": "A great light opening in the dark, bright and without a shadow",
}
D = [[0.5, 0.55], [0.3, 0.62], [0.72, 0.6]]
FOCUS = {n: D for n in ALT}
FOCUS.update({
    "01_law_courts": [[0.5, 0.55], [0.72, 0.5], [0.28, 0.6]], "02_hall_coffin_lid": [[0.2, 0.6], [0.45, 0.65], [0.82, 0.55]], "03_room_of_the_dead": [[0.5, 0.65], [0.15, 0.5], [0.82, 0.62]],
    "04_coffin_candles": [[0.3, 0.55], [0.52, 0.65], [0.86, 0.6]], "05_pink_drawing_room": [[0.45, 0.65], [0.62, 0.62], [0.3, 0.7]], "06_widow_pension": [[0.35, 0.5], [0.72, 0.52], [0.52, 0.65]],
    "09_young_departs": [[0.33, 0.55], [0.52, 0.65], [0.15, 0.6]], "11_courtship_dance": [[0.55, 0.52], [0.5, 0.35], [0.5, 0.7]], "15_terrace_sleepless": [[0.62, 0.55], [0.82, 0.18], [0.28, 0.5]],
    "16_railway_carriage": [[0.2, 0.62], [0.5, 0.3], [0.8, 0.62]], "18_curtains_ladder": [[0.73, 0.5], [0.3, 0.6], [0.73, 0.8]], "23_famous_doctor": [[0.4, 0.5], [0.63, 0.55], [0.5, 0.65]],
    "29_mirror": [[0.5, 0.48], [0.78, 0.6], [0.24, 0.6]], "31_dark_candle_fall": [[0.33, 0.6], [0.62, 0.9], [0.95, 0.75]], "36_gerasim_enters": [[0.62, 0.6], [0.27, 0.65], [0.8, 0.4]],
    "37_legs_raised": [[0.4, 0.88], [0.66, 0.6], [0.42, 0.7]], "38_gerasim_night": [[0.64, 0.6], [0.32, 0.88], [0.82, 0.72]], "40_washing_mirror": [[0.44, 0.6], [0.78, 0.45], [0.24, 0.6]],
    "45_weeping_wall": [[0.35, 0.78], [0.78, 0.6], [0.5, 0.7]], "46_memories_downhill": [[0.3, 0.72], [0.74, 0.76], [0.5, 0.6]], "47_sofa_back": [[0.47, 0.88], [0.77, 0.3], [0.2, 0.5]],
    "48_falling_stone": [[0.5, 0.82], [0.5, 0.2], [0.5, 0.5]], "50_gerasim_face_night": [[0.35, 0.55], [0.8, 0.5], [0.55, 0.5]], "52_closed_doors": [[0.16, 0.5], [0.5, 0.55], [0.9, 0.6]],
    "53_son_kisses_hand": [[0.62, 0.7], [0.2, 0.52], [0.8, 0.7]], "54_light": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.55]],
})
CANDLE = ["03_room_of_the_dead", "04_coffin_candles", "06_widow_pension", "12_marriage_quarrel", "14_estranged_table", "21_evening_party", "22_soup_quarrel", "25_medicine_night", "26_icon_pills",
          "28_whist_slam", "30_night_caecum", "31_dark_candle_fall", "35_sickroom_night", "38_gerasim_night", "45_weeping_wall", "50_gerasim_face_night", "51_priest_communion", "52_closed_doors",
          "53_son_kisses_hand", "07_dining_room_clock", "08_privy_councillor", "43_theatre_dress"]
FX = {n: "flicker" for n in CANDLE}
FX["24_sleigh_home"] = "snow"

SRC_EN = ("Russian text from ru.wikisource.org (the az.lib.ru text of the story, Collected Works in 12 volumes, vol. 11, Moscow, 1984), compared word for word with az.lib.ru; "
          "obvious scanning errors were corrected and the editors’ notes were left out. Tolstoy’s twelve numbered chapters are kept; their titles were made for this edition. "
          "The English translation was made for this edition, paragraph for paragraph.")
SRC_RU = ("Текст из русской Викитеки (текст az.lib.ru по Собранию сочинений в 12 томах, т. 11, М., 1984), сверенный слово в слово с az.lib.ru; исправлены очевидные ошибки распознавания, "
          "примечания составителей опущены. Двенадцать пронумерованных глав Толстого сохранены; названия глав сделаны для этого издания. "
          "Перевод на английский сделан для этого издания, абзац за абзацем.")

rows = json.load(open("The_Death_of_Ivan_Ilyich_voice_script.json"))
byid = {r["id"]: r for r in rows}
scenes = json.load(open("scenes.json"))
first_para = {s["art"]: (byid[s["id"]]["part"], byid[s["id"]]["paragraph"]) for s in scenes}


def fig(art, cap, cap_ru):
    part, p = first_para[art]
    return {"part": part, "after": max(1, p - 1), "art": art, "caption": cap, "caption_ru": cap_ru}


ART = {k: next(s["art"] for s in scenes if byid[s["id"]]["part"] == k and byid[s["id"]]["paragraph"] == 1) for k in K}
FIGS = [fig("05_pink_drawing_room", "The pink drawing-room", "Розовая гостиная"), fig("07_dining_room_clock", "The dining-room with the clock", "Столовая с часами"),
        fig("10_examining_magistrate", "The examining magistrate", "Судебный следователь"), fig("12_marriage_quarrel", "The first quarrels", "Первые ссоры"),
        fig("14_estranged_table", "Dinner at the Golovins’", "Обед у Головиных"), fig("18_curtains_ladder", "The curtains", "Гардины"), fig("20_court_day", "A day in court", "Рабочий день в суде"),
        fig("23_famous_doctor", "The famous doctor", "Знаменитый доктор"), fig("28_whist_slam", "The slam", "Шлем"), fig("30_night_caecum", "The caecum, at night", "Слепая кишка, ночью"),
        fig("33_court_pain", "In court", "В суде"), fig("37_legs_raised", "Gerasim", "Герасим"), fig("41_doctor_kneeling", "The doctor’s visit", "Визит доктора"),
        fig("44_silence_visitors", "The silence", "Молчание"), fig("46_memories_downhill", "Childhood and the years", "Детство и годы"), fig("48_falling_stone", "The falling stone", "Камень, летящий вниз"),
        fig("50_gerasim_face_night", "Gerasim’s face", "Лицо Герасима"), fig("53_son_kisses_hand", "The son", "Сын"), fig("54_light", "Light instead of death", "Вместо смерти был свет")]
FIGS = [f for f in FIGS if f["art"] not in ART.values()]

B = {
    "slug": "the-death-of-ivan-ilyich",
    "prefix": "The_Death_of_Ivan_Ilyich",
    "lang": "en",
    "title": "The Death of Ivan Ilyich",
    "author": "Leo Tolstoy",
    "author_ru": "Лев Толстой",
    "year": 1886,
    "title_original": "Смерть Ивана Ильича",
    "publication_note": "written between 1881 and 1886 and first published in 1886 in volume 12 of Tolstoy’s Collected Works; its hero was suggested by the death of a judge, Ivan Ilyich Mechnikov, in Tula",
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
        ["Court of Appeal", "the Judicial Chamber, a higher court of the Empire that heard appeals from the district courts; Ivan Ilyich is one of its members, so a notable official."],
        ["Privy Councillor", "the third of the fourteen ranks of the Russian civil service, a very high rank; Ivan Ilyich’s father held it."],
        ["School of Jurisprudence", "the Petersburg school that trained the sons of the nobility for the law and the civil service; its graduates went far."],
        ["examining magistrate", "a judge who investigated crimes and prepared the case; the post was new after the judicial reform."],
        ["statutes of 1864", "the great judicial reform of Alexander II: public trials, juries, independent judges and prosecutors."],
        ["the Dissenters", "the Old Believers and other sects separated from the Church, who were under the supervision of provincial officials."],
        ["comme il faut, le phénix de la famille, bon enfant", "French phrases of the time: proper, the pride of the family, a good fellow."],
        ["respice finem", "Latin: look to the end, the motto on the medallion Ivan Ilyich wears."],
        ["bridge (vint), whist", "card games of the educated class; Tolstoy’s vint is a Russian cousin of whist and the forerunner of bridge, played by four and rendered here as bridge; the slam is its greatest prize."],
        ["roubles", "Ivan Ilyich’s pay of 3,500 a year was a comfortable salary; the post of 5,000 was the dream of his career."],
        ["Caius", "the man in the textbook example of a syllogism: Caius is a man, all men are mortal, therefore Caius is mortal."],
        ["floating kidney, caecum", "the two diagnoses the doctors dispute; the caecum is the blind pouch at the start of the large intestine."],
        ["communion", "the sacrament of the Orthodox Church given to the sick and dying after confession."],
        ["Sarah Bernhardt", "the great French actress, then on tour in Russia; ‘Adrienne Lecouvreur’ was one of her famous parts."],
        ["verst", "an old Russian measure of distance, about a kilometre."]],
    "thumb_art": "02_hall_coffin_lid",
    "thumb_position": "50% 60%",
    "thumb_sub": "A NOVELLA<br>FULL-CAST AUDIOBOOK",
    "cover_bg": ["#10142a", "#0a0810"],
    "summary": "Ivan Ilyich Golovin, a judge, is dead, and his colleagues’ first thought is of his post. Tolstoy then tells how he lived, a life most ordinary and most terrible, and how he died, learning at the last what had not been the right thing.",
    "site_description": "The notice of the death of Ivan Ilyich Golovin, member of the Court of Appeal, is printed in a black border, and the first thing his colleagues think of is who will get his place. Then Tolstoy goes back and tells his life: a pleasant, decorous, successful career, a marriage that turned out otherwise than planned, a fine new flat furnished with great care, and one small bruise from a fall. A pain in the side begins, the doctors argue about a floating kidney and the caecum, and Ivan Ilyich slowly understands that he is dying and that everyone around him goes on lying about it. Only the young peasant Gerasim does not lie. Tolstoy’s short masterpiece of 1886 is one of the greatest stories ever written about death, and about how to live.",
    "tags": ["Tolstoy", "Leo Tolstoy", "The Death of Ivan Ilyich", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "novella", "public domain", "English audiobook"],
    "hashtags": "#Tolstoy #audiobook #classicliterature #russianliterature #publicdomain",
    "episodes": [
        {"title": "A Most Ordinary Life", "from_part": "I", "to_part": "II", "thumb_art": "02_hall_coffin_lid",
         "blurb": "The judges read the notice in the black border and think of the vacant post; Pyotr Ivanovich goes to the funeral service and the widow. Then Tolstoy tells how Ivan Ilyich lived: simple, ordinary and terrible.",
         "title_ru": "Самая обыкновенная жизнь",
         "blurb_ru": "Судьи читают извещение в чёрной рамке и думают о вакантном месте; Пётр Иванович едет на панихиду и к вдове. Затем Толстой рассказывает, как жил Иван Ильич: просто, обыкновенно и ужасно."},
        {"title": "A Pain in the Side", "from_part": "III", "to_part": "VI", "thumb_art": "23_famous_doctor",
         "blurb": "The new flat, the fall from the step-ladder, the first doctor and the second, the cards, the sleepless night when Ivan Ilyich understands that the syllogism about Caius is also about him.",
         "title_ru": "Боль в боку",
         "blurb_ru": "Новая квартира, падение с лесенки, первый доктор и второй, карты, бессонная ночь, когда Иван Ильич понимает, что силлогизм о Кае относится и к нему."},
        {"title": "Light Instead of Death", "from_part": "VII", "to_part": "XII", "thumb_art": "54_light",
         "blurb": "Gerasim holds his master’s feet, the lie goes on around the sofa, the voice of the soul asks what is needed, and in the last three days Ivan Ilyich finds the light.",
         "title_ru": "Вместо смерти был свет",
         "blurb_ru": "Герасим держит ноги барина, вокруг дивана продолжается ложь, голос души спрашивает, чего ему нужно, и в последние три дня Иван Ильич находит свет."}],
    "ru": {
        "title": "Смерть Ивана Ильича",
        "author": "Лев Толстой",
        "names": dict(zip(K, RU)),
        "note": "Повесть 1886 года. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU,
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия глав и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "В чёрной рамке напечатано извещение о смерти члена Судебной палаты Ивана Ильича Головина, и первая мысль его сослуживцев о том, кому достанется его место. Затем Толстой рассказывает его жизнь: приятную, приличную, успешную карьеру, брак, оказавшийся совсем не таким, как рассчитывали, прекрасную новую квартиру, обставленную с любовью, и один небольшой ушиб при падении. Начинается боль в боку, доктора спорят о блуждающей почке и слепой кишке, и Иван Ильич постепенно понимает, что умирает и что все вокруг продолжают лгать. Не лжёт только молодой мужик Герасим. Короткий шедевр Толстого 1886 года — одна из величайших повестей о смерти и о том, как жить.",
        "thumb_sub": "ПОВЕСТЬ<br>АУДИОКНИГА ПО РОЛЯМ",
        "hashtags": "#Толстой #аудиокнига #русскаяклассика #общественноедостояние",
        "tags": ["Толстой", "Лев Толстой", "Смерть Ивана Ильича", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "повесть", "слушать книгу"],
    },
}
used = {s["art"] for s in scenes}
assert used == set(NAMES) == set(ALT) == set(FOCUS), (used ^ set(NAMES), set(ALT) ^ used)
assert set(B["art"].values()) <= used and set(FX) <= used and {f["art"] for f in B["figures"]} <= used
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures,", len(FIGS), "figures")
