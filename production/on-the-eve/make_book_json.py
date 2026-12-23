#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json (build_inputs.py); picture names, chapter pictures and print figures from make_art.py (art_1..art_7.py); chapter titles from tr/titles_*.txt."""
import glob, json, re
from make_art import NAMES, PART_ART, FIGURES

def roman(n):
    r = ""
    for v, c in ((10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")):
        while n >= v: r += c; n -= v
    return r
K = [roman(i) for i in range(1, 36)]
EN, RU = {}, {}
for f in sorted(glob.glob("tr/titles_*.txt")):
    for l in open(f, encoding="utf-8").read().split("\n"):
        p = [x.strip() for x in l.split("|")]
        if len(p) == 3 and p[0] in K:
            EN[p[0]], RU[p[0]] = p[1], p[2]
assert set(EN) == set(K), set(K) - set(EN)

SRC_EN = ("Russian text from ru.wikisource.org («Накануне», chapters I-XXXV, the novel as first published in 1860), compared word for word with az.lib.ru; eight scan errors of the Wikisource copy were "
          "restored from the other copy and the context (each restores a word; none removes one), and the signature and closing quotation mark of Elena’s last letter, which Wikisource sets in a separate "
          "aligned block, were put back. The novel has thirty-five chapters, the last of which serves as its epilogue. The English translation was made for this edition, paragraph for paragraph; "
          "French, German, Italian and Latin phrases are left as written and explained in the notes.")
SRC_RU = ("Текст из русской Викитеки («Накануне», главы I-XXXV, роман в первой публикации 1860 года), сверенный слово в слово с az.lib.ru; восемь ошибок распознавания викитечного текста исправлены "
          "по второй копии и по смыслу (каждая правка восстанавливает слово, ни одно не удалено), а подпись и закрывающая кавычка последнего письма Елены, которые в Викитеке набраны отдельным блоком, "
          "возвращены на место. В романе тридцать пять глав, последняя из которых служит эпилогом. Английский перевод сделан для этого издания, абзац за абзацем; французские, немецкие, итальянские "
          "и латинские фразы оставлены как в оригинале и объяснены в примечаниях.")

def human(n): return re.sub(r"^\d+_", "", n).replace("_", " ")
ALT = {n: "Illustration: " + human(n) for n in NAMES}
rows = json.load(open("On_the_Eve_voice_script.json"))
scenes = json.load(open("scenes.json"))
D = [[0.5, 0.55], [0.3, 0.62], [0.72, 0.6]]
FOCUS = {n: D for n in NAMES}
FX = {}
for n in NAMES:
    h = human(n)
    if re.search(r"candle|lamp|night|evening|fire|lit|window", h): FX[n] = "flicker"
    if re.search(r"\brain|storm|downpour", h): FX[n] = "rain"
    if re.search(r"snow|sledge|frost", h): FX[n] = "snow"

gl = []
for l in open("glossary_all.txt", encoding="utf-8").read().split("\n"):
    if "|" in l:
        a, b = [x.strip() for x in l.split("|", 1)]
        if a: gl.append([a, b])

EP = [("I", "V", "Under the Lime Tree", "Под липой",
       "Two friends lie under a lime tree by the Moskva in the summer of 1853: Bersenev the scholar and Shubin the sculptor. We meet the Stakhov household at Kuntsevo, a quarrel in the arbour, and Shubin’s night confession that he loves Elena. Bersenev mentions a Bulgarian friend called Insarov.",
       "Летом 1853 года под липой на берегу Москвы-реки лежат два друга: учёный Берсенев и скульптор Шубин. Мы знакомимся с семьёй Стаховых в Кунцеве, видим ссору в беседке и слышим ночное признание Шубина, что он любит Елену. Берсенев упоминает болгарского друга Инсарова."),
      ("VI", "X", "Insarov Comes", "Приходит Инсаров",
       "Elena’s loneliness, Bersenev’s invitation to Insarov to lodge with him, the quarrels at home and the story of Insarov’s family and his single aim, to free Bulgaria, which Bersenev tells her.",
       "Одиночество Елены, приглашение Берсенева Инсарову поселиться у него, домашние ссоры и история семьи Инсарова и его единой цели, освободить Болгарию, которую Берсенев рассказывает Елене."),
      ("XI", "XV", "The Outing to Tsaritsyno", "Поездка в Царицыно",
       "Insarov meets the Stakhovs; Elena’s questions to him, Insarov’s mysterious absence, Elena’s frank talk with Insarov in the garden, and the great outing to Tsaritsyno, where Insarov faces a band of drunken Germans.",
       "Инсаров знакомится со Стаховыми; расспросы Елены, загадочное отсутствие Инсарова, первый откровенный разговор Елены с Инсаровым в саду и большая поездка в Царицыно, где Инсаров встречает толпу пьяных немцев."),
      ("XVI", "XX", "The Diary", "Дневник",
       "Elena’s diary, her certainty that she loves, the meeting in the chapel where she tells Insarov so, and Shubin’s bitter, comic revenge.",
       "Дневник Елены, её уверенность в любви, встреча в часовне, где она говорит об этом Инсарову, и горькая, комическая месть Шубина."),
      ("XXI", "XXV", "The Suitor", "Жених",
       "Kurnatovsky, the correct young official, is brought to the Stakhov house as a suitor. Elena goes to Insarov’s room; he falls gravely ill, and while Bersenev keeps watch at his bed, Elena, who has found him, is forced to go home.",
       "Курнатовского, безупречного молодого чиновника, привозят к Стаховым женихом. Елена приходит в комнату Инсарова; он тяжело заболевает, и пока Берсенев не отходит от его постели, Елену, нашедшую его, заставляют уйти домой."),
      ("XXVI", "XXXI", "The Truth Told", "Признание",
       "Insarov recovers; Elena gives herself to him; the secret reaches her parents, and Nikolai Artemyevich and Anna Vasilyevna must bear the truth.",
       "Инсаров выздоравливает; Елена отдаётся ему; тайна доходит до родителей, и Николаю Артемьевичу и Анне Васильевне приходится принять правду."),
      ("XXXII", "XXXV", "Venice", "Венеция",
       "The departure from Moscow in the snow, the road, Venice in April, the opera, and the last day of Insarov, with Elena’s last letter and the voyage with the coffin; then the fate of all the others.",
       "Отъезд из Москвы в снегу, дорога, Венеция в апреле, опера и последний день Инсарова, последнее письмо Елены и плавание с гробом; затем судьба всех остальных.")]

SUMMARY_EN = "A Russian girl who longs for something great chooses a Bulgarian patriot over a sculptor and a future professor, and follows him to Venice and the war for his country. Turgenev’s 1860 novel of love on the eve of change."
DESC_EN = ("Moscow, summer 1853. Two friends lie in the shade of a lime tree: Bersenev, who studies history and philosophy, and Shubin, who sculpts and jokes. Both are a little in love with Elena Stakhova, "
           "the serious, ardent daughter of a pompous retired Guards lieutenant and a timid, tearful mother, who wants one thing above all: to love someone who will give her life a purpose. Bersenev brings a friend, "
           "Dmitri Insarov, a Bulgarian whose parents were killed by the Turks and who has sworn to free his country. He is plain, stern and entirely sure of what he must do; and Elena, who has been looking for a hero "
           "all her life, finds him. Their love grows against her parents’ plans for a smooth official called Kurnatovsky, against illness and a family storm, to a secret marriage and a journey to Venice, "
           "on the way to Bulgaria and the war that is about to begin. Ivan Turgenev’s fourth novel (1860) is the story of a woman who chose, in the old Russia, to act; its title is its question: what comes after the eve? "
           "In thirty-five chapters, with the English translation made for this edition, a full cast of voices and a picture for every scene.")
DESC_RU = ("Москва, лето 1853 года. В тени липы лежат два друга: Берсенев, который занимается историей и философией, и Шубин, который лепит и шутит. Оба немного влюблены в Елену Стахову, серьёзную, "
           "порывистую дочь важного отставного гвардии поручика и робкой, слезливой матери, которая хочет одного: полюбить того, кто придаст смысл её жизни. Берсенев приводит друга, Дмитрия Инсарова, болгарина, "
           "чьих родителей убили турки и который поклялся освободить свою страну. Он прост, суров и твёрдо знает, что должен делать, а Елена, всю жизнь искавшая героя, находит его. Их любовь растёт наперекор "
           "планам родителей, прочащих ей гладкого чиновника Курнатовского, наперекор болезни и семейной грозе, до тайного брака и поездки в Венецию, по пути в Болгарию, где вот-вот начнётся война. "
           "«Накануне» (1860): история женщины, которая в старой России решилась действовать; название романа есть его вопрос: что наступит после кануна? Тридцать пять глав, английский перевод, "
           "сделанный для этого издания, полный состав голосов и картина к каждой сцене.")

B = {
    "slug": "on-the-eve", "prefix": "On_the_Eve", "lang": "en", "title": "On the Eve", "author": "Ivan Turgenev", "author_ru": "Иван Тургенев", "year": 1860, "title_original": "Накануне",
    "publication_note": "written in 1859 and first published in 1860 in the magazine «Русский вестник»",
    "source_note": SRC_EN, "translated_from": "the Russian original", "parts": K, "names": EN, "art": {k: PART_ART[k] for k in K}, "figures": FIGURES, "scenes": scenes,
    "art_alt": ALT, "focus": FOCUS, "fx": FX, "glossary": gl, "thumb_art": PART_ART["XXXIII"], "thumb_position": "50% 45%", "thumb_sub": "A NOVEL<br>FULL-CAST AUDIOBOOK", "cover_bg": ["#141a28", "#3a3a5a"],
    "summary": SUMMARY_EN, "site_description": DESC_EN,
    "tags": ["Turgenev", "Ivan Turgenev", "On the Eve", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "novel", "public domain", "English audiobook", "Venice", "Bulgaria"],
    "hashtags": "#Turgenev #OnTheEve #audiobook #classicliterature #russianliterature #publicdomain",
    "episodes": [{"title": t, "from_part": a, "to_part": b, "thumb_art": PART_ART[a], "blurb": bl, "title_ru": tr, "blurb_ru": blr} for a, b, t, tr, bl, blr in EP],
    "ru": {"title": "Накануне", "author": "Иван Тургенев", "names": RU,
           "note": "Роман 1860 года. Издание для чтения с оригинальными иллюстрациями.", "source_note": SRC_RU, "contents": "Содержание", "back": "О тексте",
           "small": "Текст находится в общественном достоянии. Названия глав и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
           "description": DESC_RU, "thumb_sub": "РОМАН<br>АУДИОКНИГА ПО РОЛЯМ", "hashtags": "#Тургенев #Накануне #аудиокнига #русскаяклассика #общественноедостояние",
           "tags": ["Тургенев", "Иван Тургенев", "Накануне", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "роман", "слушать книгу"]},
}
used = {s["art"] for s in scenes}
assert used == set(NAMES), used ^ set(NAMES)
assert set(B["art"].values()) <= used and {f["art"] for f in FIGURES} <= used
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures,", len(FIGURES), "figures,", len(gl), "glossary entries")
