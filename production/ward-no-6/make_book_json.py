#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json and the row table (build_inputs.py); picture names from make_art.py."""
import json
from make_art import NAMES

K = "I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI XVII XVIII XIX".split()
EN = ["The Annex", "Ivan Gromov", "The Persecution", "Fellow Patients", "Doctor Ragin", "A Day in the Doctor’s Life", "Night Thoughts", "The New Doctor", "The First Visit", "The Argument",
      "A Rumour", "The Commission", "Moscow", "Warsaw", "The Burgher Woman’s House", "The Outburst", "In the Ward", "The Locked Door", "The End"]
RU = ["Флигель", "Иван Громов", "Мания преследования", "Соседи по палате", "Доктор Рагин", "День доктора", "Ночные мысли", "Новый доктор", "Первый визит", "Спор",
      "Слух", "Комиссия", "Москва", "Варшава", "У мещанки Беловой", "Вспышка", "В палате", "Запертая дверь", "Конец"]

ALT = {
    "annex_yard": "A small rusty-roofed annex in the hospital yard, ringed by burdock and nettles behind a grey fence with nails pointing up",
    "ward_inside": "The ward: dirty blue walls, barred window, iron beds, the five patients and the watchman Nikita with his pipe",
    "gromov_ward": "Night in the ward: Gromov, pale and thin in his blue dressing-gown, stands at the barred window in the moonlight",
    "gromov_youth": "Two town streets of the past: young Gromov in a threadbare coat before his family house, his father with a legal paper",
    "gromov_convicts": "A muddy lane on an autumn morning: two convicts in fetters between guards with rifles, and Gromov watching, frightened",
    "gromov_fear": "Gromov at his lamp at night, afraid, while two dark shapes wait outside the window",
    "gromov_runs": "Gromov runs bare-headed down the street at dawn, dogs barking behind him, a peasant shouting in the distance",
    "sorter_medal": "The former post-office sorter holds a little glowing medal to his chest by the barred window, Gromov beside him",
    "ragin_portrait": "Doctor Andrei Ragin, huge, bearded and heavy, in the hospital corridor, with a nurse and the assistant surgeon",
    "hospital_squalor": "The old hospital in disorder: crowded beds, cockroaches on the floor, a peasant attendant and a nurse",
    "ragin_reception": "Ragin at his desk receiving outpatients, patients waiting in line on both sides, the assistant surgeon at his shoulder",
    "hospital_corridor": "The narrow hospital corridor, a large icon with a lamp in the corner, the assistant surgeon in his black suit and patients waiting",
    "ragin_study": "Ragin reading in his study among shelves of books, a green-shaded lamp, a decanter of vodka and a pickled apple beside him",
    "postmaster_arrives": "Evening: the stout postmaster Mikhail Averyanich with grey side-whiskers arrives; Dariushka waits by the beer table",
    "ragin_postmaster_talk": "Ragin and Mikhail Averyanich sit over their beer on the sofa, Dariushka listening in the doorway",
    "caucasus_tale": "A mountain pass at sunset: a lone woman in an officer’s coat rides a horse into the Caucasus, as the postmaster remembers",
    "ragin_night_study": "Deep in the night, Ragin sits over a book by the green lamp, lost in thought, a starry window behind him",
    "hospital_night": "The hospital at night, rows of lit windows in the main building and the dark annex behind the fence",
    "khobotov_arrives": "The young Doctor Khobotov arrives in town with a small trunk and a woman with a baby",
    "moiseika_yard": "In the March yard Moiseika in galoshes on bare feet begs a kopeck from Ragin; bare spring trees behind them",
    "gromov_shouts": "Gromov rushes into the middle of the ward, shouting; Ragin stands in the lit doorway",
    "ragin_gromov_talk": "Ragin sits beside Gromov on a bed in the evening light, talking quietly while the others watch",
    "gromov_dawn": "Gromov stretches his hands towards the barred window and a golden dawn, blessing the future; Ragin looks on",
    "ragin_homeward": "Ragin walks home through the town at night, lit windows and a street lamp, thinking of his new friend",
    "gromov_pillow": "Gromov lies with his face to the pillow on his bed while Ragin stands by it, patient and puzzled",
    "spring_window": "Spring through the barred window: Gromov longs for the country while Ragin stands against the green light",
    "gromov_stoics": "Gromov, standing, argues passionately about the Stoics; Ragin sits listening and the fat peasant slumps beside him",
    "gromov_accuses": "Gromov points and accuses Ragin of lazy philosophy; Ragin on his chair, mildly smiling",
    "khobotov_door": "Khobotov at the half-open door of the ward, watching Ragin and Gromov sit together on a bed; Nikita beside him",
    "town_board": "The district board meeting around a green table: officials, Khobotov, a fair-haired doctor and Ragin in the middle",
    "commission_exam": "Ragin, standing at the table, is questioned by Khobotov and a fair-haired doctor in the tone of examiners",
    "mikhail_pleads": "In the study, Mikhail Averyanich takes Ragin by the hands and begs him to go on a journey",
    "tarantass_road": "A post-coach with two horses on a country road under a blue sky: Mikhail Averyanich, Ragin and a driver",
    "moscow_iverskaya": "Moscow: before the red gate of the Iverskaya chapel Mikhail Averyanich prays while Ragin stands uneasy",
    "hotel_sofa": "In a hotel room Ragin lies on the sofa turned to the wall while his friend talks and talks",
    "warsaw_lost": "In a Warsaw hotel room at night Mikhail Averyanich, red and wild, confesses his losses at cards to Ragin",
    "return_snow": "Back in the snowy town in November: Ragin and Mikhail Averyanich walk past the houses with their luggage",
    "belova_house": "In Mrs Belova’s little house Ragin sits among her children, Dariushka at the stove",
    "ragin_sofa_gloom": "Ragin lies on the sofa with his face turned away, books on the floor, brooding on his debts",
    "khobotov_visits": "Khobotov in his sheepskin coat brings a bottle of potassium bromide to the sick colleague on the sofa",
    "ragin_outburst": "Ragin, huge, with raised fists, shouts at his visitors; Mikhail Averyanich and Khobotov back away and a bottle lies broken",
    "post_office_apology": "At the post office Ragin apologizes to Mikhail Averyanich, who is moved; a woman waits at the grating",
    "khobotov_invites": "Khobotov and Ragin cross the snowy hospital yard towards the annex",
    "ward_dusk": "Dusk in the ward: Nikita brings Ragin a hospital dressing-gown, and Gromov lies on his bed",
    "gromov_gloats": "Gromov sits up on his bed to mock Ragin, now in the same blue gown; Moiseika stands by",
    "prison_window": "Ragin at the barred window sees a red moon over the prison’s white walls and the fence nails",
    "door_blocked": "Nikita’s dark shape bars the locked door while Ragin and Gromov call out, hands raised",
    "moon_shadows": "The ward at night: a net of moonlight and shadow from the window bars on the floor, a figure lying still on a bed",
    "morning_after": "Morning: Ragin lies on his bed, silent, while Dariushka and Mikhail Averyanich stand by with tea and marmalade",
    "ragin_deer": "At dusk a herd of beautiful deer runs across a green plain under a rising moon",
    "funeral_snow": "A winter burial: Dariushka and Mikhail Averyanich stand in the snow beside a coffin and a tall cross",
}
D = [[0.5, 0.55], [0.3, 0.62], [0.72, 0.6]]
FOCUS = {n: D for n in ALT}
FOCUS.update({
    "annex_yard": [[0.45, 0.62], [0.5, 0.74], [0.8, 0.5]], "gromov_ward": [[0.8, 0.5], [0.6, 0.7], [0.4, 0.8]], "ragin_portrait": [[0.5, 0.45], [0.5, 0.7], [0.82, 0.7]],
    "ragin_study": [[0.45, 0.65], [0.65, 0.7], [0.2, 0.3]], "gromov_shouts": [[0.8, 0.5], [0.15, 0.62], [0.55, 0.4]], "gromov_dawn": [[0.5, 0.45], [0.7, 0.7], [0.5, 0.8]],
    "prison_window": [[0.5, 0.55], [0.75, 0.38], [0.3, 0.45]], "door_blocked": [[0.5, 0.5], [0.2, 0.55], [0.85, 0.5]], "moon_shadows": [[0.85, 0.2], [0.5, 0.8], [0.2, 0.75]],
    "ragin_deer": [[0.5, 0.7], [0.75, 0.22], [0.25, 0.8]], "funeral_snow": [[0.35, 0.6], [0.85, 0.5], [0.55, 0.75]], "caucasus_tale": [[0.5, 0.6], [0.3, 0.4], [0.8, 0.5]],
})
FX = {"gromov_convicts": "rain", "return_snow": "snow", "funeral_snow": "snow", "khobotov_invites": "snow", "ragin_study": "flicker", "ragin_night_study": "flicker",
      "postmaster_arrives": "flicker", "ragin_postmaster_talk": "flicker", "warsaw_lost": "flicker", "mikhail_pleads": "flicker", "commission_exam": "flicker", "gromov_fear": "flicker",
      "belova_house": "flicker", "moon_shadows": "flicker", "hospital_night": "flicker", "ward_dusk": "flicker"}

