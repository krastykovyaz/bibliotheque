#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json (build_inputs.py)."""
import json

K = ["I", "II", "III", "IV", "V", "VI"]
EN = ["The Little Dog Speaks", "Pens for His Excellency", "The Dogs' Correspondence", "The Throne of Spain", "Ferdinand the Eighth", "Madrid"]
RU = ["Собачонка заговорила", "Перья для его превосходительства", "Переписка собачонок", "Испанский престол", "Фердинанд VIII", "Мадрид"]
ART = ["02_rain_street", "05_section_chief", "11_medji_writing", "20_mirror_general", "23_year_2000", "28b_moon_window"]
ALT = {
    "02_rain_street": "A rainy Petersburg street: a clerk under an umbrella watches a young lady step from a carriage, her little dog beside her",
    "04_study_quills": "A clerk mending a great fan of quill pens in a director's study lined with books",
    "05_section_chief": "A section chief with a curled topknot and a gold chain scolds a clerk in an office",
    "11_medji_writing": "A little dog sits on a cushion writing a letter by candlelight",
    "15_dog_window_spring": "The little dog at a spring window, looking at the other dogs in the yard",
    "20_mirror_general": "A clerk before a mirror in which he sees himself as a general with epaulettes and a blue ribbon",
    "23_year_2000": "The clerk wearing a crown, while his old cook holds up a calendar leaf with the number 43",
    "26_mantle": "The clerk by candlelight in a mantle roughly sewn from his uniform coat",
    "28b_moon_window": "A bare room with a barred window; outside, the earth is coming down on a moon full of noses",
    "31_troika": "A troika flying through the night sky above Russian huts and a forest"}
FIG = [("I", 4, "04_study_quills", "He mends all the pens in the director's study.", "В кабинете директора он перечинил все перья."),
       ("III", 13, "15_dog_window_spring", "“Ah, my dear! how perceptible is the approach of spring.”", "«Ах, милая! как ощутительно приближение весны»."),
       ("V", 3, "26_mantle", "The royal mantle, sewn from a new uniform coat.", "Королевская мантия из нового вицмундира."),
       ("VI", 3, "31_troika", "“Give me a troika of horses swift as the whirlwind!”", "«Дайте мне тройку быстрых, как вихорь, коней!»")]
RAIN = ["02_rain_street", "02b_two_dogs"]
FLICKER = ["04_study_quills", "10_letters_candle", "11_medji_writing", "17_turtle_clerk", "18_wedding_news", "19_torn_letters", "21_newspapers_spain", "26_mantle"]
FOCUS = {"01_morning_boots": [[0.5, 0.55], [0.27, 0.65], [0.47, 0.25], [0.83, 0.65]], "02_rain_street": [[0.55, 0.55], [0.17, 0.6], [0.45, 0.7], [0.72, 0.7]],
         "02b_two_dogs": [[0.4, 0.65], [0.25, 0.65], [0.58, 0.65], [0.76, 0.3]], "03_zverkov_house": [[0.5, 0.4], [0.5, 0.7], [0.75, 0.65], [0.2, 0.75]],
         "04b_handkerchief": [[0.55, 0.5], [0.45, 0.35], [0.7, 0.78]], "11_medji_writing": [[0.4, 0.6], [0.3, 0.5], [0.65, 0.55], [0.77, 0.28]],
         "23_year_2000": [[0.46, 0.45], [0.46, 0.32], [0.77, 0.32]], "28b_moon_window": [[0.5, 0.35], [0.5, 0.42], [0.18, 0.65], [0.62, 0.2]],
         "31_troika": [[0.5, 0.5], [0.6, 0.45], [0.66, 0.84], [0.2, 0.2]]}
scenes = json.load(open("scenes.json"))

