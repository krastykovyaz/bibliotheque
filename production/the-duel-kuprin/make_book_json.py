#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json (build_inputs.py) and the row table; scene names are mapped to pictures by make_art.ALIAS."""
import glob, json, re
from make_art import PIC, ALIAS

K = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII", "XVIII", "XIX", "XX", "XXI", "XXII", "XXIII"]
EN = ["The Drill Ground", "A Dream of Glory", "The Pink Letter", "At the Nikolaevs’", "Nazansky", "Thoughts at the Window", "The Regimental Commander", "The Officers’ Club", "The Quadrille and the Mazurka",
      "Gymnastics", "The Company School", "Colonel Brem’s Menagerie", "Setting Out", "The Picnic", "The Review", "A Night by the Railway Cutting", "The Broken Spirit", "A Soldier’s Death and a Night Out",
      "The Night Ends", "The Court of Honour", "On the River with Nazansky", "The Last Night", "The Report"]
RU = ["Плац", "Мечты о славе", "Розовое письмо", "У Николаевых", "Назанский", "Мысли у окна", "Полковой командир", "В офицерском собрании", "Кадриль и мазурка", "Гимнастика", "В ротной школе",
      "Зверинец полковника Брема", "Сборы", "Пикник", "Смотр", "Ночь у железнодорожной выемки", "Надлом", "Смерть солдата и ночная гулянка", "Конец ночи", "Суд чести", "На реке с Назанским",
      "Последняя ночь", "Рапорт"]
ART = {"I": "01a_drill_parade_ground", "II": "02a_empty_parade_ground", "III": "03a_romashov_dusk", "IV": "04a_muddy_street", "V": "05a_nikolaev_fence", "VI": "06a_review_preparations",
       "VII": "07a_adjutant_visit", "VIII": "08a_club_house", "IX": "09a_ballroom_waltz", "X": "10a_late_morning_parade_ground", "XI": "11a_company_school_classroom",
       "XII": "12a_letter_in_romashovs_room", "XIII": "13a_road_to_house", "XIV": "14a_oak_grove_clearing", "XV": "15a_camp_life", "XVI": "16a_cutting_top", "XVII": "17a_room_khlebnikov_visit",
       "XVIII": "18a_empty_barracks_yard", "XIX": "19a_club_late_night", "XX": "20a_club_dining_room", "XXI": "21a_nazansky_bed", "XXII": "22a_dark_doorway", "XXIII": "23a_report_paper"}

ALT = {}
for f in sorted(glob.glob("tr/*.scenes.txt")):
    for l in open(f, encoding="utf-8").read().split("\n"):
        if " | " in l:
            k, v = l.split(" | ", 1)
            ALT[k.strip()] = re.sub(r"\s+", " ", v.split(";")[0].split(". ")[0].strip())[:240]
rows = json.load(open("The_Duel_Kuprin_voice_script.json"))
byid = {r["id"]: r for r in rows}
raw_scenes = json.load(open("scenes.json"))
scenes = [{"id": s["id"], "art": ALIAS.get(s["art"], s["art"])} for s in raw_scenes]
# the same picture twice in a row is one scene
merged = []
for s in scenes:
    if merged and merged[-1]["art"] == s["art"] and byid[s["id"]]["part"] == byid[merged[-1]["id"]]["part"]:
        continue
    merged.append(s)
scenes = merged
BASEALT = {n: ALT.get(n, n.replace("_", " ")).rstrip(".") + "." for n in PIC}
FOCUS = {n: [[0.5, 0.58], [0.3, 0.62], [0.72, 0.6]] for n in PIC}
FX = {n: "flicker" for n in PIC if re.search(r"night|lamp|candle|dark|bonfire|fire", n) and "night_road" not in n and "moonlit" not in n}
used = {s["art"] for s in scenes}
assert used <= set(PIC), used - set(PIC)
for k, v in ART.items():
    assert v in PIC, v
first_para = {}
for s in scenes:
    first_para.setdefault(s["art"], (byid[s["id"]]["part"], byid[s["id"]]["paragraph"]))


def fig(art, cap, cap_ru):
    part, p = first_para[art]
    return {"part": part, "after": max(1, p - 1), "art": art, "caption": cap, "caption_ru": cap_ru}


