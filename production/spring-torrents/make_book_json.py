#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json and the row table (build_inputs.py); picture names, alt texts and effects from art_meta.json (make_art.py)."""
import json
from make_art import NAMES

K = ["0"] + ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII", "XVIII", "XIX", "XX", "XXI", "XXII", "XXIII", "XXIV", "XXV",
              "XXVI", "XXVII", "XXVIII", "XXIX", "XXX", "XXXI", "XXXII", "XXXIII", "XXXIV", "XXXV", "XXXVI", "XXXVII", "XXXVIII", "XXXIX", "XL", "XLI", "XLII", "XLIII", "XLIV"]
EN = ["A Sleepless Night", "The Italian Confectioner’s", "The Fainting Boy", "Emil Revives", "Frau Lenore’s Welcome", "An Evening at the Rosellis’", "Pantaleone and Garcia", "Maltz’s Comedy",
      "Two Gentlemen Call", "Emil’s Confidence", "Lunch at the Rosellis’", "A Quiet Afternoon", "Gemma on Books", "Dinner and Coffee in the Garden", "About Sanin Himself", "Soden",
      "A German Dinner", "The Challenge", "The Terms of the Duel", "The Evening Before", "A Starry Night", "The Morning of the Duel", "The Duel", "After the Duel", "At Madame Roselli’s",
      "Sanin in Love", "Emil and Tartaglia", "The Public Garden", "Gemma’s Story", "Frau Lenore’s Despair", "Quiet Resignation", "Selling the Estate", "Departure", "The Road to Wiesbaden",
      "Maria Nikolaevna Polozova", "A Business Talk", "A Letter and a Walk", "Stating the Case", "The Wager", "The Theatre", "Cela ne tire pas à conséquence", "The Ride", "The Mountains",
      "The Garnet Cross", "The Letter from New York"]
RU = ["Бессонная ночь", "Итальянская кондитерская", "Обморок", "Эмиль приходит в себя", "Приём у фрау Леноре", "Вечер у Розелли", "Панталеоне и Гарсиа", "Комедия Мальца",
      "Двое посетителей", "Признание Эмиля", "Завтрак у Розелли", "Тихий послеполуденный час", "Джемма о книгах", "Обед и кофе в саду", "О самом Санине", "Соден",
      "Немецкий обед", "Вызов", "Условия поединка", "Вечер накануне", "Звёздная ночь", "Утро поединка", "Поединок", "После поединка", "У г-жи Розелли",
      "Санин влюблён", "Эмиль и Тарталья", "В общественном саду", "Рассказ Джеммы", "Отчаяние фрау Леноре", "Тихая резиньяция", "Продажа имения", "Отъезд", "Дорога в Висбаден",
      "Марья Николаевна Полозова", "Деловой разговор", "Письмо и прогулка", "«Изложение дела»", "Пари", "В театре", "Cela ne tire pas à conséquence", "Верхом", "В горах",
      "Гранатовый крестик", "Письмо из Нью-Йорка"]
assert len(K) == len(EN) == len(RU) == 45

meta = json.load(open("art_meta.json", encoding="utf-8"))
ALT, FX = meta["alt"], meta["fx"]
FOCUS = {n: [[0.5, 0.6], [0.3, 0.6], [0.72, 0.55]] for n in ALT}

SRC_EN = ("Russian text from ru.wikisource.org (the text of the 1872 novel, in modern spelling), compared word for word with az.lib.ru; the Wikisource paragraphs and chapter divisions are kept "
          "(the unnumbered opening, then chapters I-XLIV; the opening is marked 0 here), the epigraph is set at the head of the opening, and the closing date line is left out. "
          "The scanning errors of the Wikisource copy (Latin letters among Cyrillic ones in the foreign phrases, a few stray signs) were restored from the other copy and the context; "
          "each fix restores a word and none removes one. The English translation was made for this edition, paragraph for paragraph; "
          "French, German and Italian phrases are left as written and explained in the notes.")
SRC_RU = ("Текст из русской Викитеки (текст романа 1872 года в современной орфографии), сверенный слово в слово с az.lib.ru; абзацы и деление на главы Викитеки сохранены "
          "(безымянное начало, затем главы I–XLIV; здесь начало обозначено 0), эпиграф помещён в начале, заключительная строка с датой опущена. "
          "Ошибки распознавания викитечного текста (латинские буквы среди кириллических в иностранных фразах, несколько лишних знаков) исправлены по второй копии и по смыслу; "
          "каждая правка восстанавливает слово, ни одно не удалено. Английский перевод сделан для этого издания, абзац за абзацем; "
          "французские, немецкие и итальянские фразы оставлены как в оригинале и объяснены в примечаниях.")

