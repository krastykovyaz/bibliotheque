#!/usr/bin/env python3
"""Writes book.json for The Precipice (reading edition: no voice scripts yet). Pictures from art_meta_s01..s08.json."""
import json, glob
ru = json.load(open("source_clean.json", encoding="utf-8")); PARTS = [x["part"] for x in ru]
ORD = {1: "One", 2: "Two", 3: "Three", 4: "Four", 5: "Five"}; ORD_RU = {1: "первая", 2: "вторая", 3: "третья", 4: "четвёртая", 5: "пятая"}
names = {p: f"Part {ORD[int(p.split('.')[0])]} · Chapter {p.split('.')[1]}" for p in PARTS}
names_ru = {p: f"Часть {ORD_RU[int(p.split('.')[0])]} · Глава {p.split('.')[1]}" for p in PARTS}
M = []
for f in sorted(glob.glob("art_meta_s*.json")): M += json.load(open(f, encoding="utf-8"))
ART, ALT, FIGS = {}, {}, []
for m in M:
    ALT[m["name"]] = m["alt"]
    if m.get("art_part"): ART[m["part"]] = m["name"]
    else: FIGS.append({"part": m["part"], "after": m["para"], "art": m["name"], "caption": m["fig"]["caption"], "caption_ru": m["fig"]["caption_ru"]})
ALT["cover"] = "Cover: dusk over the Volga, a wooded cliff edge with pines and a small arbour, two tiny figures at the edge; title The Precipice by Ivan Goncharov."
ALT["cover_ru"] = "Cover: dusk over the Volga, a wooded cliff edge with pines and a small arbour, two tiny figures at the edge; Russian title Obryv by Ivan Goncharov."
GLOSS = [
 ["Names", "A Russian has a first name, a patronymic from the father’s name and a surname: Boris Pavlovich Raisky is Boris, son of Pavel. Intimates use diminutives: Borya, Borushka and Borenka are Boris; Verochka and Veroshka are Vera; Marfenka is Marfa Vasilyevna; Ulinka is Ulyana."],
 ["Grandmother (babushka)", "Tatyana Markovna Berezhkova is Raisky’s elderly relative, who has brought up the two girls, Vera and Marfenka; everyone, Raisky included, calls her Grandmother (babushka) as the head of the family and of the estate Malinovka."],
 ["Precipice (obryv)", "The steep wooded ravine at the end of the Malinovka garden, above the Volga, with the old arbour at its edge. It is the place of the story’s secret meetings and its crisis, and the title’s image of passion and fall."],
 ["Malinovka", "The Berezhkov family estate on a hill above the Volga, with the old manor, the “old house” where Vera lives, the garden and the orchards; the name comes from malina, the raspberry."],
 ["Serfs and servants", "The story is set just before the emancipation of 1861. Yakov, Savely, Marina, Egorka and the other house-serfs belong to the household; Tatyana Markovna keeps the keys and the accounts herself."],
 ["Tchinovnik", "A civil servant with a rank in the official ladder of fourteen classes; Ayanov and the Governor’s circle in the novel are such people, and Nil Andreyich Tychkov is a retired official."],
 ["The “new people”", "Mark Volokhov, an exiled student with advanced ideas, talks of “the new life” and the new learning; Goncharov uses him to test the old ways of Malinovka, and Raisky’s art, against the ideas of the 1860s."],
 ["Verst, desyatina, pood", "A verst is about two thirds of a mile; a desyatina is 2.7 acres; a pood is 36 English pounds."],
 ["Rouble, kopeck", "100 kopecks make a rouble."],
 ["Samovar, kvass, kissel", "The samovar is the Russian tea-urn; kvass a lightly fermented bread drink; kissel a thick fruit jelly drink."],
 ["The translation", "The English text was translated with AI (Claude) from the Russian for this edition, paragraph for paragraph; it has not been revised by a human translator. French phrases of the characters are left in French as in the original."]]
