#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json (build_inputs.py <- scenes_plan.json); picture names, fx and alt texts from notes/scenes_desc.txt; the glossary from notes/terms_block*.txt (chosen terms)."""
import glob, json, re, collections
from make_art import NAMES

K = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII", "XVIII", "XIX", "XX", "XXI", "XXII", "XXIII", "XXIV", "XXV", "XXVI",
     "XXVII", "XXVIII", "XXIX", "XXX", "XXXI", "XXXII", "XXXIII", "XXXIV", "XXXV", "XXXVI", "XXXVII", "XXXVIII", "XXXIX", "XL", "XLI", "XLII"]
EN = ["A Night in Moscow", "The Road South", "The Mountains", "The Greben Line", "The Cornet’s Household", "The Cordon", "Dusk on the Terek", "The Hidden Watch", "The Abrek", "The Soldiers Come",
      "The Lodger", "Fetching the Chikhir", "The Square at Evening", "Eroshka’s Tales", "Olenin Alone", "Uncle Eroshka", "Lukashka and His Mother", "The Hunt Begins", "The Stag’s Lair",
      "Alone in the Forest", "The Scout", "The Grey Horse", "A Quiet Life", "Beletsky", "The Party", "A Sleepless Night", "Before the Harvest", "The Betrothal Party", "The Grape Harvest",
      "In the Vineyard", "Under the Pear Tree", "The Raid", "The Letter", "An Evening with the Landlords", "The Holiday", "Lukashka Returns", "The Cup of Chikhir", "The Round Dance",
      "A Late Night", "The Alarm", "Lukashka’s Wound", "The Parting"]
RU = ["Ночь в Москве", "Дорога на юг", "Горы", "Гребенская линия", "Дом хорунжего", "Кордон", "Сумерки на Тереке", "Секрет", "Абрек", "В станицу приходят солдаты",
      "Постоялец", "За чихирем", "Вечер на площади", "Рассказы дяди Ерошки", "Оленин один", "Дядя Ерошка", "Лукашка и мать", "Начало охоты", "Звериное логово",
      "Один в лесу", "Лазутчик", "Серая лошадь", "Тихая жизнь", "Белецкий", "Вечеринка", "Бессонная ночь", "Перед сбором винограда", "Сговор", "Сбор винограда",
      "В винограднике", "Под грушей", "Набег", "Письмо", "Вечер у хозяев", "Праздник", "Возвращение Лукашки", "Чапура чихиря", "Хоровод",
      "Поздний час", "Тревога", "Рана Лукашки", "Прощание"]

desc = collections.OrderedDict()
for l in open("notes/scenes_desc.txt", encoding="utf-8"):
    if " | " in l:
        n, fx, d = [x.strip() for x in l.split(" | ", 2)]
        desc[n] = (fx, d)
ALT = {n: re.sub(r"\s+", " ", d).rstrip(".") + "." for n, (fx, d) in desc.items()}
FX = {n: fx for n, (fx, d) in desc.items() if fx in ("rain", "snow", "flicker")}
FOCUS = {n: [[0.5, 0.58], [0.3, 0.62], [0.72, 0.6]] for n in desc}

rows = json.load(open("The_Cossacks_voice_script.json"))
byid = {r["id"]: r for r in rows}
scenes = json.load(open("scenes.json"))
first_para = {}
for s in scenes:
    first_para.setdefault(s["art"], (byid[s["id"]]["part"], byid[s["id"]]["paragraph"]))
ART = {}
for s in scenes:
    ART.setdefault(byid[s["id"]]["part"], s["art"])
assert list(ART) == K, set(K) ^ set(ART)


def fig(art, cap, cap_ru):
    part, p = first_para[art]
    return {"part": part, "after": max(1, p - 1), "art": art, "caption": cap, "caption_ru": cap_ru}