SRC_EN = ("Russian text from ru.wikisource.org (the Complete Works, vol. 8, via FEB), compared word for word with az.lib.ru; the only change is one comma for a full stop (a typo "
          "in the Wikisource copy), the editors’ notes were left out. Chekhov’s chapters are numbered I-XIX; their titles were made for this edition. "
          "The English translation was made for this edition, paragraph for paragraph.")
SRC_RU = ("Текст из русской Викитеки (Полное собрание сочинений, т. 8, по ФЭБ), сверенный слово в слово с az.lib.ru; изменена одна запятая на точку (опечатка копии Викитеки), "
          "примечания составителей опущены. Главы у Чехова пронумерованы I-XIX; названия глав сделаны для этого издания. "
          "Перевод на английский сделан для этого издания, абзац за абзацем.")

rows = json.load(open("Ward_No_6_voice_script.json"))
byid = {r["id"]: r for r in rows}
scenes = json.load(open("scenes.json"))
first_para = {s["art"]: (byid[s["id"]]["part"], byid[s["id"]]["paragraph"]) for s in scenes}


def fig(art, cap, cap_ru):
    part, p = first_para[art]
    return {"part": part, "after": max(1, p - 1), "art": art, "caption": cap, "caption_ru": cap_ru}


ART = {"I": "annex_yard", "II": "gromov_youth", "III": "gromov_convicts", "IV": "sorter_medal", "V": "ragin_portrait", "VI": "ragin_postmaster_talk", "VII": "ragin_night_study",
       "VIII": "khobotov_arrives", "IX": "ragin_gromov_talk", "X": "gromov_stoics", "XI": "khobotov_door", "XII": "town_board", "XIII": "moscow_iverskaya", "XIV": "warsaw_lost",
       "XV": "belova_house", "XVI": "ragin_outburst", "XVII": "ward_dusk", "XVIII": "prison_window", "XIX": "ragin_deer"}