B = {
 "slug": "the-precipice", "prefix": "The_Precipice", "lang": "en", "title": "The Precipice", "author": "Ivan Goncharov", "author_ru": "Иван Гончаров", "year": 1869, "title_original": "Обрыв",
 "publication_note": "First published in the journal Vestnik Evropy (The Messenger of Europe), 1869; first book edition the same year",
 "source_note": ("Russian text from ru.wikisource.org («Обрыв», Part I–V, 102 chapters), checked word by word against the copy on az.lib.ru (the two come from the same base text; where they differ the Wikisource reading was kept, and 84 obvious scan or typing errors of the Wikisource text were corrected: source_fixes.json; "
                 "az.lib.ru itself lacks one chapter heading and has wrong chapter numbers in Parts II and III). Unabridged; only markup and the editors’ footnotes and bracketed translations of foreign phrases were left out; a hyphen used as a dash in some chapters is set as an em dash; Goncharov gave the chapters no titles, so none are added. "
                 "The English translation was made with AI (Claude) from this Russian text for this edition, paragraph for paragraph; no published translation was used as the text. It has not been revised by a human translator."),
 "translated_from": "the Russian original",
 "text_note": "The English text was translated with AI (Claude) from the Russian for this edition. It is complete, paragraph for paragraph, and has not been revised by a human translator.",
 "toc_num_mm": 16, "parts": PARTS, "names": names, "art": ART, "art_alt": ALT, "figures": FIGS, "glossary": GLOSS,
 "thumb_art": "s01_petersburg_flat", "thumb_position": "50% 50%", "thumb_sub": "A NOVEL<br>IN FIVE PARTS", "cover_bg": ["#1a1f3a", "#6a4a52"],
 "summary": "Boris Raisky, a dilettante artist of thirty-five, leaves Petersburg for his grandmother’s estate on the Volga and finds two cousins, a strict old house and a wooded cliff at the end of the garden: the Precipice. Goncharov’s last novel of passion, old ways and the new ideas of the 1860s.",
 "site_description": ("Boris Pavlovich Raisky, a talented, restless dilettante, tires of Petersburg society and its cold beauties and goes to Malinovka, the estate on the Volga where his strict, loving grandmother Tatyana Markovna lives with the two girls she has raised: the sunny, rosy Marfenka and the dark, silent, mysterious Vera. "
   "He tries to wake feeling in each of them, to paint them, to write them into a novel, and ends up in a passion of his own. Around them move the shy teacher Kozlov and his careless wife, the exiled student Mark Volokhov with his “new life”, the quiet forester Tushin, the ageing coquette Polina Karpovna and a whole provincial town. "
   "At the end of the garden the cliff falls steeply to the Volga: the Precipice, where Vera’s secret and the novel’s crisis meet. This is Goncharov’s last novel (1869), the third of his trilogy with A Common Story and Oblomov. "
   "The edition has the complete Russian text in five parts and 102 chapters, an English translation made with AI (Claude) from the Russian for this edition (about 306,000 words; not revised by a human translator), and 70 original illustrations; the Russian edition has the original text alone."),
 "tags": ["Goncharov", "Ivan Goncharov", "The Precipice", "Obryv", "Raisky", "Russian literature", "classic literature", "19th century novel", "Volga", "public domain", "reading edition", "English translation"],
 "hashtags": "#Goncharov #ThePrecipice #classicliterature #russianliterature #publicdomain #novel",
 "ru": {"title": "Обрыв", "author": "Иван Гончаров", "names": names_ru,
   "note": "Роман в пяти частях, 1869. Полный русский текст (102 главы) для чтения, с английским переводом, сделанным с помощью ИИ, и оригинальными иллюстрациями. Автор глав не называл, названий здесь нет.",
   "source_note": ("Текст с ru.wikisource.org («Обрыв», части I–V, 102 главы), сверен слово в слово с копией на az.lib.ru (обе восходят к одному тексту; при расхождениях принято чтение Викитеки, исправлено 84 явных ошибки сканирования или набора Викитеки: source_fixes.json; "
                   "в самом az.lib.ru пропущен один заголовок главы и неверно пронумерованы главы частей II и III). Без сокращений; убраны только разметка, примечания издателей и вставленные в скобках переводы иностранных фраз; дефис, поставленный вместо тире в некоторых главах, набран тире. "
                   "Английский перевод издания сделан с помощью ИИ (Claude) с этого русского текста, абзац за абзацем; опубликованный перевод в качестве текста не использовался. Человеком-переводчиком он не редактировался."),
   "contents": "Содержание", "back": "О тексте", "small": "Текст романа находится в общественном достоянии. Иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
   "description": ("Борис Павлович Райский, талантливый, беспокойный дилетант, устаёт от петербургского света и его холодных красавиц и едет в Малиновку, волжское имение, где живёт его строгая и любящая бабушка Татьяна Марковна с двумя внучками: солнечной румяной Марфенькой и тёмной, молчаливой, загадочной Верой. "
     "Он пытается разбудить чувство в обеих, писать их портреты, вплести их в роман и в конце концов сам попадает во власть страсти. Вокруг них — застенчивый учитель Козлов и его беспечная жена, ссыльный студент Марк Волохов с «новой жизнью», молчаливый лесничий Тушин, стареющая кокетка Полина Карповна и целый губернский город. "
     "В конце сада крутой склон падает к Волге: Обрыв, где сходятся тайна Веры и развязка романа. Это последний роман Гончарова (1869), третий в трилогии с «Обыкновенной историей» и «Обломовым». "
     "В издании полный русский текст в пяти частях и 102 главах, английский перевод, сделанный с помощью ИИ (Claude) для этого издания и не редактированный человеком, и 70 оригинальных иллюстраций."),
   "thumb_sub": "РОМАН<br>В ПЯТИ ЧАСТЯХ", "hashtags": "#Гончаров #Обрыв #русскаяклассика #общественноедостояние #роман",
   "tags": ["Гончаров", "Иван Гончаров", "Обрыв", "Райский", "русская классика", "роман", "Волга", "читать онлайн"]},
}
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(PARTS), "parts,", len(FIGS), "figures,", len(ART), "part openers")
