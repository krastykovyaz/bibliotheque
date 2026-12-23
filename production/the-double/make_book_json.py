#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json (build_inputs.py) and the row table; scene names are mapped to pictures by make_art.ALIAS."""
import glob, json, re
from make_art import PIC, ALIAS

K = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII"]
EN = ["The Morning of a Titular Counsellor", "At the Doctor’s", "Shops and a Closed Door", "The Ball", "Midnight on the Fontanka", "The New Clerk", "A Friend for the Evening",
      "The Double in the Department", "Letters and Wanderings", "Humiliation", "The Chase", "To His Excellency", "The Last Ride"]
RU = ["Утро титулярного советника", "У доктора", "Покупки и закрытая дверь", "Бал", "Полночь на Фонтанке", "Новый чиновник", "Друг на вечер",
      "Двойник в департаменте", "Письма и скитания", "Унижение", "Погоня", "К его превосходительству", "Последняя поездка"]
ART = {"I": "01_bedroom_morning", "II": "06_doctor_study", "III": "09_restaurant", "IV": "14_birthday_dinner", "V": "22_double_on_bed", "VI": "23_department_morning",
       "VII": "30_room_guest_arrives", "VIII": "37_office_vestibule", "IX": "46_room_pacing_evening", "X": "56_bedroom_noon_dream", "XI": "67_street_cab_chase",
       "XII": "74_petrushka_farewell", "XIII": "82_olsufy_yard_woodpile"}

ALT = {
    "01_bedroom_morning": "Mr. Golyadkin in his nightshirt in a shabby morning bedroom, counting his banknotes beside a samovar",
    "02_petrushka_livery": "Petrushka in a hired green livery with a footman’s sword stands before Mr. Golyadkin in his room",
    "03_coach_nevsky": "A blue hired carriage on a wet Nevsky Prospect with Mr. Golyadkin shrinking at the window, Petrushka behind and a horse beside it",
    "03b_drozhky_andrey": "A smart drozhky with Andrey Filippovich overtakes the carriage in which Mr. Golyadkin hides",
    "05_rutenspitz_door": "Mr. Golyadkin in a round hat before the brass-plated door of Doctor Rutenspitz, about to ring",
    "06_doctor_study": "In the doctor’s consulting room Krestyan Ivanovich sits at his desk while Mr. Golyadkin stands uneasily before him",
    "06b_doctor_speech": "Mr. Golyadkin delivers his speech about enemies and open dealing before the stern doctor, by candlelight",
    "06c_doctor_tears": "Mr. Golyadkin, in tears, clutches the doctor’s lapel while the doctor tries to calm him",
    "08_gostiny_dvor": "Mr. Golyadkin bargaining at a shop in the arcades of Gostiny Dvor with a shopman while Petrushka waits",
    "09_restaurant": "Mr. Golyadkin alone at a small table in a restaurant over a cup of chocolate and a newspaper",
    "10_clerks_restaurant": "Two young clerks slap Mr. Golyadkin on the shoulder in the restaurant, and he tries to look at ease",
    "11_olsufy_entrance": "At the door of Olsufy Ivanovich’s apartment a servant refuses to admit Mr. Golyadkin",
    "12_stairs_andrey": "On the staircase Mr. Golyadkin climbs after Andrey Filippovich, who retreats with Vladimir Semyonovich and Gerasimych",
    "13_tavern_room": "Mr. Golyadkin alone at a table in a private room of an inn, a lit candle before him",
    "14_birthday_dinner": "The birthday dinner of Klara Olsufyevna: guests at a long table, Andrey Filippovich raising his glass",
    "15_ballroom_dancing": "Couples dance in a brilliantly lit hall under chandeliers",
    "16_back_stairs_wait": "Mr. Golyadkin hides on the back stairs behind a cupboard and old screens, waiting for the pantry to empty",
    "17_ball_entrance": "Mr. Golyadkin pushes uninvited through the guests at the ball toward Klara Olsufyevna",
    "17c_ball_polka": "Mr. Golyadkin awkwardly tries to dance with Klara Olsufyevna while the guests stare",
    "18_fontanka_night": "A black stormy night on the Fontanka embankment; Mr. Golyadkin alone under lamps in snow and rain",
    "19_stranger_passes": "On the embankment in the storm Mr. Golyadkin turns to look back at a passing stranger in an identical overcoat",
    "20_second_stranger_lamp": "Under a street lamp the stranger stops and turns to Mr. Golyadkin, who stands transfixed",
    "21_dark_staircase": "Mr. Golyadkin runs up a dark staircase after the stranger who is already at the top",
    "22_double_on_bed": "The double sits in hat and overcoat on Mr. Golyadkin’s own bed, nodding to him; Mr. Golyadkin stands frozen at the door"}