rows = json.load(open("Spring_Torrents_voice_script.json"))
byid = {r["id"]: r for r in rows}
scenes = json.load(open("scenes.json"))
words = {k: 0 for k in K}
T = json.load(open("translation_en.json"))
for k in K:
    words[k] = sum(len(p.split()) for p in T[k])
# the picture at the head of a part (PDF): a part whose first scene starts at paragraph 1-2, one picture about every 1,200 words of reading
first = {}
for s in scenes:
    r = byid[s["id"]]
    first.setdefault(r["part"], []).append((r["paragraph"], s["art"]))
ART, acc = {}, 0
for k in K:
    cand = [a for n, a in first.get(k, []) if n <= (3 if k == "0" else 2)]
    if cand and (acc >= 1200 or not ART):
        ART[k] = cand[0]; acc = 0
    acc += words[k]
for k in K:     # a part with a picture of its own must not reuse a picture already used for another part
    pass
seen = set()
for k in list(ART):
    if ART[k] in seen:
        del ART[k]
    seen.add(ART[k]) if k in ART else None

gl = []
SKIP = set()
for l in open("glossary_all.txt", encoding="utf-8").read().split("\n"):
    if "|" in l:
        a, b = [x.strip() for x in l.split("|", 1)]
        if a.lower() not in SKIP and a:
            gl.append([a, b])

EP = [("0", "X", "The Confectioner’s in Frankfurt", "Кондитерская во Франкфурте",
       "A man of fifty-two, sleepless in his study, finds an old garnet cross and remembers a summer of 1840: a faint in a Frankfurt confectioner’s, a beautiful Italian girl, her mother, her brother and an old singer.",
       "Пятидесятидвухлетний человек не спит в своём кабинете, находит старый гранатовый крестик и вспоминает лето 1840 года: обморок во франкфуртской кондитерской, красавицу-итальянку, её мать, брата и старого певца."),
      ("XI", "XX", "Soden and the Insult", "Соден и оскорбление",
       "A quiet afternoon with the Rosellis, an excursion to Soden, a German dinner, and an officer’s insult that Sanin will not let pass: he leaves the officer his card, finds in old Pantaleone an unlikely second, and on the eve of the duel Gemma throws him a rose from her window in a sudden warm gale.",
       "Тихий день у Розелли, поездка в Соден, немецкий обед и оскорбление офицера, которое Санин не оставляет без ответа: он бросает офицеру свою карточку, находит в старом Панталеоне неожиданного секунданта, а накануне дуэли Джемма бросает ему из окна розу в порыве тёплого вихря."),
      ("XXI", "XXVI", "The Duel and the Declaration", "Поединок и объяснение",
       "The night before the duel, the little wood near Hanau and its comic end; then the visit to Madame Roselli’s house, the declaration that cannot be taken back, and Emil with his poodle.",
       "Ночь перед дуэлью, лесок близ Ганау и смешной её конец; затем визит в дом г-жи Розелли, признание, которое нельзя взять назад, и Эмиль со своим пуделем."),
      ("XXVII", "XXXII", "The Promise", "Обещание",
       "A walk in the public garden, Gemma’s story, Frau Lenore’s despair and her quiet resignation; Sanin decides to marry and to sell his estate, and sets out for Wiesbaden.",
       "Прогулка в общественном саду, рассказ Джеммы, отчаяние фрау Леноре и её тихая резиньяция; Санин решает жениться и продать имение и отправляется в Висбаден."),
      ("XXXIII", "XXXVIII", "Wiesbaden", "Висбаден",
       "The journey, an old schoolfellow’s wife who receives a stranger with her plaits hanging loose, a business talk that is not about business, a letter to Gemma and a wager.",
       "Дорога, жена старого школьного товарища, принимающая гостя с неподобранными косами, деловой разговор, который не о делах, письмо к Джемме и пари."),
      ("XXXIX", "XLIV", "The Spell and the Return", "Колдовство и возвращение",
       "The theatre box, the ride into the mountains, a thunderstorm; then thirty years later the old man in his study, a garnet cross and a letter from New York.",
       "Театральная ложа, поездка верхом в горы, гроза; а затем, тридцать лет спустя, старик в своём кабинете, гранатовый крестик и письмо из Нью-Йорка.")]

