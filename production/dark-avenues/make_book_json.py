#!/usr/bin/env python3
"""Writes book.json from scenes.json / scenes_meta.json / the voice script (build_inputs.py), the art modules (FX) and the texts below."""
import importlib, glob, json, os, re, sys
sys.dont_write_bytecode = True
from stories import STORIES

W = r"[^\W\d_]+(?:[-’'][^\W\d_]+)*"
words = lambda s: len(re.findall(W, s))
scenes = json.load(open("scenes.json"))
meta = json.load(open("scenes_meta.json"))
rows = json.load(open("Dark_Avenues_voice_script.json", encoding="utf-8"))
T = json.load(open("translation_en.json", encoding="utf-8"))
K = [s["part"] for s in STORIES]
EN = [s["en"] for s in STORIES]
RU = [s["ru"] for s in STORIES]
row_of = {r["id"]: r for r in rows}

FX = {}
for f in sorted(glob.glob("art_*.py")):
    FX.update(getattr(importlib.import_module(os.path.splitext(f)[0]), "FX", {}))
FX = {k: v for k, v in FX.items() if k in {s["art"] for s in scenes}}
ALT = {n: m["alt"] for n, m in meta.items()}
FOCUS = {n: [[0.5, 0.55], [0.3, 0.62], [0.72, 0.6]] for n in ALT}

# the picture at the head of each story: its first scene
art_of_part, first_para = {}, {}
for s in scenes:
    r = row_of[s["id"]]
    art_of_part.setdefault(r["part"], s["art"])
    nontext = sum(1 for p in T[r["part"]][:r["paragraph"]] if not p.startswith("§ "))     # text paragraphs up to and including this one
    first_para[s["art"]] = (r["part"], nontext)
assert set(art_of_part) == set(K)


def caption(art):
    t = ALT[art].split(",")[0].split(" with ")[0].split(" while ")[0].strip().rstrip(".")
    return t[:1].upper() + t[1:]


