#!/usr/bin/env python3
"""Writes book.json from source_clean.json, translation_en.json, alignment.json, review/captions.json and art_meta_w*.json (and the texts below)."""
import json, glob
ru = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
en = json.load(open("translation_en.json", encoding="utf-8")); al = json.load(open("alignment.json"))
caps = json.load(open("review/captions.json", encoding="utf-8"))
parts = list(ru)
names = {k: caps[k]["en"] for k in parts}; names_ru = {k: caps[k]["ru"] for k in parts}
items = []
for f in sorted(glob.glob("art_meta_w*.json")): items += json.load(open(f, encoding="utf-8"))
art, alt, figures = {}, {}, []
def ru_index(ch, e):
    """first Russian paragraph of the group that holds English paragraph e (or the nearest earlier one)"""
    last = 0
    for g in al[ch]:
        if g["ru"]: last = g["ru"][0]
        if e in g["en"]: return g["ru"][0] if g["ru"] else last
    return last
for it in items:
    alt[it["name"]] = it["alt"]
    if it.get("art_part"): art[it["part"]] = it["name"]; continue
    figures.append({"part": it["part"], "after": it["en"], "after_ru": ru_index(it["part"], it["en"]), "art": it["name"], "caption": it["fig"]["caption"], "caption_ru": it["fig"]["caption_ru"]})
for k in art: assert art[k] in alt
VOL = [("1", "Volume I", "Том первый"), ("2", "Volume II", "Том второй"), ("3", "Volume III", "Том третий"), ("4", "Volume IV", "Том четвёртый"), ("5", "Epilogue", "Эпилог")]
PARTS_EN = {"1.1": ("Book One", "1805"), "1.2": ("Book Two", "1805"), "1.3": ("Book Three", "1805"), "2.1": ("Book Four", "1806"), "2.2": ("Book Five", "1806–07"), "2.3": ("Book Six", "1808–10"),
            "2.4": ("Book Seven", "1810–11"), "2.5": ("Book Eight", "1811–12"), "3.1": ("Book Nine", "1812"), "3.2": ("Book Ten", "1812"), "3.3": ("Book Eleven", "1812"),
            "4.1": ("Book Twelve", "1812"), "4.2": ("Book Thirteen", "1812"), "4.3": ("Book Fourteen", "1812"), "4.4": ("Book Fifteen", "1812–13"),
            "5.1": ("First Epilogue", "1813–20"), "5.2": ("Second Epilogue", "")}
PARTS_RU = {"1.1": "Часть первая", "1.2": "Часть вторая", "1.3": "Часть третья", "2.1": "Часть первая", "2.2": "Часть вторая", "2.3": "Часть третья", "2.4": "Часть четвёртая", "2.5": "Часть пятая",
            "3.1": "Часть первая", "3.2": "Часть вторая", "3.3": "Часть третья", "4.1": "Часть первая", "4.2": "Часть вторая", "4.3": "Часть третья", "4.4": "Часть четвёртая", "5.1": "Часть первая", "5.2": "Часть вторая"}
volumes = [{"volume": v, "title": t, "title_ru": tr, "parts": [{"key": p, "first_chapter": p + ".I", "title": ("%s, %s" % PARTS_EN[p] if PARTS_EN[p][1] else PARTS_EN[p][0]) if p != "5.1" else "First Epilogue, 1813–20",
            "title_ru": PARTS_RU[p] + {"1.1": ", 1805", "1.2": ", 1805", "1.3": ", 1805", "2.1": ", 1806", "2.2": ", 1806–07", "2.3": ", 1808–10", "2.4": ", 1810–11", "2.5": ", 1811–12", "3.1": ", 1812", "3.2": ", 1812", "3.3": ", 1812", "4.1": ", 1812", "4.2": ", 1812", "4.3": ", 1812", "4.4": ", 1812–13", "5.1": ", 1813–20", "5.2": ""}[p]} for p in PARTS_EN if p.startswith(v + ".")]} for v, t, tr in VOL]