B = {
    "slug": "spring-torrents", "prefix": "Spring_Torrents", "lang": "en", "title": "Spring Torrents", "author": "Ivan Turgenev", "author_ru": "Иван Тургенев", "year": 1872, "title_original": "Вешние воды",
    "publication_note": "written in 1870-71 and first published in 1872 in the magazine «Вестник Европы»",
    "source_note": SRC_EN, "translated_from": "the Russian original", "parts": K, "names": dict(zip(K, EN)), "art": ART, "figures": [], "scenes": scenes, "art_alt": ALT, "focus": FOCUS, "fx": FX,
    "glossary": gl, "thumb_art": "THUMB", "thumb_position": "50% 50%", "thumb_sub": "A NOVEL<br>FULL-CAST AUDIOBOOK", "cover_bg": ["#243a4a", "#6a8a98"],
    "summary": "A middle-aged man finds a garnet cross in an old drawer and remembers the summer he was twenty-two: a Frankfurt confectioner’s, a girl of unforgettable beauty, a duel, a promise, and the woman who made him break it. Turgenev’s bittersweet masterpiece of first love.",
    "site_description": "A man of fifty-two, wretched with the emptiness of life, finds in an old drawer a small garnet cross, and a summer of thirty years ago comes back to him. In 1840 the young Dmitri Sanin, on his way home from Italy, wanders into an Italian confectioner’s in Frankfurt, where a girl in tears is crying for help for her fainting brother. It is the beginning of the most radiant weeks of his life: the proud and beautiful Gemma, her anxious mother, the pompous old singer Pantaleone, the engaged but unloved Herr Klüber, a duel with an insolent officer. Then, to raise money for the wedding, Sanin goes to Wiesbaden and meets Maria Nikolaevna Polozova, who has made up her mind to take whatever she wants. Turgenev’s late novel is the gentlest and most heartbreaking of his stories of love: the spring torrents of youth that carry everything before them and are gone.",
    "tags": ["Turgenev", "Ivan Turgenev", "Spring Torrents", "First Love", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "novel", "public domain", "English audiobook"],
    "hashtags": "#Turgenev #SpringTorrents #audiobook #classicliterature #russianliterature #publicdomain",
    "episodes": [{"title": t, "from_part": a, "to_part": b, "thumb_art": "EPTHUMB%d" % i, "blurb": bl, "title_ru": tr, "blurb_ru": blr} for i, (a, b, t, tr, bl, blr) in enumerate(EP)],
    "ru": {
        "title": "Вешние воды", "author": "Иван Тургенев", "names": dict(zip(K, RU)),
        "note": "Роман 1872 года. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU, "contents": "Содержание", "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия глав и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Пятидесятидвухлетний человек, измученный пустотой жизни, находит в старом ящике маленький гранатовый крестик, и перед ним встаёт лето тридцатилетней давности. В 1840 году молодой Дмитрий Санин, возвращаясь из Италии, заходит во Франкфурте в итальянскую кондитерскую, где девушка в слезах зовёт на помощь: её брат без чувств. Так начинаются самые светлые недели его жизни: гордая красавица Джемма, её встревоженная мать, напыщенный старик певец Панталеоне, нелюбимый жених герр Клюбер, дуэль с наглым офицером. Потом, чтобы собрать деньги на свадьбу, Санин едет в Висбаден и встречает Марью Николаевну Полозову, которая привыкла брать всё, что захочет. Поздний роман Тургенева — самая нежная и самая горькая из его историй о любви: вешние воды юности, которые несут всё перед собой и уходят.",
        "thumb_sub": "РОМАН<br>АУДИОКНИГА ПО РОЛЯМ", "hashtags": "#Тургенев #Вешниеводы #аудиокнига #русскаяклассика #общественноедостояние",
        "tags": ["Тургенев", "Иван Тургенев", "Вешние воды", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "роман", "первая любовь", "слушать книгу"]},
}
used = {s["art"] for s in scenes}
assert used == set(NAMES) == set(ALT) == set(FOCUS), (used ^ set(NAMES), set(ALT) ^ used)
B["_used"] = sorted(used)
import os
thumbs = json.load(open("thumbs_choice.json")) if os.path.exists("thumbs_choice.json") else None
if thumbs:
    B["thumb_art"] = thumbs["thumb_art"]
    for i, e in enumerate(B["episodes"]):
        e["thumb_art"] = thumbs["episodes"][i]
    del B["_used"]
    assert set(B["art"].values()) <= used and set(FX) <= used and thumbs["thumb_art"] in used and all(t in used for t in thumbs["episodes"])
    json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("book.json:", len(scenes), "scenes,", len(used), "pictures,", len(ART), "part pictures,", len(gl), "glossary entries")
else:
    json.dump(B["_used"], open("/dev/stdout", "w")); print("\nneed thumbs_choice.json {thumb_art, episodes:[6 names]}; part pictures:", len(ART))
