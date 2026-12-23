#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json and the row table (build_inputs.py); picture names from make_art.py."""
import json
from make_art import NAMES

K = ["I", "II", "III", "IV", "V", "VI"]
EN = ["The First Night", "The Second Night", "Nastenka’s Story", "The Third Night", "The Fourth Night", "The Morning"]
RU = ["Ночь первая", "Ночь вторая", "История Настеньки", "Ночь третья", "Ночь четвёртая", "Утро"]

ALT = {
    "01_fontanka_old_man": "On the Fontanka embankment in the late afternoon the young Dreamer and the grave old man with a golden-knobbed cane almost raise their hats to each other",
    "02_houses_speak": "A row of Petersburg house fronts with little doors like mouths; a pale-pink house is being painted yellow from scaffolding while the Dreamer looks up at it",
    "03_empty_study": "The Dreamer’s green, cobwebbed room: he sits at the table looking over the chairs while old Matryona stands with her hands on her hips",
    "04_dacha_exodus": "A street by the river crowded with carts piled with sofas, chairs and tables, a cook perched on top, boats loaded with furniture behind, and the Dreamer left standing alone",
    "05_town_gate_fields": "Beyond the city gate: a striped barrier, a road into sunlit fields and the Dreamer walking out with a light heart, travellers with cigars driving past",
    "08_girl_at_railing": "A white night on the canal: a girl in a yellow hat and black mantilla leans on the railing, weeping, while the Dreamer approaches from far along the embankment",
    "09_drunk_gentleman_stick": "On the pavement at night the girl hurries away, a reeling gentleman in a frock coat chases her and the Dreamer runs in with his knotty stick",
    "10_arm_in_arm_lamplight": "Under a street lamp the Dreamer and the girl stand arm in arm, her hand still trembling",
    "11_confession_under_lamp": "The Dreamer speaks eagerly to the girl beside the canal under the lamps, one hand raised, she listening with her head turned aside",
    "11b_dream_romances": "The Dreamer and the girl at the lamp, with pale, half-seen ghost women of his dreams drifting around them",
    "12_parting_at_lane": "At the mouth of a dark lane between tall houses the girl turns back to the Dreamer to say goodbye, a lamp glowing beside them",
    "12b_dont_fall_in_love": "The girl stands with her finger raised, warning the Dreamer not to fall in love with her, while he holds out his hand to her",
    "13_walking_all_night": "Dawn colours over the canal and a small bridge; the Dreamer walks home alone and light-hearted along the empty embankment",
    "14_second_night_meeting": "On the second night the girl laughs and presses both of the Dreamer’s hands as they meet on the embankment",
    "15_grandmother_pinned": "A warm lamplit room: the blind grandmother in her armchair with her knitting, and Nastenka beside her with her dress pinned to the old woman’s",
    "16_bench_by_the_canal": "The Dreamer and Nastenka sit side by side on a bench by the canal under a white-night sky",
    "18_dreamers_corner": "A green, smoke-stained, cobwebbed room: the lonely dreamer at his table by a lamp, with faint curls of smoke in the air",
    "18c_visitor_flees": "The same room: a visitor grabs his hat to leave while his embarrassed host holds his hand, and a ruffled kitten hides under a chair",
    "18b_tell_it_less_beautifully": "On the bench the Dreamer makes a solemn speech with a raised hand while Nastenka laughs",
    "19_dusk_walk_dreaming": "At sunset along the canal the Dreamer walks with a dreamy smile, golden threads of fancy woven across the evening sky above him",
    "20_lost_old_lady": "A respectable old lady in a bonnet stops the startled Dreamer in the street to ask the way, while a little girl laughs at him",
    "21_evening_room_matryona": "Evening in the dark room: the Dreamer in his armchair with a pipe, a book fallen beside him, and the kitchen glowing through the door where Matryona makes coffee",
    "22_dream_pageant": "A night of dreams: round medallions of a crowned poet, a castle, a duel, a ball and a little house float above the Dreamer in his room",
    "23_dream_garden": "A dreamed garden gone wild, a moss-grown path, an old house with a lit window and two pale lovers walking hand in hand",
    "24_dream_palazzo_ball": "A balcony of a southern palazzo hung with myrtle and roses, the lit ball behind: a lady lifts her mask and falls into the arms of the Dreamer",
    "26_nastenka_touched": "On the bench Nastenka wipes away a tear and the Dreamer sits beside her with his head bowed, moved",
    "27_anniversary_walks": "In autumn dusk the Dreamer walks alone along the same embankment, yellow leaves falling, a pale ghost of the past beside him",
    "28_hands_pact": "Under the moon on the bench the Dreamer and Nastenka clasp hands over the pact of their friendship",
    "29_fekla_runs": "A room by lamplight: the blind grandmother asleep in her chair, deaf Fekla running off with the pin and Nastenka slipping out of the door",
    "30_old_wooden_house": "The grandmother’s small old wooden house with three windows and an attic, and the new young lodger arriving at the gate with his bag",
    "32_reading_scott": "In the lamplit room Nastenka reads a novel aloud while the grandmother knits, a pile of the lodger’s books on the table",
    "33_stairs_meeting": "On the dim staircase Nastenka, blushing, stops while the young lodger on the steps below speaks to her",
    "34_barber_of_seville": "In a theatre box under red curtains Nastenka, her grandmother and the lodger watch the stage of The Barber of Seville",
    "35_pining_nastenka": "By the rainy window Nastenka sits thin and pale, her head bent, while the grandmother knits beside her",
    "37_bundle_to_mezzanine": "In the attic room by candlelight Nastenka stands at the door with her bundle and the startled lodger rises to meet her",
    "37b_promise_of_a_year": "The lodger takes Nastenka’s hand and promises that they will be happy in a year; her bundle lies on the bed",
    "38_bench_a_year_ago": "A year ago, in memory: Nastenka and the lodger on the bench by the canal at ten o’clock at night",
    "39_writing_the_letter": "The Dreamer dictates a letter on the bench while Nastenka holds the paper and listens",
    "40_rosina_letter": "Nastenka puts the sealed letter into the Dreamer’s hand and they laugh, music notes floating in the air",
    "42_rainy_day_window": "A rainy day: the Dreamer stands by the window of his room, head bowed, looking at the dripping glass",
    "43_third_night_waiting": "On the third night Nastenka sits happy on the bench, waiting for him, and the Dreamer beside her feels sad",
    "44_footsteps_in_the_dark": "Footsteps in the dark: a stranger’s silhouette approaches along the embankment and the two start, but it is not he",
    "45_clock_strikes_eleven": "A lit tower clock shows eleven; Nastenka counts the strokes with her face anxious, the Dreamer beside her",
    "47_nastenka_compares": "Nastenka walks beside the Dreamer along the canal talking earnestly, her head a little bowed",
    "49_rain_at_her_lane": "The Dreamer, soaked and alone, stands in the rain at the corner before the lit windows of her house",
    "50_nastenka_at_railing": "The fourth night: Nastenka stands at the railing exactly as on the first night, waiting",
    "50b_nastenka_bitter": "Nastenka, tears on her cheeks, pours out her bitterness with her hand raised, the Dreamer listening, helpless",
    "52_the_confession": "The Dreamer stands, rising from the bench, one hand to his heart, confessing his love while Nastenka looks up at him in astonishment",
    "52b_tears_may_flow": "The Dreamer stands weeping, tears on his face; Nastenka sits on the bench holding out her hand to him",
    "53_head_on_shoulder": "Under the moon Nastenka lays her head on the Dreamer’s shoulder and weeps",
    "53b_she_declares": "Nastenka, standing, holds out her hand to the Dreamer and tells him that she will love him",
    "54_like_children": "The Dreamer and Nastenka laugh and run along the embankment hand in hand like two children",
    "56_wandering_in_a_haze": "Arm in arm, the two walk past a row of glowing lamps in the pale night, as if in a mist",
    "58_the_young_man_passes": "A moon and a yellow cloud over the canal; a young man in a blue coat passes the Dreamer and Nastenka and stops to look",
    "59_she_runs_to_him": "Nastenka flies toward the young man with her hand outstretched, while the Dreamer stands alone under the moon",
    "61_matryona_brings_letter": "On a rainy morning old Matryona holds out a letter to the feverish Dreamer at his desk",
    "62_nastenkas_letter": "The Dreamer reads Nastenka’s letter by the rainy window, the paper glowing in his hand",
    "63_matryona_cobweb": "Matryona stands with her broom beside the swept ceiling and the Dreamer, aged by loneliness, looks at her; the room seems faded",
}
FOCUS = {n: [[0.5, 0.55], [0.33, 0.62], [0.68, 0.62]] for n in ALT}
FOCUS.update({
    "01_fontanka_old_man": [[0.45, 0.6], [0.32, 0.62], [0.72, 0.6]], "02_houses_speak": [[0.45, 0.4], [0.2, 0.5], [0.8, 0.8]], "04_dacha_exodus": [[0.4, 0.6], [0.82, 0.7], [0.15, 0.6]],
    "05_town_gate_fields": [[0.5, 0.65], [0.15, 0.5], [0.8, 0.35]], "08_girl_at_railing": [[0.5, 0.7], [0.16, 0.8], [0.7, 0.45]], "13_walking_all_night": [[0.58, 0.7], [0.3, 0.55], [0.8, 0.3]],
    "22_dream_pageant": [[0.5, 0.65], [0.2, 0.3], [0.8, 0.3]], "23_dream_garden": [[0.45, 0.65], [0.5, 0.4], [0.2, 0.5]], "24_dream_palazzo_ball": [[0.52, 0.65], [0.5, 0.3], [0.3, 0.5]],
    "34_barber_of_seville": [[0.5, 0.7], [0.45, 0.3], [0.8, 0.75]], "45_clock_strikes_eleven": [[0.7, 0.3], [0.4, 0.7], [0.5, 0.55]], "58_the_young_man_passes": [[0.55, 0.3], [0.38, 0.7], [0.8, 0.65]],
})
FX = {"15_grandmother_pinned": "flicker", "21_evening_room_matryona": "flicker", "32_reading_scott": "flicker", "37_bundle_to_mezzanine": "flicker", "37b_promise_of_a_year": "flicker",
      "34_barber_of_seville": "flicker", "29_fekla_runs": "flicker", "35_pining_nastenka": "rain", "42_rainy_day_window": "rain", "49_rain_at_her_lane": "rain", "61_matryona_brings_letter": "rain",
      "62_nastenkas_letter": "rain", "27_anniversary_walks": "leaves"}

