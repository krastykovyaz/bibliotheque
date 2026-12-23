#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json and the row table (build_inputs.py); picture names from make_art.py."""
import json
from make_art import NAMES

K = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII"]
EN = ["March 20", "March 21", "March 22", "March 23", "March 24", "March 25", "March 26", "March 27", "March 29", "March 30", "March 31", "April 1"]
EN = ["The Doctor’s Verdict", "Sparrows at the Window", "A Cold Morning", "Snow and the Fifth Horse", "The Ozhogins", "The Prince Is Expected",
      "The Prince Arrives", "The Duel", "Back in Town", "Liza", "The Last Days", "Trezor"]
RU = ["Приговор доктора", "Воробьи у окна", "Холодное утро", "Снег и пятая лошадь", "Ожогины", "Ждут князя", "Приезд князя", "Дуэль", "Снова в городе", "Лиза", "Последние дни", "Трезор"]

ALT = {
    "01_study_doctor": "Chulkaturin at his desk in a snowy March study, writing, while the old doctor stands by the door with his bag",
    "02_parents": "The little boy between his mother in black and his stern father, in a lamplit room",
    "03_sparrow_window": "A bright March window with sparrows on the rail, the sick man at his desk writing and a samovar glowing beside him",
    "04_rickman_hall": "A bare plank-walled hall: two friends at a table by the stove, a fair-haired young man conducting with a hand and music notes in the air",
    "05_father_night": "A dark bedroom by candle: the father lying on the bed, the mother and the boy standing and a man at the door",
    "06_old_garden": "The old garden in the evening sun: the boy and his mother by a pond among white birches, a dog and a basket of apples",
    "07_cold_morning": "A cold morning in the study: the old nurse comes in with a tray of tea, the patient at his desk",
    "08_snow_window": "Snow falling thickly outside the study window while Chulkaturin sits close to the stove, wrapped up",
    "09_fifth_horse": "A green post-coach on a spring road drawn by four horses, a fifth tied alongside like a comma, the driver and Chulkaturin on the box",
    "10_town_o": "The little town of O.: low houses, a yellow tavern with a hen on the road and a striped post, Chulkaturin arriving on foot",
    "11_nurse_dialogue": "At night by the bed: the sick man in his white shirt and the old nurse scolding him and offering tea beside a samovar",
    "12_ozhogin_house": "The Ozhogins’ house with its stone lions: a stout bald man in a drosky, Chulkaturin and a fair-haired young neighbour on the drive",
    "13_bullfinch": "In the drawing room Liza in white holds out a small cage with a bullfinch while Chulkaturin watches",
    "14_happy_morning": "A radiant morning: Chulkaturin walks down the road with golden light and little wings at his shoulders, the house behind him",
    "15_grove_walk": "A walk in a birch grove: Chulkaturin and Liza together, her mother and the fair neighbour behind, a samovar under the trees",
    "16_sunset_cliff": "A huge red sunset over the water: Chulkaturin and Liza standing close on a bluff, two small figures further off",
    "17_carriage_dusk": "A carriage rolling home at dusk with lit windows, four people inside, the coachman on the box and a first star",
    "18_desk_morning": "Morning at the desk after snow, torn scraps of paper scattered across the table",
    "19_hall_prince": "In the Ozhogins’ hall the tall Prince N. with a moustache greets the stout host, Chulkaturin watching and a man sitting by the wall",
    "20_mirror": "Chulkaturin before a great gilt mirror, in which Liza stands in a doorway behind him",
    "21_drawing_room": "The drawing room before the guest comes: the host and his wife on the sofa, Liza in blue, the neighbour and Chulkaturin standing",
    "22_prince_enters": "The prince in a dark blue uniform enters the drawing room; Liza turns to him, the host steps forward and Chulkaturin stands aside",
    "23_first_evening": "A lamplit evening: Liza and the prince side by side on a sofa, the host by the table and Chulkaturin in a chair with a fox cub in his lap",
    "23b_liza_listens": "The prince at the piano under candlelight, Liza listening, music notes in the air, Chulkaturin and the host at the back",
    "24_corner_watchman": "A moonlit night: a man in a long cloak and a wide hat with a knife in his hand at a fence corner, a watchman under a lantern further down the street",
    "24b_ozhogin_hint": "The stout host in a plum coat raises a finger in the study while Chulkaturin hears him out",
    "25_prince_charm": "The prince in his blue coat talks in a ring of admiring ladies, a table of pastries and a samovar at the side",
    "26_pomade_shop": "A snowy town street in front of a small shop: Chulkaturin and a bearded man in a brown coat",
    "27_ball_hall": "A bright ballroom with tall windows and chandeliers, couples gathering for the dance and Chulkaturin alone at the side",
    "28_mazurka_lady": "The ballroom dimmed: a lady in lilac and the prince beginning the mazurka while Chulkaturin looks on",
    "29_confidente": "Ladies in a row for the figure called la confidente, Chulkaturin and another man standing off to the right",
    "30_challenge": "Two men face each other in a darkened hall, the lancer with black moustaches and Chulkaturin, a glove falling between them",
    "31_colonel_room": "The colonel’s room: Chulkaturin and the lancer on either side of a desk on which two swords lie",
    "32_duel_grove": "At dawn in a birch grove the two duellists in white shirts face each other with pistols, seconds standing by",
    "33_pistol_shot": "The shot: a flash and smoke from a pistol in the grove, the seconds looking on",
    "35_town_turns": "In the town street a row of men turn their backs as Chulkaturin walks past, one raising a hand",
    "36_carriage_meeting": "A road meeting: a dark carriage with the prince and Liza, Chulkaturin standing at the roadside",
    "37_church_liza": "A little church with candles: Liza in white before the icon, two old women in kerchiefs and Chulkaturin at the side",
    "38_pandopipoulo": "A shop front with a sign, a dark curly-haired Greek shopkeeper in a coat talking to Chulkaturin",
    "39_ozhogin_study": "The host’s study: the stout man at his desk lit by a candle, Chulkaturin standing before him",
    "40_liza_cold": "Liza in blue turns away from Chulkaturin in the cold drawing room",
    "40b_dinner_silence": "A silent dinner under the lamp: the host, his wife, Liza and Chulkaturin around the table",
    "41_garden_path": "Liza and Chulkaturin meet on a garden path in spring, flowers in the grass",
    "42_summerhouse": "Liza and Chulkaturin side by side in a summerhouse in the rain",
    "43_liza_accepts": "The same summerhouse, the rain easing, a warm light over the two of them",
    "44_thaw_room": "The thaw: drops falling from the window frame while the sick man writes at his desk in a white shirt",
    "45_dog_trezor": "Chulkaturin in his white shirt standing by the stove with the old dog Trezor on the rug",
    "46_last_sun": "The last spring sun over a green field and a small house, Chulkaturin in his shirt in the doorway and birds in the sky",
}
FOCUS = {n: [[0.5, 0.55], [0.3, 0.62], [0.72, 0.6]] for n in ALT}
FOCUS.update({
    "01_study_doctor": [[0.35, 0.55], [0.76, 0.6], [0.5, 0.35]], "02_parents": [[0.3, 0.62], [0.66, 0.6], [0.8, 0.35]], "03_sparrow_window": [[0.42, 0.32], [0.78, 0.65], [0.12, 0.7]],
    "04_rickman_hall": [[0.3, 0.65], [0.8, 0.55], [0.5, 0.45]], "05_father_night": [[0.5, 0.55], [0.8, 0.7], [0.27, 0.8]], "06_old_garden": [[0.4, 0.6], [0.65, 0.6], [0.78, 0.35]],
    "09_fifth_horse": [[0.3, 0.7], [0.82, 0.55], [0.5, 0.5]], "10_town_o": [[0.5, 0.5], [0.87, 0.78], [0.2, 0.55]], "15_grove_walk": [[0.3, 0.7], [0.68, 0.7], [0.85, 0.85]],
    "16_sunset_cliff": [[0.5, 0.65], [0.5, 0.4], [0.88, 0.85]], "17_carriage_dusk": [[0.65, 0.65], [0.2, 0.9], [0.55, 0.4]], "20_mirror": [[0.35, 0.6], [0.52, 0.65], [0.85, 0.3]],
    "24_corner_watchman": [[0.34, 0.6], [0.73, 0.65], [0.7, 0.2]], "46_last_sun": [[0.5, 0.65], [0.72, 0.22], [0.5, 0.4]],
})
FX = {"01_study_doctor": "flicker", "05_father_night": "flicker", "08_snow_window": "snow", "10_town_o": None, "11_nurse_dialogue": "flicker", "18_desk_morning": "snow",
      "23_first_evening": "flicker", "23b_liza_listens": "flicker", "40b_dinner_silence": "flicker", "42_summerhouse": "rain", "43_liza_accepts": "rain", "44_thaw_room": "flicker"}
