#!/usr/bin/env python3
"""Writes book.json for the site and the PDFs from titles.json (chapter titles from tr/*.txt) and art_meta_*.json (the pictures of the episode artists).
Voice scripts, scenes and episodes are NOT part of this step (voicing comes later): art_meta_*.json keeps the video picture series (part + paragraph anchors) for then."""
import glob, json, re
src = json.load(open("source_clean.json", encoding="utf-8"))
K = [x["part"] for x in src]
titles = json.load(open("titles.json", encoding="utf-8"))
meta = {}
for f in sorted(glob.glob("art_meta_*.json")):
    n = int(re.search(r"(\d+)", f).group(1))
    meta.setdefault(n, json.load(open(f, encoding="utf-8")))
items = [it for n in sorted(meta) for it in meta[n]]
names = [it["name"] for it in items]
assert len(names) == len(set(names))
ART, FIGS = {}, []
for it in items:
    if it.get("art_part"):
        ART[it["part"]] = it["name"]
for it in items:
    if it.get("fig") and it["name"] not in ART.values():
        FIGS.append({"part": it["part"], "after": max(1, it["para"] - 1), "art": it["name"], "caption": it["fig"]["caption"], "caption_ru": it["fig"]["caption_ru"]})
assert set(ART) == {"1.I", "2.I", "3.I", "4.I", "5.I"}, ART
used = set(ART.values()) | {f["art"] for f in FIGS}
ALT = {it["name"]: it["alt"][:170] for it in items if it["name"] in used}
FOCUS = {it["name"]: it["focus"] for it in items if it["name"] in used}
FX = {it["name"]: it["fx"] for it in items if it["name"] in used and it.get("fx")}

SRC_EN = ("Russian text from azbyka.ru (the novel as printed in the Sovetskaya Rossiya edition of 1982): all five books, 107 chapters, unabridged; Bunin numbered the chapters but gave them no titles, "
          "so the chapter titles are editorial and were added for this edition. Seven obvious scan errors were corrected (misspelt letters and a stray footnote number in the French passage of Book One, Latin letters in a Ukrainian phrase); "
          "dashes were set as em dashes. The English translation was made for this edition from the Russian, paragraph for paragraph.")
SRC_RU = ("Текст с azbyka.ru (роман по изданию «Советская Россия», 1982): все пять книг, 107 глав, без сокращений; Бунин нумеровал главы, но названий им не давал, "
          "поэтому названия глав редакционные, сделаны для этого издания. Исправлены семь явных ошибок распознавания (опечатки и случайный номер сноски во французском отрывке первой книги, латинские буквы в украинской фразе); "
          "тире приведены к единому виду. Английский перевод сделан для этого издания с русского оригинала, абзац за абзацем.")