FIGS = [("01c_bek_golden_horse", "Bek-Agamalov on the golden horse", "Бек-Агамалов на золотистом коне"), ("01h_colonels_carriage", "The Colonel’s carriage", "Коляска командира полка"),
        ("02b_station_express", "The express at the station", "Курьерский поезд на станции"), ("03e_pink_letter", "The pink letter", "Розовое письмо"),
        ("04d_crochet_lesson", "Crochet by lamplight", "Вязание при лампе"), ("05c_nazansky_room", "Nazansky’s room", "Комната Назанского"), ("05f_ryazan_station", "The Ryazan station", "Рязанский вокзал"),
        ("05j_letter_read", "The letter", "Письмо"), ("06c_nursery_thread", "A memory of childhood", "Детское воспоминание"), ("07d_colonel_study", "The Colonel’s study", "Кабинет полкового командира"),
        ("07g_colonel_dinner", "The Colonel’s dinner", "Обед у полковника"), ("08b_billiard_room", "The billiard room", "Бильярдная"), ("08e_club_dining_room", "The Club dining room", "Столовая собрания"),
        ("09b_third_quadrille", "The third quadrille", "Третья кадриль"), ("09c_mazurka_quarrel", "The mazurka", "Мазурка"), ("10c_ladder_and_khlebnikov", "The gymnastic ladder", "Гимнастическая лестница"),
        ("11a_company_school_classroom", "The company school", "Ротная школа"), ("12d_brems_yard", "Colonel Brem’s yard", "Двор полковника Брема"), ("12g_the_menagerie_rooms", "The menagerie", "Зверинец"),
        ("13c_drawing_room_guests", "The drawing room", "Гостиная"), ("14b_toasts", "Toasts at the picnic", "Тосты на пикнике"), ("14f_dusk_bonfire", "The fire at dusk", "Костёр в сумерках"),
        ("14m_night_ride_home", "The ride home", "Возвращение домой"), ("15c_review_morning", "The morning of the review", "Утро смотра"), ("15e_general_arrives", "The general arrives", "Приезд генерала"),
        ("15m_march_past_general", "The march past", "Церемониальный марш"), ("15p_behind_the_tents", "Behind the tents", "За палатками"), ("16b_beet_field_path", "The beet field", "Свекловичное поле"),
        ("16i_cutting_ledge_night", "The cutting at night", "Выемка ночью"), ("17e_narcissus_window", "Narcissus", "Нарциссы"), ("18a_empty_barracks_yard", "The empty yard", "Пустой двор"),
        ("19g_dawn_street", "Dawn in the street", "Рассвет на улице"), ("20b_court_hall", "The court of honour", "Суд чести"), ("21b_mill_dam_river", "The mill dam", "Мельничная плотина"),
        ("21h_reed_clearing", "The reed clearing", "Поляна в камышах"), ("21l_sunset_return", "Sunset on the river", "Закат на реке"), ("22a_dark_doorway", "In the dark", "В темноте")]
figures = [fig(*f) for f in FIGS if f[0] in first_para]
figures = [f for f in figures if f["art"] != ART[f["part"]]]

SRC_EN = ("Russian text from ru.wikisource.org (the lib.ru text), compared word for word with az.lib.ru; 84 plain scan errors of the Wikisource copy were corrected from the other copy, "
          "all other differences (spelling variants) were left as in Wikisource. Kuprin numbers his chapters I-XXII; the report of Staff-Captain Diz that closes the story is numbered XXIII in both copies and is kept. "
          "Chapter titles and illustrations were made for this edition. The English translation was made for this edition, paragraph for paragraph.")
SRC_RU = ("Текст по Русской Викитеке (текст lib.ru), сверенный слово в слово с az.lib.ru; 84 явные ошибки распознавания в копии Викитеки исправлены по второй копии, остальные различия (варианты правописания) "
          "оставлены как в Викитеке. Главы автора пронумерованы I-XXII; рапорт штабс-капитана Дица, завершающий повесть, в обеих копиях имеет номер XXIII и сохранён. Названия глав и иллюстрации сделаны для этого издания. "
          "Перевод на английский сделан для этого издания, абзац за абзацем.")