FX = {k: v for k, v in FX.items() if v}

SRC_EN = ("Russian text from ru.wikisource.org (a copy of the text on az.lib.ru, the edition of the author’s Complete Works), compared with az.lib.ru; a few plain scan errors were corrected "
          "and the old spelling of the words in the manuscript scribbles was kept. The English translation was made for this edition, paragraph for paragraph.")
SRC_RU = ("Текст из русской Викитеки (копия текста az.lib.ru по собранию сочинений автора), сверенный с az.lib.ru; исправлено несколько явных ошибок распознавания. "
          "Перевод на английский сделан для этого издания, абзац за абзацем.")

rows = json.load(open("The_Diary_of_a_Superfluous_Man_voice_script.json"))
byid = {r["id"]: r for r in rows}
scenes = json.load(open("scenes.json"))
first_para = {s["art"]: (byid[s["id"]]["part"], byid[s["id"]]["paragraph"]) for s in scenes}


def fig(art, cap, cap_ru):
    part, p = first_para[art]
    return {"part": part, "after": max(1, p - 1), "art": art, "caption": cap, "caption_ru": cap_ru}


B = {
    "slug": "the-diary-of-a-superfluous-man",
    "prefix": "The_Diary_of_a_Superfluous_Man",
    "lang": "en",
    "title": "The Diary of a Superfluous Man",
    "author": "Ivan Turgenev",
    "author_ru": "Иван Тургенев",
    "year": 1850,
    "title_original": "Дневник лишнего человека",
    "publication_note": "written in 1849 and first published in «Отечественные записки», 1850; the title gave the “superfluous man” to Russian literature",
    "source_note": SRC_EN,
    "translated_from": "the Russian original",
    "parts": K,
    "names": dict(zip(K, EN)),
    "art": {"I": "01_study_doctor", "II": "03_sparrow_window", "III": "07_cold_morning", "IV": "08_snow_window", "V": "12_ozhogin_house", "VI": "18_desk_morning",
            "VII": "21_drawing_room", "VIII": "26_pomade_shop", "IX": "36_carriage_meeting", "X": "39_ozhogin_study", "XI": "44_thaw_room", "XII": "46_last_sun"},
    "figures": [fig("06_old_garden", "The old garden of his childhood", "Старый сад его детства"), fig("09_fifth_horse", "The fifth horse", "Пятая лошадь"),
                fig("15_grove_walk", "A walk in the grove", "Прогулка в роще"), fig("16_sunset_cliff", "The sunset over the water", "Закат над рекой"),
                fig("24_corner_watchman", "At the fence corner", "У угла забора"), fig("27_ball_hall", "The ball", "Бал"),
                fig("32_duel_grove", "The duel in the grove", "Дуэль в роще"), fig("42_summerhouse", "The summerhouse in the rain", "Беседка в дождь"),
                fig("45_dog_trezor", "Trezor", "Трезор")],
    "scenes": scenes,
    "art_alt": ALT,
    "focus": FOCUS,
    "fx": FX,
    "glossary": [
        ["superfluous man", "a figure of Russian literature: an educated, gifted man with no place and no part to play in the world around him. Turgenev’s title gave the type its name."],
        ["district doctor", "a provincial physician; here he has just told Chulkaturin that he has only a few weeks to live."],
        ["Terentyevna", "the old family nurse who looks after Chulkaturin, scolds him and brings him tea."],
        ["district town", "a small provincial town far from the capitals; Turgenev only calls it O."],
        ["fifth horse", "an extra, loosely harnessed horse tied alongside the four; to a traveller it was a bad sign of a poor post-stage."],
        ["Prince N.", "a visiting Petersburg aristocrat; the story never gives his full name."],
        ["mazurka", "a Polish dance, the centre of a nineteenth-century ball; its figures included la confidente."],
        ["duel", "a fight with pistols between gentlemen; officers, such as the lancer Koloberdyaev, were expected to settle insults this way."],
        ["lancer", "an officer of a cavalry regiment armed with lances."],
        ["verst", "an old Russian measure of distance, about a kilometre."],
        ["old spelling", "before the reform of 1918 Russian used extra letters; Chulkaturin’s scribbled notes keep one of them."]],
    "thumb_art": "20_mirror",
    "thumb_position": "40% 50%",
    "thumb_sub": "A NOVELLA<br>FULL-CAST AUDIOBOOK",
    "cover_bg": ["#2a2438", "#17121a"],
    "summary": "A district man learns that he has weeks to live and writes his diary to say, at last, who he was: the story of a love that went to another man, a duel he fought for nothing and the one woman he never managed to keep.",
    "site_description": "In the last days of March, a provincial gentleman, Chulkaturin, is told by his doctor that he will not see the summer. Since nothing is left to lose, he sits down to write his life. He tells of a childhood without luck, of a small town, and of the Ozhogin family, where he falls in love with the young Liza; and then of the arrival of a Petersburg prince, of jealousy, a duel for a trifle, and the cold ending of it all. A short, bitter and very funny confession that gave Russian literature the name of its most enduring type, the superfluous man.",
    "tags": ["Turgenev", "Ivan Turgenev", "The Diary of a Superfluous Man", "superfluous man", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "novella", "public domain", "English audiobook"],
    "hashtags": "#Turgenev #audiobook #classicliterature #russianliterature #publicdomain",
    "episodes": [
        {"title": "The Doctor and the Ozhogins", "from_part": "I", "to_part": "VI", "thumb_art": "16_sunset_cliff",
         "blurb": "Told that he has weeks left, Chulkaturin writes down his life: a cold childhood, a provincial town, and the house where he finds, for a few weeks, a reason to be happy.",
         "title_ru": "Доктор и Ожогины",
         "blurb_ru": "Узнав, что ему осталось несколько недель, Чулкатурин записывает свою жизнь: холодное детство, уездный городок и дом, где ему на короткое время нашлось чем быть счастливым."},
        {"title": "The Prince", "from_part": "VII", "to_part": "VIII", "thumb_art": "28_mazurka_lady",
         "blurb": "A Petersburg prince arrives and charms the whole house. Chulkaturin watches, burns, and gets himself into a duel over a trifle.",
         "title_ru": "Князь",
         "blurb_ru": "Приезжает петербургский князь и очаровывает весь дом. Чулкатурин смотрит, горит и вызывает на дуэль из-за пустяка."},
        {"title": "The Last Days", "from_part": "IX", "to_part": "XII", "thumb_art": "42_summerhouse",
         "blurb": "After the duel, Liza, a rejection, a short unexpected tenderness and the end of the diary.",
         "title_ru": "Последние дни",
         "blurb_ru": "После дуэли: Лиза, отказ, короткая неожиданная нежность и конец дневника."}],
    "ru": {
        "title": "Дневник лишнего человека",
        "author": "Иван Тургенев",
        "names": dict(zip(K, RU)),
        "note": "Повесть 1850 года (написана в 1849-м). Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU,
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия частей и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "В последних числах марта уездный помещик Чулкатурин узнаёт от доктора, что до лета не доживёт, и садится писать свою жизнь. Он рассказывает о неудачном детстве, о городке О. и о семействе Ожогиных, где влюбляется в молодую Лизу; потом о приезде петербургского князя, ревности, дуэли из-за пустяка и холодном конце всего. Короткая, горькая и очень смешная исповедь, давшая русской литературе название самого устойчивого её типа — лишнего человека.",
        "thumb_sub": "ПОВЕСТЬ<br>АУДИОКНИГА ПО РОЛЯМ",
        "hashtags": "#Тургенев #аудиокнига #русскаяклассика #лишнийчеловек #общественноедостояние",
        "tags": ["Тургенев", "Иван Тургенев", "Дневник лишнего человека", "лишний человек", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "повесть", "слушать книгу"],
    },
}
used = {s["art"] for s in scenes}
assert used == set(NAMES) == set(ALT) == set(FOCUS) and set(B["art"].values()) <= used and set(FX) <= used and {f["art"] for f in B["figures"]} <= used, (used ^ set(NAMES))
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures")