ALT.update({k: re.sub(r"\s+", " ", v.split(";")[0].strip())[:240] for f in sorted(glob.glob("tr/*.scenes.txt")) for k, v in
            (l.split(" | ", 1) for l in open(f, encoding="utf-8").read().split("\n") if " | " in l)})
BASEALT = {}
for name, fn in PIC.items():
    BASEALT[name] = ALT[name].rstrip(".") + "."
FOCUS = {n: [[0.5, 0.58], [0.3, 0.62], [0.72, 0.6]] for n in PIC}
FOCUS.update({"22_double_on_bed": [[0.63, 0.6], [0.33, 0.6], [0.5, 0.5]], "18_fontanka_night": [[0.35, 0.62], [0.7, 0.4], [0.5, 0.58]], "92b_carriage_night_forest": [[0.68, 0.55], [0.3, 0.55], [0.5, 0.4]],
              "29_double_beside_him_street": [[0.42, 0.6], [0.6, 0.6], [0.5, 0.45]], "90_ballroom_reconciliation_kiss": [[0.5, 0.6], [0.35, 0.6], [0.65, 0.6]]})
FX = {"18_fontanka_night": "snow", "19_stranger_passes": "snow", "20_second_stranger_lamp": "snow", "52_walking_snow_to_department": "snow", "58_dream_street_doubles": "snow", "67_street_cab_chase": "snow",
      "28_nevsky_walk_evening": "snow", "03_coach_nevsky": "rain", "03b_drozhky_andrey": "rain", "75_liteyny_thaw": "rain", "76_hired_carriage": "rain", "92_carriage_departure": "rain", "86_coachman_paid_runs": "rain",
      "82_olsufy_yard_woodpile": "rain", "51_berendeyev_yard_dusk": "snow", "22_double_on_bed": "flicker", "31_dinner_story": "flicker", "33_punch_poem": "flicker", "36_guest_asleep_candle": "flicker",
      "46_room_pacing_evening": "flicker", "50_writing_letter": "flicker", "53_room_night_candle": "flicker", "54_petrushka_drunk_night": "flicker", "13_tavern_room": "flicker", "06b_doctor_speech": "flicker",
      "56_bedroom_noon_dream": "flicker", "16_back_stairs_wait": "flicker", "92b_carriage_night_forest": "flicker"}
FX = {k: v for k, v in FX.items() if k in PIC}

SRC_EN = ("Russian text from rvb.ru (F. M. Dostoevsky, Complete Works in 15 volumes, Nauka, Leningrad, 1988, vol. 1: the text of the 1866 revision), compared word for word with ru.wikisource.org; "
          "a few plain scan errors were corrected. The English translation was made for this edition, paragraph for paragraph.")
SRC_RU = ("Текст по изданию Ф. М. Достоевского, Собрание сочинений в 15 томах (Л.: Наука, 1988, т. 1; редакция 1866 года) с сайта rvb.ru, сверенный с русской Викитекой; "
          "исправлено несколько явных ошибок распознавания. Перевод на английский сделан для этого издания, абзац за абзацем.")