B = {
    "slug": "diary-of-a-madman",
    "prefix": "Diary_of_a_Madman",
    "lang": "en",
    "title": "Diary of a Madman",
    "author": "Nikolai Gogol",
    "author_ru": "Николай Гоголь",
    "year": 1835,
    "title_original": "Записки сумасшедшего",
    "publication_note": "written in 1834, first published in Gogol's collection «Арабески» (Arabesques), 1835, as «Клочки из записок сумасшедшего»",
    "source_note": "Russian text from ru.wikisource.org, checked against ilibrary.ru. The story has no chapters: the six parts and their titles belong to this edition; the dates are Gogol's.",
    "translated_from": "the Russian original",
    "parts": K,
    "names": dict(zip(K, EN)),
    "art": dict(zip(K, ART)),
    "figures": [{"part": p, "after": n, "art": a, "caption": c, "caption_ru": r} for p, n, a, c, r in FIG],
    "scenes": scenes,
    "art_alt": ALT,
    "focus": FOCUS,
    "fx": {**{a: "rain" for a in RAIN}, **{a: "flicker" for a in FLICKER}},
    "glossary": [
        ["titular councillor", "a civil servant of the ninth of the fourteen ranks: below the line that mattered."],
        ["court councillor", "the seventh rank, two steps higher; the section chief's."],
        ["collegiate registrar", "the fourteenth and lowest rank."],
        ["gentleman of the bedchamber", "kammerjunker, a junior title at the imperial court."],
        ["that Jew", "the original uses an insulting word, as Poprishchin does of whoever crosses him."],
        ["decatised", "cloth steamed so that it neither shrinks nor shines."],
        ["Ruch", "a fashionable Petersburg tailor."],
        ["Little Bee", "“The Northern Bee”, a popular Petersburg newspaper."],
        ["Filatka", "the simpleton hero of a popular stage farce."],
        ["Gorokhovaya, Meshchanskaya, Stolyarnaya", "streets in central Petersburg, near the Kokushkin Bridge."],
        ["yat (ѣ)", "an old Russian letter, a trap for poor spellers."],
        ["Finnish women", "in the Russian, “Chukhonki”: Finnish women often worked in Petersburg as servants."],
        ["sliding hills", "wooden ice-hills put up for holiday crowds."],
        ["donna", "the Spanish succession quarrel of 1833: the throne passed to a child queen, Isabella II."],
        ["leases", "profitable leases of state land, granted as a reward to officials."],
        ["Polignac", "chief minister of France until the revolution of 1830."],
        ["Dey of Algiers", "the ruler of Algiers, deposed by the French in 1830."]],
    "thumb_art": "23_year_2000",
    "thumb_position": "50% 50%",
    "cover_bg": ["#12163a", "#171020"],
    "summary": "A middle-aged copying clerk in Petersburg hears two little dogs talking, steals their letters, and learns from the newspapers that Spain has no king. Gogol's tale is wildly funny until it is unbearable.",
    "site_description": "Aksenty Ivanovich Poprishchin, titular councillor, forty-two, mends quills for His Excellency and is hopelessly in love with His Excellency's daughter. One rainy morning he hears her little dog speak. He gets hold of the dog's letters, and what they say about him is more than he can bear. Soon the dates in his diary begin to slip: the year 2000, the 86th of Martober, a day without any date at all. Gogol's comic and heartbreaking story of 1835, in a new English translation with original illustrations. A book for adult readers.",
    "tags": ["Gogol", "Nikolai Gogol", "Diary of a Madman", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "public domain", "English audiobook", "Petersburg Tales"],
    "hashtags": "#Gogol #audiobook #classicliterature #russianliterature #publicdomain",
    "ru": {
        "title": "Записки сумасшедшего",
        "author": "Николай Гоголь",
        "names": dict(zip(K, RU)),
        "note": "Повесть, напечатанная в 1835 году. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": "Текст с ru.wikisource.org, сверен с ilibrary.ru. Деление на шесть частей и их названия принадлежат этому изданию; даты — гоголевские.",
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия частей и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Титулярный советник Аксентий Иванович Поприщин, сорока двух лет, чинит перья для его превосходительства и безнадежно влюблен в его дочь. Однажды дождливым утром он слышит, как заговорила ее собачонка. Он добывает переписку двух собачонок, а потом узнает из газет, что в Испании упразднен престол, и даты в его дневнике начинают путаться: год 2000, 86 мартобря, день без числа. Смешная и страшная повесть Гоголя из петербургского цикла. Книга для взрослых читателей.",
        "thumb_sub": "ПОВЕСТЬ<br>АУДИОКНИГА ПО РОЛЯМ",
        "hashtags": "#Гоголь #аудиокнига #русскаяклассика #запискисумасшедшего #общественноедостояние",
        "tags": ["Гоголь", "Николай Гоголь", "Записки сумасшедшего", "Поприщин", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "Петербургские повести", "слушать книгу"],
    },
}
used = {s["art"] for s in scenes}
assert used >= set(ART), set(ART) - used
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes")