# inline figures: one more picture in the long stories (about every 1,700 words), never the opener
figs = []
for s in STORIES:
    part = s["part"]
    ew = sum(words(p) for p in T[part] if not p.startswith("§ "))
    arts = [x["art"] for x in scenes if row_of[x["id"]]["part"] == part][1:]
    k = int(ew // 1700)
    if k and arts:
        picks = [arts[min(len(arts) - 1, int(len(arts) * (j + 1) / (k + 1)))] for j in range(k)] if len(arts) > k else arts[:k]
        for a in dict.fromkeys(picks):
            p, after = first_para[a]
            figs.append({"part": part, "after": max(1, after - 1), "art": a, "caption": caption(a)})

SRC_EN = ("Russian text of the final cycle in its author's order (the 1953 edition: forty stories in three parts), from the Collected Works in six volumes (Moscow, 1987) as posted on "
          "traumlibrary.ru, compared word by word with az.lib.ru (the three stories «Гость», «Барышня Клара», «Железная Шерсть» are not in that copy of the cycle; the last two were compared with az.lib.ru and libcat.ru); "
          "plain scan errors were not found in the main copy, the author's spelling and the dates under the stories were left as printed. The English translation was made for this edition from the Russian, paragraph for paragraph.")
SRC_RU = ("Текст цикла в последней авторской редакции (издание 1953 года: сорок рассказов в трёх книгах) по Собранию сочинений в шести томах (М., 1987), как он размещён на traumlibrary.ru, "
          "сверен слово в слово с az.lib.ru (рассказов «Гость», «Барышня Клара», «Железная Шерсть» нет в той копии цикла; два последних сверены с az.lib.ru и libcat.ru). Явных ошибок распознавания "
          "в основном тексте не найдено; авторское написание сохранено, даты под рассказами не включены в чтение. Перевод на английский сделан для этого издания, абзац за абзацем.")

# episodes: story boundaries, 40-60 minutes of English audio where the stories allow it
EPS = [
    ("I", "IV", "Dark Avenues, The Caucasus, Ballad and Styopa", "Тёмные аллеи, Кавказ, Баллада и Степа", None,
     "A general stops at a coaching inn and finds the woman he loved and left; a secret journey to the Caucasian coast; a Christmas night and a wanderer's ballad; a young merchant caught by a thunderstorm.",
     "Генерал останавливается на почтовой станции и встречает женщину, которую любил и бросил; тайная поездка на кавказский берег; святочная ночь и баллада странницы; молодой купец, застигнутый грозой."),
    ("V", "VII", "Muza, A Late Hour and Rusya", "Муза, Поздний час и Руся", None,
     "A painter's strange winter and a girl called Muza; a man walking in memory through the town where he loved at nineteen; an express that stops at a small station, and a story of first love.",
     "Странная зима художника и девушка по имени Муза; человек, мысленно идущий по городу, где любил в девятнадцать лет; экспресс, остановившийся на маленькой станции, и история первой любви."),
    ("VIII", "XIII", "Six Short Stories", "Шесть коротких рассказов", None,
     "A treasury clerk's young wife, a seminarian and a kitchen simpleton, a student and the nurse of his uncle, a sky the colour of emerald, a guest at a flat, and a night cart pursued by wolves.",
     "Молодая жена казначейского чиновника, семинарист и кухарка-дурочка, студент и сиделка его дяди, небо цвета смарагда, гость в чужой квартире и ночная повозка, за которой гонятся волки."),
    ("XIV", "XV", "Visiting Cards and Zoyka and Valeria", "Визитные карточки и Зойка и Валерия", None,
     "A writer and a married woman on a Volga steamer in early autumn; a Moscow family, a summer dacha among the pines, and a student who loves the wrong sister.",
     "Писатель и замужняя женщина на волжском пароходе ранней осенью; московская семья, летняя дача в сосновом лесу и студент, полюбивший не ту сестру."),
    ("XVI", "XVII", "Tanya and In Paris", "Таня и В Париже", None,
     "A country maid, her master and a winter at the edge of the revolution; a lonely Russian émigré and a Paris waitress.",
     "Горничная, её барин и зима накануне революции; одинокий русский эмигрант и парижская официантка."),
    ("XVIII", "XIX", "Galya Ganskaya and Heinrich", "Галя Ганская и Генрих", None,
     "An artist and a former sailor on a Paris terrace in April, remembering Odessa; a frosty Moscow evening, a fast cabbie and a hotel.",
     "Художник и бывший моряк на парижской террасе в апреле вспоминают Одессу; морозный московский вечер, лихач и гостиница."),
    ("XX", "XX", "Natalie", "Натали", None,
     "The longest story of the book: a student, two cousins, a country house and years of a love that never quite arrives.",
     "Самый длинный рассказ книги: студент, две кузины, усадьба и годы любви, которая так и не приходит."),
    ("XXI", "XXV", "In a Familiar Street, The River Tavern, The Godmother, The Beginning and Dubki", "В одной знакомой улице, Речной трактир, Кума, Начало и «Дубки»", None,
     "A Paris boulevard at night; a Prague restaurant and a confession; summer cottages near Moscow; a boy's first love at Christmas; a guards cornet in the days of Nicholas I.",
     "Парижский бульвар ночью; ресторан «Прага» и исповедь; подмосковные дачи; первая любовь мальчика на рождественских каникулах; гвардейский корнет времён Николая Павловича."),
    ("XXVI", "XXXI", "Miss Clara to the Steamer Saratov", "От Барышни Клары до парохода «Саратов»", None,
     "A Georgian merchant's son in Petersburg; a moonlit boulevard in Moscow; a painter's model; a wanderer and a bear; June 1914 and a cold autumn; a steamer in May.",
     "Сын грузинского купца в Петербурге; лунный бульвар в Москве; натурщица художника; странник и медведь; июнь четырнадцатого года и холодная осень; пароход в мае."),
    ("XXXII", "XXXVI", "The Raven to The Swing", "От «Ворона» до «Качелей»", None,
     "A father who looked like a raven; a gipsy girl on a train to Arles; a hundred rupees at a hotel by the ocean; a woman at a pension in Cannes; a summer evening and a swing.",
     "Отец, похожий на ворона; цыганка в поезде до Арля; сто рупий в гостинице у океана; женщина в пансионе в Каннах; летний вечер и качели."),
    ("XXXVII", "XXXIX", "Clean Monday, The Chapel and In Judea, in Spring", "Чистый понедельник, Часовня и Весной, в Иудее", None,
     "A Moscow winter of theatres, restaurants and the Kremlin bells, ending on the first day of Lent; a ruined chapel in a summer field; a man who remembers a spring in Judea.",
     "Московская зима, театры, рестораны и кремлёвские колокола, заканчивающаяся в первый день Великого поста; разрушенная часовня в летнем поле; человек, вспоминающий весну в Иудее."),
    ("XL", "XL", "A Night's Lodging", "Ночлег", None,
     "The last story of the book: a night in a remote mountain region in the south of Spain.",
     "Последний рассказ книги: ночь в глухом горном краю на юге Испании."),
]
episodes = []
for a, b, t, tr, art, bl, blr in EPS:
    first = art_of_part[a]
    episodes.append({"title": t, "from_part": a, "to_part": b, "thumb_art": art_of_part[a] if art is None else first,
                     "blurb": bl, "title_ru": tr, "blurb_ru": blr})

GLOSS = [
    ["Dark Avenues", "the title is from a poem by Nikolai Ogaryov: «Around, wild rose bloomed red, / there stood an avenue of dark lime trees»; Bunin's own favourite title for the cycle was Wild Rose."],
    ["verst", "an old Russian measure of distance, a little over a kilometre."],
    ["tarantass", "a long, springless, four-wheeled carriage for long roads, with a folding hood."],
    ["samovar", "a metal urn with a chimney for boiling water for tea, the centre of every Russian table."],
    ["Lent and Clean Monday", "the great fast before Easter; its first day, Clean Monday, is the day of cleansing after the carnival of the Forgiveness Sunday."],
    ["izba", "a peasant log hut; a post house or an inn on a country road is often just a long izba."],
    ["icon lamp", "a small oil lamp burning day and night before the icons in the corner of the room."],
    ["emigration", "after 1917 Bunin lived in France; many of the later stories were written in Grasse in 1940-1944 and look back at the old Russia."],
]
seen = {g[0] for g in GLOSS}
for g in json.load(open("glossary_raw.json", encoding="utf-8")):
    if g["term"] not in seen and g["term"] not in ("Old Street", "Goncharov", "Shustov", "blizzard", "the Lavy", "Niva", "Kisa", "Clean Monday"):
        GLOSS.append([g["term"], g["text"][:1].upper() + g["text"][1:] + ("" if g["text"].endswith(".") else ".")])
        seen.add(g["term"])

DESC_EN = ("Forty stories of love and parting, written in the south of France in 1937-1944 and gathered in a book that its author called the best he had written. "
           "An old general meets at a coaching inn the peasant girl he loved and left; a man shoots himself after a summer on the Caucasian coast; a girl waits in an empty house in a blizzard; "
           "a student and a nurse; a cold autumn that ends a life; a Moscow winter ending on Clean Monday. Bunin's prose is exact, sensuous and unsentimental: a weather, a smell, a hand, and a whole life shown through them. "
           "Adult themes: desire, adultery, sexual violence, suicide and war; unsuitable for young listeners.")
DESC_RU = ("Сорок рассказов о любви и разлуке, написанных на юге Франции в 1937-1944 годах и собранных в книгу, которую автор считал лучшей из своих. "
           "Старый генерал встречает на почтовой станции крепостную, которую когда-то любил и бросил; человек стреляется после лета на кавказском берегу; девушка ждёт в пустом доме в метель; "
           "студент и сиделка; холодная осень, оборвавшая жизнь; московская зима, кончающаяся Чистым понедельником. Проза Бунина точна, чувственна и лишена сентиментальности: погода, запах, рука, "
           "и через них вся жизнь. Взрослые темы: страсть, измена, насилие, самоубийство и война; не для юных слушателей.")

B = {
    "slug": "dark-avenues", "prefix": "Dark_Avenues", "lang": "en", "title": "Dark Avenues", "author": "Ivan Bunin", "author_ru": "Иван Бунин", "year": 1953,
    "title_original": "Тёмные аллеи",
    "publication_note": "written in 1937-1949 and published as a book in Paris in 1946 and, in the author's final form with forty stories, in New York in 1953 (Chekhov Publishing House)",
    "source_note": SRC_EN, "translated_from": "the Russian original",
    "parts": K, "names": dict(zip(K, EN)), "art": art_of_part, "figures": figs, "scenes": scenes, "art_alt": ALT, "focus": FOCUS, "fx": FX, "glossary": GLOSS,
    "thumb_art": art_of_part["I"], "thumb_position": "50% 50%", "thumb_sub": "FORTY STORIES<br>FULL-CAST AUDIOBOOK", "cover_bg": ["#161a2a", "#6b5a3c"],
    "mature": True,
    "summary": "Bunin's last great book: forty short stories of love, desire and parting, written in France during the war years, from Dark Avenues to Clean Monday. For adults.",
    "site_description": DESC_EN,
    "tags": ["Bunin", "Ivan Bunin", "Dark Avenues", "Clean Monday", "Cold Autumn", "Natalie", "short stories", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "public domain", "English audiobook"],
    "hashtags": "#Bunin #audiobook #classicliterature #russianliterature #publicdomain",
    "episodes": episodes,
    "ru": {
        "title": "Тёмные аллеи", "author": "Иван Бунин", "names": dict(zip(K, RU)),
        "note": "Сорок рассказов, 1937-1953. Издание для чтения с оригинальными иллюстрациями. Для взрослых читателей.",
        "source_note": SRC_RU, "contents": "Содержание", "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": DESC_RU, "thumb_sub": "СОРОК РАССКАЗОВ<br>АУДИОКНИГА ПО РОЛЯМ", "hashtags": "#Бунин #аудиокнига #русскаяклассика #ТёмныеАллеи #общественноедостояние",
        "tags": ["Бунин", "Иван Бунин", "Тёмные аллеи", "Чистый понедельник", "Холодная осень", "Натали", "рассказы", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "слушать книгу"],
    },
}
used = {s["art"] for s in scenes}
assert used == set(ALT) and set(B["art"].values()) <= used and set(FX) <= used and {f["art"] for f in figs} <= used
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures,", len(figs), "figures,", len(episodes), "episodes,", len(FX), "fx")