rows = json.load(open("The_Double_voice_script.json"))
byid = {r["id"]: r for r in rows}
raw_scenes = json.load(open("scenes.json"))
scenes = [{"id": s["id"], "art": ALIAS.get(s["art"], s["art"])} for s in raw_scenes]
first_para = {}
for s in scenes:
    first_para.setdefault(s["art"], (byid[s["id"]]["part"], byid[s["id"]]["paragraph"]))


def fig(art, cap, cap_ru):
    part, p = first_para[art]
    return {"part": part, "after": max(1, p - 1), "art": art, "caption": cap, "caption_ru": cap_ru}


FIGS = [("06c_doctor_tears", "The doctor’s study", "Кабинет доктора"), ("08_gostiny_dvor", "In the arcades", "В Гостином дворе"), ("11_olsufy_entrance", "The closed door", "Закрытая дверь"),
        ("16_back_stairs_wait", "On the back stairs", "На чёрной лестнице"), ("17c_ball_polka", "The polka", "Полька"), ("18_fontanka_night", "The Fontanka at midnight", "Фонтанка в полночь"),
        ("21_dark_staircase", "The dark staircase", "Тёмная лестница"), ("24_double_at_desk", "Across the desk", "За одним столом"), ("29_double_beside_him_street", "Side by side", "Рядом"),
        ("31_dinner_story", "The guest at table", "Гость за столом"), ("36_guest_asleep_candle", "The guest asleep", "Гость спит"), ("41_cheek_pinch", "The pinch", "Щелчок"),
        ("44_lamppost_street", "At the lamp-post", "У фонаря"), ("50_writing_letter", "The letter", "Письмо"), ("51_berendeyev_yard_dusk", "The yard at dusk", "Двор в сумерках"),
        ("54_petrushka_drunk_night", "Petrushka at night", "Петрушка ночью"), ("57_dream_salon", "A dream of the drawing-room", "Сон о гостиной"), ("58_dream_street_doubles", "A street of Golyadkins", "Улица Голядкиных"),
        ("61_section_room_dusk", "The handshake", "Рукопожатие"), ("68_coffee_house_back_room", "The coffee-house", "В кофейной"), ("75_liteyny_thaw", "The thaw on Liteyny", "Оттепель на Литейной"),
        ("78_excellency_study", "His Excellency’s study", "Кабинет его превосходительства"), ("87_yard_windows_signal", "The lit windows", "Освещённые окна"),
        ("88_ballroom_olsufy_armchair", "Before Olsufy Ivanovich", "Перед Олсуфием Ивановичем"), ("92b_carriage_night_forest", "The last ride", "Последняя поездка")]
figures = [fig(*f) for f in FIGS]
used = {s["art"] for s in scenes}
assert used <= set(PIC), used - set(PIC)
assert set(ART.values()) <= used | set(PIC), "chapter art"
for k, v in ART.items():
    assert v in PIC, v