G = [
    ["verst, desyatina, pood, arshin", "Russian measures: a verst is about 1.07 km (two thirds of a mile), a desyatina about 1.1 hectares (2.7 acres), a pood about 16 kg (36 lb), an arshin about 71 cm (28 in)."],
    ["estate, manor (usadba)", "the house, outbuildings, garden and land of a landowning family; the Arseniev estates in the book lie in the black-earth country of central Russia."],
    ["tarantass, britzka, troika", "the tarantass is a long, springless, four-wheeled country carriage; a britzka a light half-covered carriage; a troika a team of three horses abreast."],
    ["gymnasium", "the Russian classical secondary school, with Latin and Greek, leading to the university; pupils wore a uniform and boarded with townspeople."],
    ["Church year", "Lent and Passion Week lead to Easter (the Resurrection), the greatest feast; Spirits’ Day is Whit Monday; Yuletide (Svyatki) runs from Christmas to Epiphany, when the waters are blessed."],
    ["Little Russia", "the old name for the Ukrainian lands of the empire (Poltava, Kharkov, Kiev); the Ukrainian songs in the book are heard there."],
    ["Pushkin, Lermontov, Gogol, Nadson", "the poets and prose-writers the young Arseniev reads and recites; Semyon Nadson (1862–1887) was the poet of the 1880s whose melancholy verses a whole generation knew by heart."],
    ["The Lay of Igor’s Campaign", "the medieval Russian epic of a prince’s raid on the steppe and his defeat, which Arseniev loves for its old words and its wide landscapes."],
    ["Zhelyabov, Pobedonostsev, “the First of March”", "Zhelyabov was a leader of the revolutionary People’s Will, hanged in 1881 for the murder of Tsar Alexander II on 1 March; Pobedonostsev was the conservative adviser of the next tsars."],
]
B = {
    "slug": "the-life-of-arseniev", "prefix": "The_Life_of_Arseniev", "lang": "en",
    "title": "The Life of Arseniev", "author": "Ivan Bunin", "author_ru": "Иван Бунин", "year": 1930, "title_original": "Жизнь Арсеньева",
    "publication_note": "written 1927–1939 in exile in France; Books One to Four appeared in the Paris journal «Sovremennye Zapiski» (1927–1929) and as a book in 1930, Book Five («Lika») in 1939; the Nobel Prize awarded to Bunin in 1933 rested largely on this novel",
    "source_note": SRC_EN, "translated_from": "the Russian original",
    "toc_num_mm": 19, "parts": K, "names": {k: titles[k][0] for k in K}, "art": ART, "figures": FIGS, "art_alt": ALT, "focus": FOCUS, "fx": FX, "glossary": G,
    "thumb_art": ART["1.I"], "thumb_position": "50% 60%", "thumb_sub": "A NOVEL<br>IN FIVE BOOKS", "cover_bg": ["#16202e", "#12160f"],
    "summary": "An old man in exile looks back on the Russia of his boyhood and youth: a decaying country estate, the gymnasium of a provincial town, first poems and first loves, and at last Lika. Bunin’s great autobiographical novel in five books, the work on which his Nobel Prize largely rests.",
    "site_description": "“I was born half a century ago, in central Russia, in the country, on my father’s estate.” So begins the story of Alexei Arseniev, told by an old man in exile who remembers the smells, the sounds and the light of a vanished Russia: the manor and the fields around it, the threshing floors and the Easter night, the gymnasium of a provincial town, the death of a sister, the first poems, the journeys by train, a young man’s search for what to do with his life, and the woman he loved. Ivan Bunin wrote the novel in France between 1927 and 1939 and received the Nobel Prize in 1933, in large part for it. Complete in five books and 107 chapters, in a new English translation made for this edition from the Russian original; the Russian text and illustrations alongside.",
    "tags": ["Bunin", "Ivan Bunin", "The Life of Arseniev", "Arsenyev", "Nobel Prize", "Russian literature", "classic literature", "novel", "autobiographical novel", "public domain", "English translation"],
    "hashtags": "#Bunin #classicliterature #russianliterature #publicdomain #novel",
    "ru": {
        "title": "Жизнь Арсеньева", "author": "Иван Бунин", "names": {k: titles[k][1] for k in K},
        "note": "Роман в пяти книгах, 1927–1939. Полный текст для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU, "contents": "Содержание", "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия глав и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "«Я родился полвека тому назад, в средней России, в деревне, в отцовской усадьбе». Так начинается рассказ Алексея Арсеньева, который старик в изгнании ведёт о потерянной России: о барском доме и окрестных полях, о гумне и пасхальной ночи, о гимназии в уездном городе, о смерти сестры, о первых стихах, о железнодорожных дорогах, о поисках места в жизни и о женщине, которую он любил. Бунин писал роман во Франции в 1927–1939 годах, и получил в 1933 году Нобелевскую премию во многом за него. Полностью, пять книг, 107 глав; английский перевод сделан для этого издания.",
        "thumb_sub": "РОМАН<br>В ПЯТИ КНИГАХ", "hashtags": "#Бунин #русскаяклассика #общественноедостояние #роман",
        "tags": ["Бунин", "Иван Бунин", "Жизнь Арсеньева", "Нобелевская премия", "русская классика", "роман", "читать онлайн"],
    },
}
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(K), "parts,", len(ART), "part pictures,", len(FIGS), "figures,", len(used), "pictures used in the PDF;", len(items), "pictures in art_meta")
