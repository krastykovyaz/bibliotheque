#!/usr/bin/env python3
"""Writes book.json for the set of The Frigate Pallada: Volume I, chapters I-IV, 15 episodes. Scene starts from scenes.json (build_inputs.py); picture names, chapter pictures and print figures
from make_art.py (art_1..art_5.py); chapter titles from tr/titles_01.txt. Keys of the parts: "I" and "II" (the chapters of Volume I)."""
import glob, json, re
from make_art import NAMES, PART_ART, FIGURES

src = json.load(open("source_clean.json", encoding="utf-8"))
K = [x["part"] for x in src]
EN, RU = {}, {}
for f in sorted(glob.glob("tr/titles_*.txt")):
    for l in open(f, encoding="utf-8").read().split("\n"):
        p = [x.strip() for x in l.split("|")]
        if len(p) == 3 and p[0] in K:
            EN[p[0]], RU[p[0]] = p[1], p[2]
assert set(EN) == set(K)

SRC_EN = ("Russian text from az.lib.ru (Volume I, 1858 text in modern spelling). Chapters I and II were compared word for word with ru.wikisource.org (chapter I: the Complete Works of 1997 edition; chapter II: the Wikisource copy of the "
          "same az.lib.ru text); chapters III and IV: az.lib.ru only. The differences between editions are left as published, and only plain scanning errors are corrected, twenty-two in all, each restoring a word or a sign and none removing one. "
          "The editor's bracketed translations of foreign phrases and the editorial footnotes are not part of the text. The headings \u00abKapshtat\u00bb and \u00abThe Cape Colony\u00bb stand inside chapter IV as short paragraphs. "
          "This set of the book contains the first four chapters of Volume I, from Kronstadt to the departure from the Cape of Good Hope (1852-1853); the rest of the voyage follows in later parts. "
          "The English translation was made for this edition, paragraph for paragraph; foreign phrases are kept as written and explained in the notes.")

SRC_RU = ("Текст по az.lib.ru (том I, издание 1858 года в современной орфографии). Главы I и II сверены слово в слово с русской Викитекой (глава I: Полное собрание сочинений, 1997; глава II: копия того же текста az.lib.ru на Викитеке); "
          "главы III и IV: только az.lib.ru. Расхождения между изданиями оставлены как опубликованы, исправлены только явные ошибки распознавания, всего двадцать две, и каждая восстанавливает слово или знак, ни одно слово не удалено. "
          "Переводы иностранных фраз в квадратных скобках и редакторские сноски в текст не входят. Заголовки «Капштат.» и «Капская колония.» оставлены внутри главы IV короткими абзацами. "
          "Этот выпуск книги содержит четыре первые главы тома I, от Кронштадта до отплытия с мыса Доброй Надежды (1852-1853 годы); продолжение плавания будет в следующих частях. "
          "Английский перевод сделан для этого издания, абзац за абзацем; иностранные фразы оставлены как в оригинале и объяснены в примечаниях.")

def human(n): return re.sub(r"^\d+_", "", n).replace("_", " ")
ALT = {n: "Illustration: " + human(n) for n in NAMES}
scenes = json.load(open("scenes.json"))
D = [[0.5, 0.55], [0.3, 0.62], [0.72, 0.6]]
FOCUS = {n: D for n in NAMES}
FX = {}
for n in NAMES:
    h = human(n)
    if re.search(r"candle|lamp|lantern|night|evening|gaslight|dusk", h): FX[n] = "flicker"
    if re.search(r"\brain|storm|squall", h): FX[n] = "rain"
    if re.search(r"snow|sleigh|icy", h): FX[n] = "snow"

gl = []
for l in open("glossary_all.txt", encoding="utf-8").read().split("\n"):
    if "|" in l:
        a, b = [x.strip() for x in l.split("|", 1)]
        if a: gl.append([a, b])