FIGS = [("08_olenin_sleigh_moonlit_thoughts", "The sleigh by moonlight", "Сани при луне"), ("23_lukashka_on_tower", "On the cordon tower", "На вышке кордона"),
        ("31_starry_night_terek_watch", "The hidden watch", "Секрет на Тереке"), ("54_lukashka_maryanka_porch", "Lukashka and Maryanka", "Лукашка и Марьяна"),
        ("64_eroshka_reminisces_firelight", "Eroshka remembers", "Ерошка вспоминает"), ("75_eroshka_tells_story_path", "On the forest path", "На лесной тропе"),
        ("81_olenin_in_deer_lair", "In the stag’s lair", "В зверином логове"), ("89_olenin_gives_grey_horse_yard", "The grey horse", "Серая лошадь"),
        ("101_beletsky_hut_interior_rugs", "Beletsky’s hut", "Хата Белецкого"), ("114_eroshka_dances_laughing", "Eroshka dances", "Ерошка пляшет"),
        ("129_olenin_letter_lamp_close", "The letter", "Письмо"), ("143_round_dance_circle_song", "The round dance", "Хоровод"), ("154_aftermath_sandhills_covered", "The sand hills", "Песчаные холмы")]
figures = [fig(*f) for f in FIGS if f[0] not in ART.values()]

# glossary: chosen terms with the translators' glosses
terms = collections.OrderedDict()
for f in sorted(glob.glob("notes/terms_block*.txt")):
    for l in open(f, encoding="utf-8"):
        if "|" in l:
            t, gl = l.split("|", 1); terms.setdefault(t.strip().lstrip("-* ").strip().lower(), (t.strip().lstrip("-* ").strip(), gl.strip()))
CHOSEN = ["stanitsa", "cordon", "abrek", "djigit", "aul", "arba", "beshmet", "cherkeska", "burka", "papakha", "shashka", "kinzhal", "gazyr", "kunak", "chikhir", "chapura", "kaymak", "pilaf",
          "saklya", "cornet", "sotnik", "uryadnik (sergeant)", "ataman", "hidden watch", "greben cossacks", "terek", "chechens", "nogai", "kabardian", "old believers", "circassian", "tatar",
          "chuvyaki", "sarafan", "kokoshnik", "zipun", "lapta", "monisto", "mamuk", "shamaika", "biryuk", "kobylka", "pomolit", "kordon", "peshkesh", "giaour", "mullah", "murid", "verst", "sazhen",
          "arshin", "pood", "rouble", "kopeck", "mazurka", "troika", "esaul", "kayuk", "kizyak", "yermolov", "shrovetide", "balalaika", "kibitka", "chapra", "stavropol", "kizlyar"]
glossary, seen = [], set()
for c in CHOSEN:
    if c in terms and terms[c][0].lower() not in seen and not (c == "kordon"):
        glossary.append([terms[c][0], re.sub(r"(?<=\w)'(?=\w)", "’", terms[c][1])]); seen.add(terms[c][0].lower())
print("glossary", len(glossary), "missing:", [c for c in CHOSEN if c not in terms])

SRC_EN = ("Russian text from ru.wikisource.org (L. N. Tolstoy, Complete Works in 90 volumes, vol. 6, Moscow, 1936), compared word for word with az.lib.ru; the two copies differ in spelling and a few "
          "words, the Wikisource text is kept as published, and a few plain scan errors were corrected from lib.ru. The author’s own notes are kept in square brackets. The English translation "
          "was made for this edition, paragraph for paragraph. The chapter titles were made for this edition (Tolstoy numbers the chapters 1-42).")
SRC_RU = ("Текст из русской Викитеки (Л. Н. Толстой, Полное собрание сочинений в 90 томах, т. 6, М., 1936), сверенный слово в слово с az.lib.ru; в орфографии и нескольких словах "
          "копии расходятся, текст Викитеки сохранён как издан, несколько явных ошибок распознавания исправлено по lib.ru. Примечания автора оставлены в квадратных скобках. "
          "Перевод на английский сделан для этого издания, абзац за абзацем. Названия глав сделаны для этого издания (Толстой нумерует главы 1-42).")