volumes[4]["parts"][0]["title"] = "First Epilogue, 1813–20"; volumes[4]["parts"][1]["title"] = "Second Epilogue"
volumes[4]["parts"][0]["title_ru"] = "Первая часть эпилога, 1813–1820"; volumes[4]["parts"][1]["title_ru"] = "Вторая часть эпилога"
nw = lambda d: sum(len(" ".join(v).split()) for v in d.values())
book = {
  "no_booklet": True,  # ~1,000 sheets per booklet cannot be bound
    "slug": "war-and-peace", "prefix": "War_and_Peace", "lang": "en", "title": "War and Peace", "subtitle": "", "author": "Leo Tolstoy", "author_ru": "Лев Толстой", "year": 1869,
  "title_original": "Война и мир", "publication_note": "written 1863–1869; first published in instalments in «The Russian Messenger» (Русский вестник) 1865–1867 as «1805» and as a book in 1868–1869 (six volumes), revised by the author in 1873 and 1886",
  "source_note": "Russian text from ru.wikisource.org (Л. Н. Толстой, Полное собрание сочинений в 90 томах, тт. 9–12, Москва 1937, with the epilogue), compared against the same edition on az.lib.ru; 361 chapters in four volumes and the epilogue; Tolstoy’s French is kept as printed, with the translations of his own footnotes in square brackets after each phrase; obvious scan errors corrected (about 270 small fixes, listed in the edition’s notes). English text: «War and Peace», translated by Louise and Aylmer Maude (1922–23 edition), Project Gutenberg ebook #2600, with obvious scan errors corrected; public domain. Chapter captions are the edition’s own (Tolstoy did not title his chapters).",
  "translated_from": "the Russian original (existing English translation by Louise and Aylmer Maude, Project Gutenberg #2600)",
  "translation_credit": {"translator": "Louise Maude and Aylmer Maude", "year": "1922–1923 (the Oxford ‘World’s Classics’ edition; the Maudes’ translation was first published 1922–1923 and, per Project Gutenberg, rests on that text)", "work": "War and Peace", "publisher": "Oxford University Press / Humphrey Milford, London (World’s Classics); Project Gutenberg text prepared from it", "source": "Project Gutenberg ebook #2600 (title ‘War and Peace’, translator: Aylmer Maude, Louise Maude; release date April 1, 2001, last updated June 14, 2022)", "gutenberg_id": 2600, "url": "https://www.gutenberg.org/ebooks/2600", "status": "public domain in the United States (published 1922–1923, before 1929; Project Gutenberg distributes it as public domain; both translators died in the 1930s, so it is also free in life+70 countries)", "edits": "typography only: line breaks joined, italics marks dropped, footnotes of the translators put in square brackets where their asterisk stood, chapters re-cut to the Russian chapter division (the Maudes have 365 chapters, the Russian text 361: in Book One and Book Five the division differs), obvious scan errors corrected (about 75), the translators’ spelling and accents on names kept", "unverified": "the exact year of each printing of the Maude text on Gutenberg is not given in the file itself; 1922–1923 comes from the standard bibliography of the Maude translation, not from the Gutenberg file"},
  "text_note": "The English text is the Louise and Aylmer Maude translation (1922–23, public domain; Project Gutenberg #2600). Obvious scan errors were corrected. The Maudes translate most of Tolstoy’s French into English (the Russian prints French with footnote translations); they sometimes condense or alter a phrase: about thirty omissions and fifty mistranslations or changed details were listed by the second readers, the English is otherwise complete. Chapters are numbered by the Russian division (361 chapters; the Maudes divide Book One and Book Five differently).",
  "parts": parts, "names": names, "art": art, "art_alt": alt, "figures": figures, "volumes": volumes, "toc_num_mm": 19,
  "glossary": [
    ["Names, patronymics", "A Russian is addressed by first name and patronymic: Prince Andrew Nikoláevich Bolkónski is Andrew, son of Nicholas; Natásha is the pet form of Natália, Nikólenka of Nikoláy. The Maudes’ spellings and stress accents are kept."],
    ["Pierre Bezúkhov", "Count Peter (Pierre) Kirílovich Bezúkhov, the large, awkward, kind illegitimate son who inherits a vast fortune; the novel’s seeker after meaning."],
    ["Prince Andrew Bolkónski", "Prince Andréy Nikoláevich Bolkónsky, proud, intelligent, disillusioned; Pierre’s friend, Natásha’s fiancé, Márya’s brother."],
    ["Natásha Rostóva", "Natália Ilyínichna Rostóva, the youngest Rostóv daughter, lively, musical, the heart of the novel."],
    ["The Rostóvs", "Count Ilyá Andréevich, Countess Natália, Véra, Nikoláy (Nicholas), Natásha, Pétya; Sónya, their poor cousin; Borís Drubetskóy, a family friend."],
    ["The Bolkónskis", "Old Prince Nikoláy Andréevich Bolkónsky at Bald Hills (Lysye Gory), his son Andrew and his daughter Princess Márya; Andrew’s wife Líza."],
    ["The Kurágins", "Prince Vasíli and his children Hélène (Hélène Bezúkhova), Anatole and Ippolít."],
    ["Kutúzov and Napoleon", "Prince Mikhaíl Ilariónovich Kutúzov, the Russian commander-in-chief in 1805 and 1812, and Napoleon Bonaparte: the novel’s historical poles, argued over in Tolstoy’s essays."],
    ["Platón Karatáev", "The round, kindly peasant-soldier whom Pierre meets in captivity."],
    ["Denísov, Dólokhov, Tushín", "Vasíli Dmítrievich Denísov, Nikoláy’s hussar friend (he cannot say r); Fyódor Dólokhov, reckless duellist; Captain Tushín, the modest artillery officer of Schöngrabern."],
    ["Book, part, chapter", "The Russian text is in four volumes of three to five parts, plus a two-part epilogue; the Maudes call the parts ‘Books’ (Book One to Book Fifteen). Each chapter is numbered as volume.part.chapter (1.1.I is Volume I, Part 1, Chapter I)."],
    ["French in the text", "Russian aristocrats spoke French; Tolstoy prints it as spoken. The Maudes give the English; the Russian edition gives French with Tolstoy’s footnote translation in brackets."],
    ["Tolstoy’s essays", "From Book Ten on, and above all in the Second Epilogue, Tolstoy interrupts the story with chapters of historical argument (free will and necessity, the great-man theory of history). They are part of the book and are kept."],
    ["Ranks, forms, money", "Count, prince, ‘Your Excellency’, ‘Your Serene Highness’; verst (about 1.07 km), arshin (71 cm), rouble, kopek; kvas, borsch, kasha."]],
  "thumb_art": "w01_soiree", "thumb_position": "50% 50%", "thumb_sub": "A NOVEL", "cover_bg": ["#2a3149", "#232229"],
  "summary": "Russia, 1805–1820: the Rostóv, Bolkónski and Bezúkhov families live through the wars with Napoleon, from Austerlitz to Borodino and the burning of Moscow. Tolstoy’s vast novel of family, love, war and history, with Pierre, Andrew and Natásha at its heart.",
  "site_description": "Petersburg, July 1805: at Anna Pávlovna Schérer’s soirée the talk is of Napoleon, and the lives of three young people begin to turn: Pierre Bezúkhov, the awkward illegitimate son of a dying count; Prince Andrew Bolkónski, bored with society and about to go to war; and Natásha Rostóva, a girl of thirteen in a warm, noisy Moscow family. Over fifteen years Tolstoy follows them and their families through the campaign of Austerlitz, peace and love, a ball and a betrayal, the invasion of 1812, Borodino, the burning of Moscow, the French retreat and the years after, and he argues, chapter by chapter, about what moves history. About 560,000 words in 361 chapters, in the Maude translation and in the Russian original, with illustrations.",
  "tags": ["Tolstoy", "Leo Tolstoy", "War and Peace", "Война и мир", "Natasha Rostova", "Pierre Bezukhov", "Prince Andrei", "Napoleon", "Russian literature", "classic literature", "19th century novel", "historical novel", "public domain", "Maude translation"],
  "hashtags": "#Tolstoy #WarAndPeace #classicliterature #russianliterature #publicdomain",
  "ru": {"title": "Война и мир", "author": "Лев Толстой", "names": names_ru, "contents": "Содержание", "back": "О тексте",
         "note": "Роман в четырёх томах и эпилоге, 1865–1869. Полный текст, 361 глава. Издание для чтения с иллюстрациями; названия глав придуманы для этого издания (у Толстого глав без названий).",
         "source_note": "Текст с ru.wikisource.org (Л. Н. Толстой, Полное собрание сочинений в 90 томах, тт. 9–12, М., 1937, с эпилогом), сверен с тем же изданием на az.lib.ru: исправлены явные ошибки распознавания (около 270 мелких исправлений), сняты знаки ударения, французский текст оставлен как напечатан, а переводы толстовских сносок даны в квадратных скобках сразу после фразы. Подписи к главам принадлежат этому изданию. Английский перевод издания: Луиза и Эйлмер Мод (1922–1923), Project Gutenberg №2600.",
         "small": "Текст романа находится в общественном достоянии. Иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
         "description": "Петербург, июль 1805 года: на вечере у Анны Павловны Шерер говорят о Наполеоне, и в это время начинаются судьбы троих молодых людей: Пьера Безухова, неуклюжего незаконного сына умирающего графа; князя Андрея Болконского, скучающего в свете и готового идти на войну; и тринадцатилетней Наташи Ростовой в шумной, тёплой московской семье. На протяжении пятнадцати лет Толстой ведёт их и их семьи через Аустерлиц, мир и любовь, бал и измену, нашествие 1812 года, Бородино, пожар Москвы, отступление французов и годы после, и в промежутках спорит о том, что движет историей. Около полумиллиона слов, 361 глава.",
         "thumb_sub": "РОМАН", "hashtags": "#Толстой #ВойнаИМир #русскаяклассика #общественноедостояние", "tags": ["Толстой", "Лев Толстой", "Война и мир", "Наташа Ростова", "Пьер Безухов", "князь Андрей", "Наполеон", "русская классика", "читать онлайн", "общественное достояние"],
         "volumes_note": "Том первый (части 1–3), том второй (1–5), том третий (1–3), том четвёртый (1–4), эпилог (1–2)."},
  "no_booklet": False,
}
json.dump(book, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(parts), "chapters;", len(art), "openers;", len(figures), "figures;", nw(ru), "RU words;", nw(en), "EN words")