_ET = json.load(open("episodes_text.json", encoding="utf-8"))
# (from part, from paragraph, to part, to paragraph, thumbnail picture): the fifteen episodes of this set (EP1-EP6: chapters I-II, EP7-EP15: chapters III-IV)
RANGES = [("I", None, "I", 27, "108_frigate_leaves_kronstadt"), ("I", 28, "I", 58, "118_sound_kronborg"), ("I", 59, "I", 84, "215_wellington_funeral"),
          ("I", 85, "I", 139, "308_christmas_eve_boat"), ("II", None, "II", 46, "407_frigate_in_storm"), ("II", 47, "II", None, "503_funchal_from_sea"),
          ("III", None, "III", 40, "607_flying_fish_sapphire_sea"), ("III", 41, "IV", 17, "709_clouds_like_golden_castles"), ("IV", 18, "IV", 55, "804_three_mountains"), ("IV", 56, "IV", 103, "913_diaz_cape_of_storms"),
          ("IV", 104, "IV", 147, "1010_table_bay_new_era"), ("IV", 148, "IV", 176, "1112_farm_elsenburg_on_the_hill"), ("IV", 177, "IV", 221, "1213_lookout_over_paarl_valley"),
          ("IV", 222, "IV", 262, "1312_hot_spring_steam"), ("IV", 263, "IV", None, "1418_pallada_puts_to_sea")]
assert len(_ET) == len(RANGES)
EPS = []
for (a, pa, b, pb, art), e in zip(RANGES, _ET):
    d = {"title": e["title"], "from_part": a, "to_part": b, "thumb_art": art, "blurb": e["blurb"], "title_ru": e["title_ru"], "blurb_ru": e["blurb_ru"]}
    if pa: d["from_paragraph"] = pa
    if pb: d["to_paragraph"] = pb
    for key, T in (("chapters", EN), ("chapters_ru", RU)):
        d[key] = [[k, pa if (k == a and pa) else 1, f"{k} {T[k]}"] for k in K[K.index(a):K.index(b) + 1]]
    EPS.append(d)

SUMMARY_EN = "Goncharov's travel letters from the frigate Pallada, 1852-1853: a Petersburg homebody sails from Kronstadt through London, Madeira, the tropics and the equator to the Cape of Good Hope, and travels inland with the coachman Vandyk. Part one of the voyage, 15 episodes."

DESC_EN = ("In October 1852 the Petersburg official and novelist Ivan Goncharov, forty years old and the least adventurous of men, sails round the world as secretary to Admiral Putyatin on the frigate Pallada, bound for Japan. "
           "His letters to friends became The Frigate Pallada, the best-loved Russian travel book: warm, ironic, observant and often very funny. This set covers the first four chapters of Volume I: the reluctant farewell, "
           "Kronstadt and the wardroom, the cold Baltic and a cholera scare, a week in London, Christmas at Spithead, the Bay of Biscay storm with the cheerfully unflappable Grandad, Madeira with its palanquins and wine; "
           "then the tropics, a landing at St Jago in the Cape Verde Islands, the long calm under the equator and the Southern Cross; and finally the Cape of Good Hope: Simon's Bay, Cape Town and Mrs Welch's hotel, "
           "and a long journey inland with the tall coachman Vandyk, through the Dutch and Huguenot wine farms of Stellenbosch and Paarl, the Dutch farms, a convict road prison in the mountains, the hot springs of Worcester, "
           "the history of the colony and its wars with the Xhosa, and the farewell on 12 April 1853. With a new English translation made for this edition, voices for the officers and servants, and a picture for every scene. "
           "Chapters I-IV of Volume I, 15 episodes (about 11 hours 35 minutes); the voyage continues in later parts.")