EPS = [("I", "V", "The Caucasus", "14_greben_terek_landscape", "Olenin leaves Moscow, drives south through the snow and the steppe, and sees the mountains; we meet the Greben Cossacks, Maryanka and her mother.",
        "Кавказ", "Оленин уезжает из Москвы, едет на юг через снега и степь и видит горы; мы знакомимся с гребенскими казаками, Марьяной и её матерью."),
       ("VI", "X", "The Abrek", "22_cossacks_cordon_yard_horses", "On the cordon, in the reeds of the Terek, Lukashka and the Cossacks lie in wait for the Chechens; Lukashka shoots a Chechen as he swims the river, and three days later soldiers are quartered in the stanitsa.",
        "Абрек", "На кордоне, в камышах Терека, Лукашка и казаки подстерегают чеченцев; Лукашка убивает чеченца, переплывающего реку, а через три дня в станицу становятся постоем солдаты."),
       ("XI", "XV", "The Lodger", "47_eroshka_bows_to_icons", "Olenin takes lodgings at the cornet’s, Vanyusha grumbles, Uncle Eroshka drinks Olenin’s chikhir and talks of the old days and of hunting, and an evening at the street corner brings Maryanka and Lukashka together.",
        "Постоялец", "Оленин поселяется у хорунжего, Ванюша ворчит, дядя Ерошка пьёт чихирь Оленина и рассказывает о старых временах и об охоте, а вечер на углу улицы сводит Марьяну и Лукашку."),
       ("XVI", "XX", "Uncle Eroshka’s Forest", "70_eroshka_calls_dogs_dawn", "The old hunter takes Olenin into the forest; the dogs, the pheasants, the stag’s lair, and Olenin alone among the mosquitoes with the thought of happiness.",
        "Лес дяди Ерошки", "Старый охотник ведёт Оленина в лес: собаки, фазаны, звериное логово и Оленин один среди комаров с мыслью о счастье."),
       ("XXI", "XXIV", "The Grey Horse", "87_olenin_lukashka_forest_road_dusk", "Chechens come to the cordon to ransom their dead, Lukashka is given a horse, a quiet life in the stanitsa goes on, and Beletsky arrives from the regiment.",
        "Серая лошадь", "На кордон приходят чеченцы выкупать убитого, Лукашка получает лошадь, в станице идёт тихая жизнь, и из полка приезжает Белецкий."),
       ("XXV", "XXX", "The Party and the Harvest", "104_party_beletsky_maryanka", "Beletsky’s party, Olenin’s sleepless nights, Lukashka’s courting at the window, the betrothal feast and the heat of the grape harvest.",
        "Вечеринка и сбор винограда", "Вечеринка у Белецкого, бессонные ночи Оленина, ухаживания Лукашки у окна, сговор и жаркий сбор винограда."),
       ("XXXI", "XXXVI", "The Letter", "129_olenin_letter_lamp_close", "In the vineyard Olenin cannot say his word; a raid, a letter to a friend, a holiday on the square, and Lukashka comes back.",
        "Письмо", "В винограднике Оленин не может сказать своего слова; набег, письмо к другу, праздник на площади и возвращение Лукашки."),
       ("XXXVII", "XLII", "The Parting", "160_troika_departs_yard_maryanka_bows", "A cup of chikhir, the round dance on the square, Olenin’s offer and the alarm of the abreks, Lukashka’s wound, and the last farewell.",
        "Прощание", "Чаша чихиря, хоровод на площади, предложение Оленина и тревога из-за абреков, рана Лукашки и последнее прощание.")]
episodes = [{"title": a[2], "from_part": a[0], "to_part": a[1], "thumb_art": a[3], "blurb": a[4], "title_ru": a[5], "blurb_ru": a[6]} for a in EPS]
used = {s["art"] for s in scenes}
assert used <= set(NAMES) and set(FX) <= used and {f["art"] for f in figures} <= used and set(ART.values()) <= used and all(e["thumb_art"] in used for e in episodes)