B = {
    "slug": "the-double", "prefix": "The_Double", "lang": "en", "title": "The Double",
    "subtitle": "The Adventures of Mr. Golyadkin",
    "author": "Fyodor Dostoevsky", "author_ru": "Фёдор Достоевский", "year": 1846, "title_original": "Двойник. Приключения господина Голядкина",
    "publication_note": "first published in «Отечественные записки», 1846; revised by the author in 1866, the text used here",
    "source_note": SRC_EN, "translated_from": "the Russian original",
    "parts": K, "names": dict(zip(K, EN)), "art": ART, "figures": figures, "scenes": scenes,
    "art_alt": BASEALT, "focus": FOCUS, "fx": FX,
    "glossary": [
        ["titular counsellor", "a civil-service rank of the ninth class in the Table of Ranks, the rank of Mr. Golyadkin: a minor official, addressed as “your honour”."],
        ["Table of Ranks", "Peter the Great’s ladder of fourteen civil and military ranks; every official’s place, manners and prospects in the story depend on it."],
        ["assessor, collegiate counsellor, state counsellor", "higher civil ranks (eighth, sixth and fifth class) held by Vladimir Semyonovich, Andrey Filippovich and Olsufy Ivanovich."],
        ["his Excellency", "the form of address for a general-rank civil servant, the head of the department, who stands far above everyone in the tale."],
        ["department; section; chief clerk", "a government office; the “section” is its sub-office led by a head, and a chief clerk (stolonachalnik) runs a table of copyists under him."],
        ["registry clerk", "a junior official of the lowest ranks who copies, files and fetches papers."],
        ["arshin", "an old Russian measure of length, about 71 centimetres."],
        ["banknotes (assignats)", "paper money; “rubles in banknotes” were worth less than silver rubles, so prices were quoted in either."],
        ["drozhky", "a light open cab on springs, drawn by one horse; a hired one was the usual way to cross town."],
        ["Gostiny Dvor", "the great arcaded market of shops on Nevsky Prospect."],
        ["Shestilavochnaya Street", "“Six-Shop Street”, a real modest street of St. Petersburg where Mr. Golyadkin has his rooms."],
        ["Fontanka; Izmailovsky Bridge", "a canal of St. Petersburg and one of its bridges, near the house of Olsufy Ivanovich."],
        ["sans façon", "French for “without ceremony”, the fashionable phrase for an informal family dinner."],
        ["the Jesuits", "in Mr. Golyadkin’s muddled mind, the proverbial masters of clever tricks, who hold that every means is allowed to reach the end."]],
    "thumb_art": "20_second_stranger_lamp", "thumb_position": "40% 50%", "thumb_sub": "A NOVELLA<br>FULL-CAST AUDIOBOOK", "cover_bg": ["#10162a", "#2a3050"],
    "summary": "A small clerk in St. Petersburg is humiliated in society and on the same night meets a stranger in the storm: a man who looks exactly like him, who takes his place in the office, in company and in the favour of his superiors.",
    "site_description": ("Mr. Yakov Petrovich Golyadkin, a titular counsellor of Petersburg, wakes up one autumn morning determined to do something decisive: he hires a carriage and a footman’s livery, goes shopping for things he cannot afford, and arrives, uninvited, at the birthday ball of the daughter of his old benefactor. He is thrown out into a black November night. On the embankment of the Fontanka, in snow and sleet, he meets a man who walks like him, dresses like him, and at last turns out to be his exact likeness: Mr. Golyadkin junior. The new clerk takes his desk, his friends, his reputation and his chances, always with a smile and always in the friendliest way. Dostoevsky’s second book, called by him a “Petersburg poem”, is a comic, terrible and very modern study of a divided mind, written in a hypnotic, repeating, ceremonial voice. Fully translated into English for this edition; the Russian text is the author’s 1866 revision."),
    "tags": ["Dostoevsky", "Fyodor Dostoevsky", "The Double", "Golyadkin", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "novella", "public domain", "English audiobook"],
    "hashtags": "#Dostoevsky #TheDouble #audiobook #classicliterature #russianliterature #publicdomain",
    "episodes": [
        {"title": "Morning Visits", "from_part": "I", "to_part": "II", "thumb_art": "06c_doctor_tears",
         "blurb": "Mr. Golyadkin wakes, counts his money, hires a carriage and a footman and drives off to the doctor with a mysterious confession.",
         "title_ru": "Утренние визиты", "blurb_ru": "Господин Голядкин просыпается, пересчитывает деньги, нанимает карету и лакея и едет к доктору с загадочным признанием."},
        {"title": "The Dinner and the Ball", "from_part": "III", "to_part": "IV", "thumb_art": "17c_ball_polka",
         "blurb": "A day of shopping, a closed door, two hours on the back stairs, and the disaster of the birthday ball.",
         "title_ru": "Обед и бал", "blurb_ru": "День покупок, закрытая дверь, два часа на чёрной лестнице и катастрофа на именинном балу."},
        {"title": "Midnight on the Fontanka", "from_part": "V", "to_part": "VI", "thumb_art": "22_double_on_bed",
         "blurb": "The blizzard, the stranger, the room: and in the morning, the new clerk at the next desk.",
         "title_ru": "Полночь на Фонтанке", "blurb_ru": "Метель, незнакомец, комната, а утром новый чиновник за соседним столом."},
        {"title": "A Friend for the Evening", "from_part": "VII", "to_part": "VIII", "thumb_art": "33_punch_poem",
         "blurb": "An evening of tears, punch and friendship, and the morning after in the department, where the new friend turns out otherwise.",
         "title_ru": "Друг на вечер", "blurb_ru": "Вечер слёз, пунша и дружбы, а утром в департаменте новый друг оказывается другим."},
        {"title": "Letters and Wanderings", "from_part": "IX", "to_part": "IX", "thumb_art": "50_writing_letter",
         "blurb": "Notes, letters and a restless night: Mr. Golyadkin tries to set matters right on paper.",
         "title_ru": "Письма и скитания", "blurb_ru": "Записки, письма и тревожная ночь: господин Голядкин пытается поправить дело на бумаге."},
        {"title": "Humiliation", "from_part": "X", "to_part": "X", "thumb_art": "61_section_room_dusk",
         "blurb": "A feverish dream, a day in the department, and the handshake that is snatched away.",
         "title_ru": "Унижение", "blurb_ru": "Горячечный сон, день в департаменте и отдёрнутая рука."},
        {"title": "The Chase and His Excellency", "from_part": "XI", "to_part": "XII", "thumb_art": "78_excellency_study",
         "blurb": "A pursuit through the snow, a talk in a coffee-house, and an evening visit to the great man himself.",
         "title_ru": "Погоня и его превосходительство", "blurb_ru": "Погоня по снегу, разговор в кофейной и вечерний визит к самому его превосходительству."},
        {"title": "The Last Ride", "from_part": "XIII", "to_part": "XIII", "thumb_art": "92b_carriage_night_forest",
         "blurb": "A night in the yard of Olsufy Ivanovich, the ball without him, and the carriage that comes for him.",
         "title_ru": "Последняя поездка", "blurb_ru": "Ночь во дворе Олсуфия Ивановича, бал без него и карета, которая за ним приезжает."}],
    "ru": {
        "title": "Двойник", "subtitle": "Приключения господина Голядкина", "author": "Фёдор Достоевский", "names": dict(zip(K, RU)),
        "note": "Петербургская поэма 1846 года; текст в редакции 1866 года. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU, "contents": "Содержание", "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия глав и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": ("Титулярный советник Яков Петрович Голядкин просыпается осенним утром с твёрдым намерением действовать: нанимает карету и ливрею для лакея, ходит по лавкам, покупая то, что ему не по средствам, и без приглашения является на именинный бал к дочери своего старого благодетеля. Его выставляют за дверь в чёрную ноябрьскую ночь. На набережной Фонтанки, в снегу и слякоти, он встречает человека, который ходит, как он, одет, как он, и, наконец, оказывается его точным подобием: господином Голядкиным-младшим. Новый чиновник занимает его стол, его друзей, его репутацию и его шансы, всегда с улыбкой и самым дружеским образом. «Петербургская поэма» Достоевского: смешное, страшное и очень современное исследование расколотого сознания, написанное завораживающим, повторяющимся, церемонным слогом. Текст в редакции автора 1866 года."),
        "thumb_sub": "ПОВЕСТЬ<br>АУДИОКНИГА ПО РОЛЯМ", "hashtags": "#Достоевский #Двойник #аудиокнига #русскаяклассика #общественноедостояние",
        "tags": ["Достоевский", "Фёдор Достоевский", "Двойник", "Голядкин", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "повесть", "слушать книгу"]},
}
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures,", len(figures), "figures,", len(B["episodes"]), "episodes")