FIGS = [fig("gromov_runs", "Gromov runs", "Громов бежит"), fig("hospital_corridor", "The hospital corridor", "Больничный коридор"), fig("caucasus_tale", "The Caucasus", "Кавказ"),
        fig("gromov_dawn", "“Long live truth!”", "«Да здравствует правда!»"), fig("gromov_accuses", "“Comprehension...”", "«Уразумение...»"), fig("commission_exam", "The commission", "Комиссия"),
        fig("post_office_apology", "At the post office", "На почте"), fig("moon_shadows", "The night in the ward", "Ночь в палате"), fig("funeral_snow", "The funeral", "Похороны")]
FIGS = [f for f in FIGS if f["art"] not in ART.values()]

B = {
    "slug": "ward-no-6",
    "prefix": "Ward_No_6",
    "lang": "en",
    "title": "Ward No. 6",
    "author": "Anton Chekhov",
    "author_ru": "Антон Чехов",
    "year": 1892,
    "title_original": "Палата № 6",
    "publication_note": "written in 1892 and first published in the Moscow journal «Русская мысль» (no. 11, 1892); collected in 1893",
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
        ["Ward No. 6", "the annex for the insane in the yard of a small provincial town’s hospital; the whole story is named after it."],
        ["burgher (meshchanin)", "a townsman of the lower urban class, below the gentry and merchants: shopkeepers, craftsmen, small tenants. Most of the patients are burghers; Gromov alone is of gentle birth."],
        ["zemstvo", "the elected district council, set up in 1864, which paid for rural schools, roads and medicine. Ragin’s hospital depends on the town, not on the zemstvo."],
        ["assistant surgeon (feldsher)", "a medically trained assistant ranking below a doctor; Sergei Sergeich runs the reception and, in the town, a large private practice."],
        ["Order of Stanislaus, Polar Star", "decorations: the Russian Order of St Stanislaus (second class with the star went to officials) and the Swedish Order of the Polar Star. The sorter’s medal is imaginary."],
        ["kopeck, rouble", "100 kopecks make a rouble. Ragin’s whole savings after the journey are 86 roubles."],
        ["versts, sazhens", "a verst is about a kilometre; a sazhen about two metres. The town is 200 versts from the railway."],
        ["Marcus Aurelius and the Stoics", "Roman emperor and philosopher who taught that pain is only an idea, to be mastered by the will; Ragin quotes him, Gromov answers him."],
        ["erysipelas", "a skin infection once common in hospitals; its presence in the surgical ward shows how little cleanliness there is."],
        ["antisepsis, Pasteur, Koch, Pirogov", "the new medicine of the age: antiseptic surgery, germ theory (Pasteur, Koch), and the great surgeon Nikolai Pirogov, whose limits Ragin sees surpassed."],
        ["akathist", "a long hymn of praise to Christ or a saint, sung standing; Sergei Sergeich has one read in the hospital on Sundays."],
        ["Iverskaya", "the Iverskaya Mother of God, a much-venerated Moscow icon in its chapel at the Kremlin gate; Mikhail Averyanich prays and kisses it."],
        ["tarantass", "a heavy springless travelling carriage for long Russian roads; the friends hire a post-coach, changing horses at post stations."],
        ["Testov’s", "a famous Moscow restaurant, where Mikhail Averyanich orders dinner."],
        ["potassium bromide", "a sedative, much prescribed in the nineteenth century; Khobotov gives it to Ragin, and Nikita is told to fumigate the ward."],
        ["the enchanted circle", "Ragin’s phrase for the trap closing round him: once people begin to treat you as ill, every effort to escape only confirms it."]],
    "thumb_art": "prison_window",
    "thumb_position": "50% 55%",
    "thumb_sub": "A NOVELLA<br>FULL-CAST AUDIOBOOK",
    "cover_bg": ["#10162c", "#080b16"],
    "summary": "In a small Russian town the doctor of a shabby hospital, Andrei Ragin, drifts into talk with Gromov, an educated man locked up in the annex for the insane: Ward No. 6. A cold, quiet masterpiece about indifference, philosophy and what happens when comfort meets a locked door.",
    "site_description": "In the yard of a provincial hospital stands a small annex, the ward for the mentally ill, where the watchman Nikita keeps order with his fists. Its most interesting patient is Ivan Gromov, an educated man ruined by fear and persecution mania. The hospital’s doctor, Andrei Ragin, a lover of books and philosophy, who has long stopped trying to change anything, begins to visit the ward to talk with Gromov. The two argue about suffering, indifference and freedom, and the town begins to whisper. Chekhov’s 1892 story, which is said to have shaken the young Lenin, moves from a dry, comic portrait of provincial life to a terrifying ending. Full-cast audiobook in three parts.",
    "tags": ["Chekhov", "Anton Chekhov", "Ward No. 6", "Ward Number Six", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "novella", "psychological", "public domain", "English audiobook"],
    "hashtags": "#Chekhov #audiobook #classicliterature #russianliterature #publicdomain",
    "episodes": [
        {"title": "The Annex", "from_part": "I", "to_part": "VI", "thumb_art": "annex_yard",
         "blurb": "We are shown the annex in the hospital yard and its five patients, among them the persecuted Ivan Gromov, then the doctor, Andrei Ragin, his habits and his evenings of beer and talk with the postmaster.",
         "title_ru": "Флигель",
         "blurb_ru": "Мы входим во флигель больничного двора и знакомимся с пятью его обитателями, среди них Иван Громов, затем с доктором Андреем Рагиным, его привычками и вечерами за пивом с почтмейстером."},
        {"title": "Two Minds", "from_part": "VII", "to_part": "XII", "thumb_art": "gromov_stoics",
         "blurb": "Ragin begins to visit Ward No. 6 to talk with Gromov. They argue about pain, Stoicism and freedom, while the town talks and a commission is called to examine the doctor.",
         "title_ru": "Два ума",
         "blurb_ru": "Рагин начинает ходить в палату № 6 к Громову. Они спорят о боли, стоицизме и свободе, а город шепчется и назначает комиссию, чтобы освидетельствовать доктора."},
        {"title": "The Enchanted Circle", "from_part": "XIII", "to_part": "XIX", "thumb_art": "ragin_deer",
         "blurb": "A journey with the postmaster, poverty, a quarrel, and a friendly invitation to a consultation. The door of Ward No. 6 closes behind the doctor, and he learns what he has long refused to know.",
         "title_ru": "Заколдованный круг",
         "blurb_ru": "Поездка с почтмейстером, нужда, ссора и дружеское приглашение на консилиум. Дверь палаты № 6 закрывается за доктором, и он узнаёт то, что столько лет не хотел знать."}],
    "ru": {
        "title": "Палата № 6",
        "author": "Антон Чехов",
        "names": dict(zip(K, RU)),
        "note": "Повесть 1892 года. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU,
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия глав и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Во дворе уездной больницы стоит ветхий флигель: палата для душевнобольных, где сторож Никита наводит порядок кулаками. Самый интересный её обитатель — образованный, затравленный страхом Иван Громов. Больничный доктор Андрей Ефимыч Рагин, любитель книг и философии, давно ничего не пытающийся изменить, начинает ходить в палату, чтобы беседовать с Громовым. Они спорят о страдании, равнодушии и свободе, а город уже шепчется. Повесть Чехова 1892 года от сухого, насмешливого портрета провинциальной жизни приходит к страшной развязке. Аудиокнига по ролям в трёх частях.",
        "thumb_sub": "ПОВЕСТЬ<br>АУДИОКНИГА ПО РОЛЯМ",
        "hashtags": "#Чехов #аудиокнига #русскаяклассика #Палата6 #общественноедостояние",
        "tags": ["Чехов", "Антон Чехов", "Палата № 6", "Палата номер 6", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "повесть", "слушать книгу"],
    },
}
used = {s["art"] for s in scenes}
assert used == set(NAMES) == set(ALT), (used ^ set(NAMES), set(ALT) ^ used)
assert set(B["art"].values()) <= used and set(FX) <= used and {f["art"] for f in B["figures"]} <= used
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures,", len(FIGS), "figures")