B = {
    "slug": "the-cossacks", "prefix": "The_Cossacks", "lang": "en", "title": "The Cossacks", "subtitle": "A Caucasian Tale of 1852",
    "author": "Leo Tolstoy", "author_ru": "Лев Толстой", "year": 1863, "title_original": "Казаки. Кавказская повесть 1852 года",
    "publication_note": "begun in 1852, finished in 1862 and first published in 1863 in «Русский вестник»",
    "source_note": SRC_EN, "translated_from": "the Russian original",
    "parts": K, "names": dict(zip(K, EN)), "art": ART, "figures": figures, "scenes": scenes, "art_alt": ALT, "focus": FOCUS, "fx": FX,
    "glossary": glossary,
    "thumb_art": "14_greben_terek_landscape", "thumb_position": "50% 55%", "thumb_sub": "A NOVELLA<br>FULL-CAST AUDIOBOOK", "cover_bg": ["#27365a", "#3a2a22"],
    "summary": "A young Moscow nobleman, tired of his own life, goes to the Caucasus and lodges in a Cossack village on the Terek, where an old hunter, a proud girl and a young djigit show him what a simple life could be.",
    "site_description": ("Dmitry Olenin, a rich young Muscovite who has wasted his youth, leaves for the Caucasus as a cadet. In a Cossack village on the Terek he is lodged with a cornet’s family. "
                         "He meets Uncle Eroshka, a huge old hunter who has lived through everything, the lovely Maryanka, who is promised to the brave young Lukashka, and the soldiers’ world of the cordons "
                         "and the raids of Chechen abreks across the river. In the forest, among the mountains and the vineyards, Olenin dreams of happiness through self-sacrifice and of becoming one of them; "
                         "but the Cossacks see only a gentleman, and the village goes its own way, with its songs, its wine, its feuds and its deaths. Tolstoy’s first great novel of nature, "
                         "love and the gulf between two ways of life, in a new English translation made for this edition, with a full cast of voices."),
    "tags": ["Tolstoy", "Leo Tolstoy", "The Cossacks", "Kazaki", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "novella", "Caucasus", "public domain", "English audiobook"],
    "hashtags": "#Tolstoy #TheCossacks #audiobook #classicliterature #russianliterature #publicdomain",
    "episodes": episodes,
    "ru": {
        "title": "Казаки", "subtitle": "Кавказская повесть 1852 года", "author": "Лев Толстой", "names": dict(zip(K, RU)),
        "note": "Кавказская повесть, начатая в 1852 году и опубликованная в 1863-м. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU, "contents": "Содержание", "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия глав и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": ("Дмитрий Оленин, богатый московский молодой человек, прожигавший жизнь, уезжает на Кавказ юнкером. В казачьей станице на Тереке он живёт в доме хорунжего. "
                        "Здесь он встречает дядю Ерошку, огромного старого охотника, прекрасную Марьяну, обещанную храброму Лукашке, и мир кордонов и набегов чеченских абреков за рекой. "
                        "В лесу, среди гор и виноградников, Оленин мечтает о счастье в самоотречении и о том, чтобы стать своим, но казаки видят в нём только барина, а станица живёт своей жизнью "
                        "с песнями, вином, ссорами и смертями. Первая большая повесть Толстого о природе, любви и пропасти между двумя укладами, в исполнении полного состава голосов."),
        "thumb_sub": "ПОВЕСТЬ<br>АУДИОКНИГА ПО РОЛЯМ", "hashtags": "#Толстой #Казаки #аудиокнига #русскаяклассика #общественноедостояние",
        "tags": ["Толстой", "Лев Толстой", "Казаки", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "повесть", "Кавказ", "слушать книгу"],
    },
}
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures,", len(figures), "figures,", len(episodes), "episodes")
