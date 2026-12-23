#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json and the row table (build_inputs.py); picture names from make_art.py."""
import json
from make_art import NAMES

K = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"]
EN = ["The Avenue", "Two Beauties", "The Carriage and the Ball", "The Dream", "The Second Visit", "Lieutenant Pirogov", "Schiller and Hoffmann", "The Spurs", "Sunday", "Do Not Trust the Avenue"]
RU = ["Проспект", "Две красавицы", "Карета и бал", "Сон", "Второй визит", "Поручик Пирогов", "Шиллер и Гофман", "Шпоры", "Воскресенье", "Не верьте Невскому проспекту"]

ALT = {
    "01_nevsky_panorama": "Nevsky Prospect on a bright day: facades and the Admiralty spire behind, a crowd of walkers and carriages, a grey-whiskered retired soldier, a lady with a parasol and an ensign with his sabre in front",
    "02_morning_street": "Early morning on the Prospect: old women begging at a pastry-cook's door, a sleepy waiter with a broom and a peasant in lime-spattered boots",
    "03_tutors_noon": "Noon: tutors and governesses walking the children along the Prospect, each pair in step",
    "04_promenade": "The fashionable hour: gentlemen with magnificent whiskers and ladies in huge sleeves, a cloud of butterflies above them",
    "04b_boot_watchers": "Strollers who stare at the boots of everyone they meet and turn round to look at his coat-tails",
    "05_green_uniforms": "Three o'clock: officials in green uniform coats hurry along with portfolios under their arms",
    "06_lamplighter": "Dusk: a watchman climbs a ladder to light the lamp while the first windows glow and the evening crowd gathers",
    "07_the_parting": "Evening under the lamps: Lieutenant Pirogov and the young artist part, a dark beauty in a red cloak and a blonde walking away in the distance",
    "08_petersburg_artist": "A Petersburg artist's room: an easel, plaster casts, an old beggar-woman posing, a friend with a guitar and a pale window",
    "09_her_glance": "A beauty in a bright red cloak turns her head under a lantern; far behind her the artist stops among the signboards",
    "10_whirling_street": "The street whirls around the artist: houses tilt, the pavement waves, and a lit four-storey house with a woman at the door",
    "11_the_room": "A shabby room on the fourth floor: three women, a piano, a mirror, a door ajar with a boot and a spur, and the artist at the door",
    "12_the_smile": "The beauty facing the artist in the dingy room with her friends behind her; he draws back",
    "13_the_garret": "The artist at night in his attic room with an easel, a plaster head and a candle, his head bowed",
    "14_the_footman": "A footman in rich livery bowing in the doorway of the artist's candle-lit room; a carriage waits below the window",
    "15_great_hall": "The entrance hall of a great house: marble columns, a gilded porter, a staircase rising to the lit rooms and a footman leading the artist in",
    "16_the_dancers": "A ball: couples dancing and a woman in lilac among them, the crowd pressing round, a huge dark head in front and the artist in his paint-stained coat",
    "17_lilac_dress": "The woman in lilac seated on a sofa in the dimmed ballroom, the artist standing behind her and a chamberlain with a curled tuft approaching",
    "18_card_rooms": "Silent rooms where grey-haired men sit at whist; the artist hurries through while an old man with an order catches at his coat",
    "19_grey_morning": "A grey morning: the artist in bed in his plain room, a dream cloud over the window with a lieutenant and a clerk",
    "20_persian_shop": "A Persian in a white turban sitting on a divan among hanging shawls, the artist before him and a small dark jar on the floor",
    "21_village_window": "A dream, bright and golden: a woman in a simple white dress sits at the window of a village house; a small jar and a glass stand in the corner",
    "22_studio_dream": "A sunny studio: the artist at his easel and his wife leaning on a chair beside him",
    "23_the_door": "On a dark landing the artist in a new tail-coat stands before a lit doorway where the beauty appears, sleepy-eyed",
    "24_exhortation": "The artist earnestly speaking, the beauty listening with a faint smile and her friend with a comb in the corner",
    "25_locked_door": "A locked door with a thread of light beneath it, a moonlit window and an empty chair",
    "26_poor_coffin": "A cart carrying a plain red coffin along a grey street, a lone beggar-woman following",
    "27_pirogov_follows": "Lieutenant Pirogov, collar raised, follows the blonde who stops before a shop window of sashes and trinkets",
    "28_officers_evening": "An evening at a councillor's house: the tea-table, the pale daughters, the lamp and an officer's epaulette shining",
    "29_pirogov_talents": "Pirogov on a sofa blowing a chain of smoke rings while fellow officers and a lady look on",
    "30_meshchanskaya": "Meshchanskaya Street: Pirogov follows the blonde as she flutters in at a gate under a signboard of coffee-pots",
    "31_the_nose": "Schiller sits with his head thrown back while Hoffmann holds him by the nose with a knife; Pirogov looks in",
    "32_get_out": "Schiller waves the lieutenant away and blows on his palm, Hoffmann beside him and Pirogov drawing himself up",
    "33_blonde_at_door": "In the black workshop Pirogov tries to lift the blonde's chin; she steps back, coffee-pots on the table",
    "34_spurs_bargain": "Schiller names his price at a table of coffee-pots while behind him Pirogov presses the blonde's hand",
    "35_spurs_ready": "Pirogov holds up the finished spurs in delight, Schiller pleased beside him",
    "36_orderly_german": "Schiller's orderly life: a timetable and clock on the wall, a stack of coins, bottles and his wife",
    "37_window_blonde": "Pirogov waves up to the blonde at an upper window beneath Schiller's signboard of coffee-pots",
    "38_the_seizure": "Schiller, Hoffmann and Kunz seize Pirogov by the arms and legs while the blonde looks on",
    "39_pastry_shop": "A pastry-cook's: Pirogov calmly eating puff pastries over a newspaper, a waiter bringing more",
    "40_narrator_musing": "The narrator in a tall hat walking on the Prospect at night, thinking of a man with fine horses and a man who can only click his tongue",
    "41_demon_lamps": "The Prospect at night as a nightmare: carriages tumbling, a demon lighting the lamps with a fiery taper, the narrator hurrying past",
}
FOCUS = {n: [[0.5, 0.55], [0.3, 0.62], [0.72, 0.6]] for n in ALT}
FOCUS.update({
    "01_nevsky_panorama": [[0.5, 0.5], [0.14, 0.62], [0.82, 0.62]], "02_morning_street": [[0.5, 0.5], [0.18, 0.7], [0.82, 0.7]], "03_tutors_noon": [[0.5, 0.65], [0.2, 0.65], [0.84, 0.65]],
    "07_the_parting": [[0.5, 0.65], [0.27, 0.62], [0.78, 0.7]], "08_petersburg_artist": [[0.4, 0.65], [0.2, 0.4], [0.78, 0.7]], "09_her_glance": [[0.3, 0.55], [0.25, 0.3], [0.76, 0.8]],
    "10_whirling_street": [[0.45, 0.65], [0.78, 0.5], [0.2, 0.6]], "11_the_room": [[0.1, 0.65], [0.42, 0.7], [0.88, 0.7]], "12_the_smile": [[0.6, 0.45], [0.2, 0.6], [0.88, 0.6]],
    "13_the_garret": [[0.46, 0.7], [0.73, 0.55], [0.2, 0.6]], "14_the_footman": [[0.8, 0.6], [0.35, 0.7], [0.5, 0.5]], "15_great_hall": [[0.5, 0.55], [0.15, 0.65], [0.7, 0.35]],
    "16_the_dancers": [[0.56, 0.65], [0.1, 0.7], [0.85, 0.7]], "17_lilac_dress": [[0.48, 0.62], [0.33, 0.65], [0.72, 0.65]], "19_grey_morning": [[0.35, 0.7], [0.8, 0.4], [0.5, 0.55]],
    "20_persian_shop": [[0.5, 0.6], [0.77, 0.6], [0.23, 0.7]], "21_village_window": [[0.38, 0.6], [0.5, 0.3], [0.86, 0.95]], "23_the_door": [[0.73, 0.55], [0.35, 0.65], [0.5, 0.5]],
    "25_locked_door": [[0.5, 0.45], [0.5, 0.85], [0.13, 0.25]], "26_poor_coffin": [[0.45, 0.8], [0.14, 0.85], [0.78, 0.8]], "31_the_nose": [[0.4, 0.7], [0.7, 0.75], [0.52, 0.4]],
    "36_orderly_german": [[0.26, 0.65], [0.3, 0.2], [0.8, 0.8]], "38_the_seizure": [[0.64, 0.7], [0.3, 0.7], [0.88, 0.7]], "40_narrator_musing": [[0.48, 0.6], [0.2, 0.4], [0.78, 0.4]],
    "41_demon_lamps": [[0.52, 0.5], [0.19, 0.75], [0.7, 0.4]],
})
FX = {"06_lamplighter": "flicker", "09_her_glance": "flicker", "13_the_garret": "flicker", "14_the_footman": "flicker", "28_officers_evening": "flicker", "41_demon_lamps": "flicker"}