SRC_EN = ("Russian text from ru.wikisource.org, compared with the copy on az.lib.ru; a few plain scan errors were corrected (a list is kept in the production notes). "
          "The English translation was made for this edition, paragraph for paragraph.")
SRC_RU = ("Текст из русской Викитеки, сверенный с az.lib.ru; исправлено несколько явных ошибок распознавания. Перевод на английский сделан для этого издания, абзац за абзацем.")

rows = json.load(open("White_Nights_voice_script.json"))
byid = {r["id"]: r for r in rows}
scenes = json.load(open("scenes.json"))
first_para = {s["art"]: (byid[s["id"]]["part"], byid[s["id"]]["paragraph"]) for s in scenes}


def fig(art, cap, cap_ru):
    """a picture in the reading edition: before the paragraph where its scene begins (the paragraph count of the PDF skips the epigraph line of part I)"""
    part, p = first_para[art]
    return {"part": part, "after": max(1, p - (2 if part == "I" else 1)), "art": art, "caption": cap, "caption_ru": cap_ru}


B = {
    "slug": "white-nights",
    "prefix": "White_Nights",
    "lang": "en",
    "title": "White Nights",
    "author": "Fyodor Dostoevsky",
    "author_ru": "Фёдор Достоевский",
    "year": 1848,
    "title_original": "Белые ночи",
    "publication_note": "first published in «Отечественные записки», December 1848; subtitled “A Sentimental Novel (From the Memoirs of a Dreamer)”",
    "source_note": SRC_EN,
    "translated_from": "the Russian original",
    "parts": K,
    "names": dict(zip(K, EN)),
    "art": {"I": "01_fontanka_old_man", "II": "14_second_night_meeting", "III": "29_fekla_runs", "IV": "42_rainy_day_window", "V": "50_nastenka_at_railing", "VI": "61_matryona_brings_letter"},
    "figures": [fig("05_town_gate_fields", "Beyond the city gate", "За заставой"), fig("11_confession_under_lamp", "The first walk", "Первая прогулка"),
                fig("15_grandmother_pinned", "Pinned to grandmother’s dress", "Пришпилена к бабушкину платью"), fig("18_dreamers_corner", "The dreamer’s corner", "Угол мечтателя"),
                fig("26_nastenka_touched", "“Can it be that you have lived like that?”", "«Неужели вы так прожили всю жизнь?»"),
                fig("34_barber_of_seville", "The Barber of Seville", "«Севильский цирюльник»"), fig("39_writing_the_letter", "The letter", "Письмо"),
                fig("45_clock_strikes_eleven", "Eleven o’clock", "Одиннадцать часов"), fig("52_the_confession", "The confession", "Признание"),
                fig("58_the_young_man_passes", "The yellow cloud", "Жёлтое облако")],
    "scenes": scenes,
    "art_alt": ALT,
    "focus": FOCUS,
    "fx": FX,
    "glossary": [
        ["white nights", "the weeks around midsummer when, at Petersburg’s latitude, the sky never grows fully dark and the city glows in a pale twilight all night long."],
        ["the Dreamer", "Dostoevsky’s name for a lonely city man who lives in daydreams instead of life; the narrator never gives his own name."],
        ["Petersburg", "the capital of the Russian Empire, built on the Neva and its canals; in summer everybody who could left it for the country."],
        ["dacha", "a summer cottage outside the city, where well-off Petersburgers moved from May to autumn."],
        ["Fontanka, Nevsky", "a river-canal in the middle of Petersburg, and the city’s main avenue, the Nevsky Prospect."],
        ["the Celestial Empire", "an old name for China; the “colour of the Celestial Empire” is yellow."],
        ["mezzanine", "a small upper storey or attic room under the roof of a house, here let to lodgers."],
        ["The Barber of Seville", "Rossini’s comic opera of 1816; Rosina is its heroine, and the lodger takes the old woman and Nastenka to see it."],
        ["Walter Scott", "the Scottish novelist, hugely popular in Russia; Nastenka and her grandmother read his Ivanhoe and other novels aloud."],
        ["the Dreamer’s heroes", "Diana Vernon, Clara Mowbray, Effie Deans, Minna and Brenda are heroines of Scott’s novels; Hoffmann is the German writer of fantastic tales; Robert is Meyerbeer’s opera Robert the Devil; the “little house in Kolomna” is Pushkin’s poem."],
        ["twelve hundred", "twelve hundred roubles a year, a small but decent salary for a clerk."],
        ["the epigraph", "the lines of Turgenev’s poem at the head of the story, quoted from memory: “Or was he created to be, if only for a moment, near to your heart?”"]],
    "thumb_art": "10_arm_in_arm_lamplight",
    "thumb_position": "50% 55%",
    "thumb_sub": "A NOVEL<br>AUDIOBOOK",
    "cover_bg": ["#1c2644", "#0e1226"],
    "summary": "A lonely young Petersburg dreamer meets a weeping girl on a canal embankment and, over four white nights, learns what it is to be listened to, to hope and to love; and what it costs.",
    "site_description": "For eight years a poor young clerk has lived in Petersburg without friends, in a world of daydreams. One night in June, as the city empties for the summer, he meets a girl weeping on the canal embankment, and sees her home. For four white nights they meet on the same embankment. He tells her about his strange, solitary life; she tells him of her blind grandmother, a lodger in the attic and a promise made a year ago. The Dreamer, who has never been loved, tries to help her find her young man, and falls in love with her himself. Dostoevsky’s early masterpiece, subtitled “a sentimental novel”, is a tender, funny and heartbreaking picture of loneliness, and of how short and how enough a moment of happiness can be.",
    "tags": ["Dostoevsky", "Fyodor Dostoevsky", "White Nights", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "novel", "public domain", "St Petersburg", "English audiobook"],
    "hashtags": "#Dostoevsky #WhiteNights #audiobook #classicliterature #russianliterature #publicdomain",
    "episodes": [
        {"title": "The First and Second Nights", "from_part": "I", "to_part": "II", "to_paragraph": 45, "thumb_art": "08_girl_at_railing",
         "chapters": [["I", 1, "The First Night: a stranger on the embankment"], ["II", 1, "The Second Night: tell me your story"], ["II", 38, "What a dreamer is"]],
         "chapters_ru": [["I", 1, "Ночь первая: незнакомка на набережной"], ["II", 1, "Ночь вторая: расскажите вашу историю"], ["II", 38, "Что такое мечтатель"]],
         "blurb": "A lonely clerk in empty summer Petersburg meets a weeping girl on a canal embankment. Over two white nights she asks him for his story, and he tells her what a dreamer is.",
         "title_ru": "Первая и вторая ночи",
         "blurb_ru": "Одинокий чиновник в опустевшем летнем Петербурге встречает на набережной плачущую девушку. Две белые ночи она просит рассказать, кто он, и он рассказывает, что такое мечтатель."},
        {"title": "The Dreamer’s Confession and Nastenka’s Story", "from_part": "II", "from_paragraph": 46, "to_part": "III", "thumb_art": "39_writing_the_letter",
         "chapters": [["II", 46, "A dreamer’s evening"], ["II", 48, "“Have you really lived like that?”"], ["III", 1, "Nastenka’s Story: the grandmother, the pin and the lodger"], ["III", 63, "The letter"]],
         "chapters_ru": [["II", 46, "Вечер мечтателя"], ["II", 48, "«Неужели вы так прожили всю жизнь?»"], ["III", 1, "История Настеньки: бабушка, булавка и жилец"], ["III", 63, "Письмо"]],
         "blurb": "The Dreamer finishes his portrait of the lonely man’s imagination, and Nastenka tells her own story: a blind grandmother, a pin, a young lodger, a promise and a letter that must be written.",
         "title_ru": "Исповедь мечтателя и история Настеньки",
         "blurb_ru": "Мечтатель договаривает свой портрет одинокого воображения, а Настенька рассказывает свою историю: слепая бабушка, булавка, молодой жилец, обещание и письмо, которое нужно написать."},
        {"title": "The Third Night, the Fourth Night and the Morning", "from_part": "IV", "to_part": "VI", "thumb_art": "59_she_runs_to_him",
         "chapters": [["IV", 1, "The Third Night: the letter and the waiting"], ["V", 1, "The Fourth Night: the confession"], ["V", 88, "He appears"], ["VI", 1, "The Morning"]],
         "chapters_ru": [["IV", 1, "Ночь третья: письмо и ожидание"], ["V", 1, "Ночь четвёртая: признание"], ["V", 88, "Он появляется"], ["VI", 1, "Утро"]],
         "blurb": "He does not come. The Dreamer, who has promised to help, confesses what he has felt all along, and Nastenka’s answer changes everything, until, on the fourth night, a young man crosses the embankment.",
         "title_ru": "Третья ночь, четвёртая ночь и утро",
         "blurb_ru": "Он не приходит. Мечтатель, обещавший помочь, признаётся в том, что чувствовал с самого начала, и ответ Настеньки меняет всё, пока на четвёртую ночь по набережной не проходит молодой человек."}],
    "ru": {
        "title": "Белые ночи",
        "author": "Фёдор Достоевский",
        "names": dict(zip(K, RU)),
        "note": "Сентиментальный роман (из воспоминаний мечтателя), 1848. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU,
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Восемь лет молодой петербургский чиновник живёт без друзей, в мире мечтаний. Июньской ночью, когда город пустеет на лето, он встречает на набережной канала плачущую девушку и провожает её домой. Четыре белые ночи они встречаются на той же набережной. Он рассказывает ей о своей странной одинокой жизни; она ему — о слепой бабушке, жильце на мезонине и обещании, данном год назад. Мечтатель, которого никогда никто не любил, хочет помочь ей найти её избранника и сам влюбляется. Ранний шедевр Достоевского — нежная, смешная и щемящая повесть об одиночестве и о том, как мало и как много может значить одна минута счастья.",
        "thumb_sub": "РОМАН<br>АУДИОКНИГА",
        "hashtags": "#Достоевский #Белыеночи #аудиокнига #русскаяклассика #общественноедостояние",
        "tags": ["Достоевский", "Фёдор Достоевский", "Белые ночи", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "сентиментальный роман", "слушать книгу"],
    },
}
used = {s["art"] for s in scenes}
assert used == set(NAMES) == set(ALT) == set(FOCUS) and set(B["art"].values()) <= used and set(FX) <= used and {f["art"] for f in B["figures"]} <= used, (used ^ set(NAMES))
assert all(e["thumb_art"] in used for e in B["episodes"]) and B["thumb_art"] in used
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures")