DESC_RU = ("В октябре 1852 года петербургский чиновник и писатель Иван Гончаров, сорокалетний домосед, отправляется вокруг света секретарём адмирала Путятина на фрегате «Паллада» к берегам Японии. "
           "Его письма к друзьям стали «Фрегатом «Палладой»», самой любимой русской книгой путешествий: тёплой, ироничной, наблюдательной и очень смешной. Этот выпуск охватывает четыре первые главы тома I: неохотное прощание, "
           "Кронштадт и кают-компания, холодная Балтика и холера, неделя в Лондоне, Рождество на Спитгедском рейде, шторм в Бискайском заливе и неунывающий дед, Мадера с носилками и вином; "
           "затем тропики, высадка на острове Сант-Яго в архипелаге Зелёного Мыса, долгий штиль под экватором и Южный Крест; и наконец мыс Доброй Надежды: Симонс-бей, Капштат и гостиница миссис Уэлч, "
           "а потом долгая поездка вглубь колонии с высоким кучером Вандиком через голландские и гугенотские винодельческие края Стелленбоса и Паарля, голландские фермы, каторжную дорожную тюрьму в горах, горячие ключи Вустера, "
           "историю колонии и её войн с коса и прощание 12 апреля 1853 года. Текст по az.lib.ru, английский перевод сделан для этого издания, голоса офицеров и слуг, картина к каждой сцене. "
           "Главы I-IV тома I, 15 эпизодов (около 11 часов 35 минут); плавание продолжится в следующих частях.")

B = {
    "slug": "the-frigate-pallada", "prefix": "The_Frigate_Pallada", "lang": "en", "title": "The Frigate Pallada", "author": "Ivan Goncharov", "author_ru": "Иван Гончаров", "year": 1858,
    "title_original": "Фрегат «Паллада»",
    "publication_note": "travel sketches written during the voyage of 1852-1855 and first published in book form in 1858; this edition: Volume I, chapters I-IV (Kronstadt, England, Madeira, the tropics, the Cape of Good Hope)",
    "source_note": SRC_EN, "translated_from": "the Russian original", "parts": K, "names": EN, "art": {k: PART_ART[k] for k in K}, "figures": FIGURES, "scenes": scenes,
    "art_alt": ALT, "focus": FOCUS, "fx": FX, "glossary": gl, "thumb_art": PART_ART["I"], "thumb_position": "50% 45%", "thumb_sub": "TRAVEL SKETCHES<br>AUDIOBOOK · PART 1", "cover_bg": ["#1d3a66", "#e08a60"],
    "summary": SUMMARY_EN, "site_description": DESC_EN,
    "tags": ["Goncharov", "Ivan Goncharov", "The Frigate Pallada", "Frigate Pallada", "Fregat Pallada", "audiobook", "travel audiobook", "Russian literature", "classic literature", "travel writing", "public domain",
             "English audiobook", "sea voyage", "19th century", "Cape of Good Hope", "Cape Town"],
    "hashtags": "#Goncharov #FrigatePallada #audiobook #classicliterature #russianliterature #travel #publicdomain",
    "episodes": EPS,
    "ru": {"title": "Фрегат «Паллада»", "author": "Иван Гончаров", "names": RU,
           "note": "Очерки путешествия, 1858. Первый выпуск: от Кронштадта до мыса Доброй Надежды. Издание для чтения с иллюстрациями.", "source_note": SRC_RU, "contents": "Содержание", "back": "О тексте",
           "small": "Текст находится в общественном достоянии. Названия глав и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
           "description": DESC_RU, "thumb_sub": "ОЧЕРКИ ПУТЕШЕСТВИЯ<br>АУДИОКНИГА · ЧАСТЬ 1", "hashtags": "#Гончаров #ФрегатПаллада #аудиокнига #русскаяклассика #путешествие #общественноедостояние",
           "tags": ["Гончаров", "Иван Гончаров", "Фрегат Паллада", "аудиокнига", "аудиокнига на русском", "русская классика", "очерки путешествия", "путешествие", "мыс Доброй Надежды", "слушать книгу"]},
}
used = {s["art"] for s in scenes}
assert used == set(NAMES), used ^ set(NAMES)
assert set(B["art"].values()) <= used and {f["art"] for f in FIGURES} <= used and {e["thumb_art"] for e in EPS} <= used
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures,", len(FIGURES), "figures,", len(gl), "glossary entries,", len(EPS), "episodes")