SRC_EN = ("Russian text from ru.wikisource.org («Невский проспект (Гоголь)»), with the letter ё restored from az.lib.ru (the 1967 seven-volume edition); a few plain scan errors "
          "were corrected. The story has no numbered sections: the ten parts and their titles were made for this edition. The English translation was made for this edition, "
          "paragraph for paragraph.")
SRC_RU = ("Текст из русской Викитеки, буква «ё» восстановлена по az.lib.ru (Собрание сочинений в семи томах, 1967); исправлено несколько явных ошибок распознавания. "
          "В повести нет нумерованных глав: деление на десять частей и их названия сделаны для этого издания. Перевод на английский сделан для этого издания, абзац за абзацем.")

rows = json.load(open("Nevsky_Prospect_voice_script.json"))
byid = {r["id"]: r for r in rows}
scenes = json.load(open("scenes.json"))
first_para = {s["art"]: (byid[s["id"]]["part"], byid[s["id"]]["paragraph"]) for s in scenes}


def fig(art, cap, cap_ru, after=None):
    part, p = first_para[art]
    return {"part": part, "after": after or max(1, p - 1), "art": art, "caption": cap, "caption_ru": cap_ru}


B = {
    "slug": "nevsky-prospect",
    "prefix": "Nevsky_Prospect",
    "lang": "en",
    "title": "Nevsky Prospect",
    "author": "Nikolai Gogol",
    "author_ru": "Николай Гоголь",
    "year": 1835,
    "title_original": "Невский проспект",
    "publication_note": "written in 1833-1834 and first published in the collection «Arabesques», 1835; one of the Petersburg Tales",
    "source_note": SRC_EN,
    "translated_from": "the Russian original",
    "parts": K,
    "names": dict(zip(K, EN)),
    "art": {"I": "01_nevsky_panorama", "II": "07_the_parting", "III": "15_great_hall", "IV": "19_grey_morning", "V": "23_the_door", "VI": "28_officers_evening",
            "VII": "31_the_nose", "VIII": "34_spurs_bargain", "IX": "38_the_seizure", "X": "41_demon_lamps"},
    "figures": [fig("04_promenade", "The hour of the promenade", "Час гулянья", 1), fig("08_petersburg_artist", "A Petersburg artist", "Петербургский художник"),
                fig("12_the_smile", "The smile", "Улыбка"), fig("16_the_dancers", "The ball", "Бал"), fig("17_lilac_dress", "The woman in lilac", "Дама в сиреневом платье"),
                fig("20_persian_shop", "The Persian’s shop", "Лавка персиянина"), fig("24_exhortation", "The sermon", "Увещание"),
                fig("29_pirogov_talents", "The lieutenant’s talents", "Таланты поручика"), fig("35_spurs_ready", "The spurs", "Шпоры"),
                fig("36_orderly_german", "An orderly German", "Аккуратный немец"), fig("37_window_blonde", "Meshchanskaya Street", "Мещанская улица"),
                fig("40_narrator_musing", "The narrator walks home", "Рассказчик идёт по проспекту")],
    "scenes": scenes,
    "art_alt": ALT,
    "focus": FOCUS,
    "fx": FX,
    "glossary": [
        ["Nevsky Prospect", "the main street of St Petersburg, running from the Admiralty to the Alexander Nevsky Monastery; in Gogol’s day the whole city went there to walk, to be seen and to see."],
        ["Table of Ranks", "the ladder of fourteen civil and military grades; an official’s rank decided his place, his pay and how he was addressed. Gogol’s walkers are known by their ranks."],
        ["collegiate registrar, secretary, titular and court councillor", "civil ranks from the bottom up: collegiate registrar (14th), provincial secretary (12th), collegiate secretary (10th), titular councillor (9th), court councillor (7th). Above them stand the actual state councillor (4th) and the privy councillor (3rd)."],
        ["Foreign Office", "the Collegium of Foreign Affairs, whose clerks were the gilded youth of the civil service; Gogol jokes that only they have black whiskers."],
        ["lieutenant and ensign", "junior officers: a lieutenant (poruchik) outranks an ensign (praporshchik). Pirogov is newly promoted and very proud of it."],
        ["droshky", "a light open carriage for hire."],
        ["rouble, kopeck, assignat", "a rouble is a hundred kopecks; the paper money of the time was assignats, “banknotes”."],
        ["Liteynaya, Meshchanskaya, Okhta", "Petersburg places: two streets and a suburb across the Neva where the poor were buried. Meshchanskaya Street is full of German craftsmen and small shops."],
        ["Perugino’s Bianca", "the young artist’s enthusiastic, slightly muddled praise: Perugino was Raphael’s teacher; Bianca is a name, not one of his pictures."],
        ["Schiller and Hoffmann", "the writers are named as a joke: this Schiller is a tinsmith and this Hoffmann a bootmaker, both German craftsmen in Petersburg."],
        ["Swabian, rappee", "Swabia is a region of southern Germany; rappee is a coarse snuff."],
        ["“Meine Frau! Was wollen Sie doch? Gehen Sie in the kitchen!”", "Schiller’s broken German-Russian: “My wife! What do you want, then? Go into the kitchen!” (Gogol’s own note renders it so.)"],
        ["Bulgarin, Grech, Orlov, “The Northern Bee”", "popular Petersburg writers and a newspaper of the day, favourites of the half-educated officers Gogol describes."],
        ["Filatka, “Woe from Wit”, “Dmitri Donskoi”", "a vaudeville (Filatka), Griboyedov’s comedy and Ozerov’s tragedy; the lieutenant despises the first and recites the others."],
        ["cannon and unicorn", "a barracks joke: the unicorn was an old kind of howitzer; the anecdote is about the guns’ different uses."],
        ["mazurka", "a Polish dance, the high point of a ball; the lieutenant shines in it."]],
    "thumb_art": "09_her_glance",
    "thumb_position": "30% 50%",
    "thumb_sub": "A STORY<br>FULL-CAST AUDIOBOOK",
    "cover_bg": ["#241c3a", "#14111a"],
    "summary": "On the great street of Petersburg two friends follow two women at nightfall: a dreaming young artist who meets his ideal and a vain lieutenant who meets a German tinsmith’s fists. Gogol’s most famous Petersburg tale, about a street where nothing is what it seems.",
    "site_description": "At nightfall on Nevsky Prospect two friends part to follow two women. The shy young artist Piskaryov, chasing a dark-haired beauty, finds his ideal in a house he cannot bear to look at, and builds a life out of dreams and opium; the lieutenant Pirogov, chasing a pretty German blonde, finds only the fists of her husband the tinsmith and an excellent mazurka. Between the tragic and the comic Gogol writes the street itself, which changes face from dawn to midnight and lies in all its hours. One of the great Petersburg Tales, in a new English translation, read as a full-cast audiobook.",
    "tags": ["Gogol", "Nikolai Gogol", "Nevsky Prospect", "Petersburg Tales", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "short story", "public domain", "English audiobook"],
    "hashtags": "#Gogol #audiobook #classicliterature #russianliterature #publicdomain",
    "episodes": [
        {"title": "The Dark Beauty", "from_part": "I", "to_part": "III", "thumb_art": "17_lilac_dress",
         "blurb": "A day on Nevsky Prospect from dawn to dusk, and at nightfall a young artist who follows a stranger through the lamps to a house, a carriage and a ball.",
         "title_ru": "Красавица",
         "blurb_ru": "День на Невском проспекте от рассвета до сумерек, а с наступлением вечера молодой художник, который идёт за незнакомкой сквозь огни к дому, карете и балу."},
        {"title": "The Lieutenant and the Tinsmith", "from_part": "IV", "to_part": "X", "thumb_art": "31_the_nose",
         "blurb": "The artist’s dreams and their end; then Lieutenant Pirogov follows his own blonde into Meshchanskaya Street, among German craftsmen. And a warning: do not trust Nevsky Prospect.",
         "title_ru": "Поручик и жестяник",
         "blurb_ru": "Сны художника и их конец; затем поручик Пирогов идёт за своей блондинкой в Мещанскую улицу, к немцам-ремесленникам. И предостережение: не верьте Невскому проспекту."}],
    "ru": {
        "title": "Невский проспект",
        "author": "Николай Гоголь",
        "names": dict(zip(K, RU)),
        "note": "Повесть 1835 года (из «Арабесок»). Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU,
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия частей и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "На закате по Невскому проспекту расходятся два приятеля, чтобы идти за двумя женщинами. Застенчивый художник Пискарев, преследуя темноволосую красавицу, находит свой идеал там, где не хотел бы его видеть, и строит жизнь из снов и опиума; поручик Пирогов, преследуя хорошенькую немку-блондинку, находит только кулаки её мужа-жестяника и удачную мазурку. Между трагическим и смешным Гоголь пишет саму улицу, которая меняется от рассвета до полночи и лжёт в любой час. Одна из петербургских повестей, в аудиоверсии по ролям.",
        "thumb_sub": "ПОВЕСТЬ<br>АУДИОКНИГА ПО РОЛЯМ",
        "hashtags": "#Гоголь #аудиокнига #русскаяклассика #петербургскиеповести #общественноедостояние",
        "tags": ["Гоголь", "Николай Гоголь", "Невский проспект", "Петербургские повести", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "повесть", "слушать книгу"],
    },
}
used = {s["art"] for s in scenes}
assert used == set(NAMES) == set(ALT) == set(FOCUS) and set(B["art"].values()) <= used and set(FX) <= used and {f["art"] for f in B["figures"]} <= used, (used ^ set(NAMES))
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures")