B = {
    "slug": "the-duel-kuprin", "prefix": "The_Duel_Kuprin", "lang": "en", "title": "The Duel", "subtitle": "A Novel of the Garrison",
    "author": "Alexander Kuprin", "author_ru": "Александр Куприн", "year": 1905, "title_original": "Поединок",
    "publication_note": "first published in 1905 in the collection «Знание» (Znanie), St. Petersburg; Kuprin’s best-known novel, written after his own years as an officer of an infantry regiment",
    "source_note": SRC_EN, "translated_from": "the Russian original",
    "parts": K, "names": dict(zip(K, EN)), "art": ART, "figures": figures, "scenes": scenes,
    "art_alt": BASEALT, "focus": FOCUS, "fx": FX,
    "glossary": [
        ["second lieutenant (podporuchik)", "the lowest commissioned rank of the Russian army of 1905: the rank of Yury Romashov, a young officer of the 6th company."],
        ["lieutenant, staff-captain, captain", "the ranks above: a lieutenant (poruchik), a staff-captain (shtabs-kapitan) and a captain commanding a company of about 200 men."],
        ["colonel, lieutenant-colonel", "the regimental commander is a colonel (Shulgovich); lieutenant-colonels command battalions; soldiers address them as “Your High Honour”."],
        ["junior ensign", "a very young officer-candidate, a rank between non-commissioned officer and second lieutenant."],
        ["regiment, battalion, company", "the infantry regiment (about 3,000 men) is made of four battalions, each of four companies; the company is the officer’s daily world."],
        ["orderly (denshchik)", "a soldier assigned to an officer as servant: Gaynan, a Cheremis, is Romashov’s."],
        ["the Cheremis", "an old Russian name for the Mari, a Finno-Ugric people of the Volga region; Gaynan speaks broken Russian."],
        ["the Officers’ Club (sobranie)", "the garrison’s social centre: a hall for dances, a billiard room, a buffet and card tables; officers dined and quarrelled there."],
        ["the company school", "the barracks classroom where recruits learned the oath, ranks, regimental names and the duties of a sentry by rote."],
        ["review (smotr)", "the great inspection of the regiment by a visiting general, with drill and a ceremonial march-past."],
        ["court of honour", "the officers’ court that judged a quarrel between officers and could force a duel; refusing to fight ended a career."],
        ["duel (poyedinok)", "the officers’ code of 1894 made a duel almost compulsory after certain insults; this is the title’s double meaning of man against man and man against the system."],
        ["verst, arshin, sazhen", "old Russian measures: a verst is about 1.07 km, an arshin 71 cm, a sazhen 2.13 m."],
        ["Znanie", "the St. Petersburg publishing house of Gorky’s circle that issued The Duel in 1905; the book’s first reading was a public sensation."]],
    "thumb_art": "15m_march_past_general", "thumb_position": "50% 55%", "thumb_sub": "A NOVEL<br>FULL-CAST AUDIOBOOK", "cover_bg": ["#141830", "#4a3a5a"],
    "summary": "A shy young second lieutenant in a dusty provincial garrison falls in love with a clever officer’s wife, meets a ruined, visionary comrade and a soldier no one sees, and is drawn step by step into the quarrel that no one can forgive.",
    "site_description": ("Second Lieutenant Yury Romashov is twenty-two, shy and dreamy, serving in the sixth company of an infantry regiment in a small Russian town around 1905. Drill, drinking, card games, the dances of the Officers’ Club "
                         "and the gossip of the officers’ wives fill the days; the soldiers are beaten and humiliated, and no one speaks about it. Romashov falls in love with Shurochka Nikolaeva, the clever and cold wife of a brother officer, "
                         "makes friends with Nazansky, a drunken and eloquent ruined officer who speaks of love and of freedom, and is shaken by the fate of the soldier Khlebnikov. Kuprin’s great novel of 1905, banned and "
                         "celebrated in its own time, is at once a portrait of an army on the eve of the Russo-Japanese defeat, a tender story of first love and a tragedy of honour. Fully translated into English for this edition; "
                         "the Russian text is read as published. Content note: the novel includes beating of soldiers, drunkenness, a soldier’s suicide told in its aftermath and a fatal duel reported in the last pages; none of it is shown in the pictures."),
    "tags": ["Kuprin", "Alexander Kuprin", "The Duel", "Poedinok", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "novel", "public domain", "English audiobook"],
    "hashtags": "#Kuprin #TheDuel #audiobook #classicliterature #russianliterature #publicdomain",
    "episodes": [
        {"title": "The Drill Ground and the Dream", "from_part": "I", "to_part": "II", "thumb_art": "01c_bek_golden_horse",
         "blurb": "Evening drill in a garrison town, the officers’ talk of duels and Romashov’s daydreams of glory.",
         "title_ru": "Плац и мечта", "blurb_ru": "Вечерние занятия в гарнизоне, офицерские разговоры о поединках и мечты Ромашова о славе."},
        {"title": "The Pink Letter and the Nikolaevs", "from_part": "III", "to_part": "IV", "thumb_art": "04d_crochet_lesson",
         "blurb": "A scented letter he does not want, and an evening in the warm lamplit house of the Nikolaevs.",
         "title_ru": "Розовое письмо и Николаевы", "blurb_ru": "Надушенное письмо, которого он не хочет, и вечер в тёплом доме Николаевых."},
        {"title": "Nazansky", "from_part": "V", "to_part": "V", "thumb_art": "05c_nazansky_room",
         "blurb": "The ruined officer who talks of love, a station in Ryazan and a letter that Romashov should not read.",
         "title_ru": "Назанский", "blurb_ru": "Опустившийся офицер, который говорит о любви, рязанский вокзал и письмо, которого Ромашов не должен читать."},
        {"title": "The Colonel’s Dinner", "from_part": "VI", "to_part": "VII", "thumb_art": "07g_colonel_dinner",
         "blurb": "Thoughts at a window, a summons to the regimental commander and a dinner in a rough colonel’s house.",
         "title_ru": "Обед у полковника", "blurb_ru": "Мысли у окна, вызов к полковому командиру и обед в доме грубоватого полковника."},
        {"title": "The Club and the Ball", "from_part": "VIII", "to_part": "IX", "thumb_art": "09b_third_quadrille",
         "blurb": "Billiards, speeches about honour and a ball in the Officers’ Club that ends in a quarrel.",
         "title_ru": "Собрание и бал", "blurb_ru": "Бильярд, речи о чести и бал в офицерском собрании, который кончается ссорой."},
        {"title": "Gymnastics, Lessons and a Menagerie", "from_part": "X", "to_part": "XII", "thumb_art": "12g_the_menagerie_rooms",
         "blurb": "A morning on the parade ground, a lesson in the company school and a visit to Colonel Brem’s menagerie.",
         "title_ru": "Гимнастика, словесность и зверинец", "blurb_ru": "Утро на плацу, урок в ротной школе и визит в зверинец полковника Брема."},
        {"title": "The Picnic", "from_part": "XIII", "to_part": "XIV", "thumb_art": "14f_dusk_bonfire",
         "blurb": "Carriages roll out of town; in an oak grove there are toasts, songs and a conversation that changes everything.",
         "title_ru": "Пикник", "blurb_ru": "Коляски выезжают из города; в дубовой роще тосты, песни и разговор, который всё меняет."},
        {"title": "The Review", "from_part": "XV", "to_part": "XV", "thumb_art": "15m_march_past_general",
         "blurb": "The camp, the general’s inspection and the march-past in which Romashov stumbles.",
         "title_ru": "Смотр", "blurb_ru": "Лагерь, смотр генерала и церемониальный марш, в котором Ромашов сбивается."},
        {"title": "A Night by the Cutting", "from_part": "XVI", "to_part": "XVII", "thumb_art": "16i_cutting_ledge_night",
         "blurb": "A walk at night to the railway cutting and a soldier who speaks to him; days of a broken spirit.",
         "title_ru": "Ночь у выемки", "blurb_ru": "Ночная прогулка к железнодорожной выемке, солдат, который с ним заговорил, и дни душевного надлома."},
        {"title": "The Night Out and the Court of Honour", "from_part": "XVIII", "to_part": "XX", "thumb_art": "20b_court_hall",
         "blurb": "After a soldier’s death the officers drink through the night; the quarrel that follows ends before the court of honour.",
         "title_ru": "Ночная гулянка и суд чести", "blurb_ru": "После смерти солдата офицеры пьют всю ночь; ссора, которая за этим следует, оказывается перед судом чести."},
        {"title": "The Last Days", "from_part": "XXI", "to_part": "XXIII", "thumb_art": "21l_sunset_return",
         "blurb": "A farewell on the river, a last night with Shurochka and a short official report.",
         "title_ru": "Последние дни", "blurb_ru": "Прощание на реке, последняя ночь с Шурочкой и короткий официальный рапорт."}],
    "ru": {
        "title": "Поединок", "subtitle": "Повесть о гарнизоне", "author": "Александр Куприн", "names": dict(zip(K, RU)),
        "note": "Повесть 1905 года. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU, "contents": "Содержание", "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия глав и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": ("Подпоручик Юрий Ромашов, двадцати двух лет, застенчивый и мечтательный, служит в шестой роте пехотного полка в маленьком русском городе около 1905 года. Муштра, пьянство, карты, танцы в офицерском собрании "
                        "и сплетни полковых дам заполняют дни; солдат бьют и унижают, и никто об этом не говорит. Ромашов влюбляется в Шурочку Николаеву, умную и холодную жену товарища по полку, подружился с Назанским, "
                        "опустившимся и красноречивым офицером, который говорит о любви и о свободе, и потрясён судьбой солдата Хлебникова. Великая повесть Куприна 1905 года, запрещавшаяся и прославленная в свое время, "
                        "это и портрет армии накануне русско-японского поражения, и нежная история первой любви, и трагедия чести. Текст читается так, как он издан. Предупреждение: в повести есть избиение солдат, пьянство, "
                        "самоубийство солдата (о нём рассказано после случившегося) и смертельный поединок, о котором сообщается в последних строках; на иллюстрациях ничего этого нет."),
        "thumb_sub": "ПОВЕСТЬ<br>АУДИОКНИГА ПО РОЛЯМ", "hashtags": "#Куприн #Поединок #аудиокнига #русскаяклассика #общественноедостояние",
        "tags": ["Куприн", "Александр Куприн", "Поединок", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "повесть", "слушать книгу"]},
}
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures,", len(figures), "figures,", len(B["episodes"]), "episodes")
