#!/usr/bin/env python3
"""Writes book.json for the site and the PDFs (reading edition: no voice scripts, scenes or episodes; art_meta_s*.json keeps the whole picture series with part + paragraph anchors).
Goncharov numbers parts and chapters only: the headings are 'Part One · Chapter I' (no editorial chapter titles)."""
import glob, json
src = json.load(open("source_clean.json", encoding="utf-8"))
K = [x["part"] for x in src]
EN_P = {"1": "Part One", "2": "Part Two", "3": "Part Three", "4": "Part Four"}
RU_P = {"1": "Часть первая", "2": "Часть вторая", "3": "Часть третья", "4": "Часть четвёртая"}
NAMES = {k: f"{EN_P[k[0]]} · Chapter {k.split('.')[1]}" for k in K}
NAMES_RU = {k: f"{RU_P[k[0]]} · Глава {k.split('.')[1]}" for k in K}
items = [it for f in sorted(glob.glob("art_meta_s*.json")) for it in json.load(open(f, encoding="utf-8"))]
names = [it["name"] for it in items]; assert len(names) == len(set(names))
ART = {it["part"]: it["name"] for it in items if it.get("art_part")}
assert set(ART) == {"1.I", "2.I", "3.I", "4.I"}, ART
FIGS = [{"part": it["part"], "after": max(1, it["para"] - 1), "art": it["name"], "caption": it["fig"]["caption"], "caption_ru": it["fig"]["caption_ru"]}
        for it in items if it.get("fig") and not it.get("art_part")]
used = set(ART.values()) | {f["art"] for f in FIGS}
ALT = {it["name"]: it["alt"][:170] for it in items if it["name"] in used}
FOCUS = {it["name"]: it["focus"] for it in items if it["name"] in used}
FX = {it["name"]: it["fx"] for it in items if it["name"] in used and it.get("fx")}
SRC_EN = ("Russian text from ru.wikisource.org («Обломов», the text of the Peskin public library), checked against the copy on az.lib.ru (the two come from the same base text; the 85 places where they differ are spelling variants "
          "such as чорт/черт and slips of the az.lib.ru scan, and 5 obvious scan errors of the Wikisource text were corrected): all four parts, 46 chapters, unabridged; only markup and the editors’ footnotes (Russian renderings of foreign phrases) were left out. "
          "Goncharov numbered parts and chapters but gave them no titles, so none are added. "
          "The English translation was made with AI (Claude) from this Russian text for this edition, paragraph for paragraph; no published translation was used. It has not been revised by a human translator.")
SRC_RU = ("Текст с ru.wikisource.org («Обломов», по тексту Публичной электронной библиотеки Е. Пескина), сверен с копией на az.lib.ru (обе восходят к одному тексту; расхождения в 85 местах — орфографические варианты вроде чорт/черт и ошибки сканирования az.lib.ru; "
          "исправлены 5 явных ошибок текста Википедии): четыре части, 46 глав, без сокращений; убраны только разметка и примечания издателей (переводы иностранных фраз). Автор нумеровал части и главы, но названий им не давал, поэтому названий здесь нет. "
          "Английский перевод сделан для этого издания с помощью ИИ (Claude) с этого русского текста, абзац за абзацем; опубликованные переводы не использовались. Человеком-переводчиком он не редактировался.")
G = [
    ["Names and patronymics", "Russians address one another by first name and patronymic (Ilya Ilyich, Andrei Ivanych, Olga Sergeyevna) and use diminutives among intimates (Ilyusha, Olenka, Andryusha)."],
    ["Oblomovism (“oblomovshchina”)", "the word coined for Oblomov’s inertia, the drowsy dependence on others that grew in him in the half-dead country life of Oblomovka; Stolz and Olga both name it, and the novel gave the language the noun."],
    ["barin", "“master”, the polite word for a landowner and gentleman, which Zakhar uses of Oblomov; the serfs call a landowner’s family “barin” and “barynya”."],
    ["The Vyborg Side", "an outlying district across the Neva, with wooden houses, vegetable gardens and kitchens; Oblomov finally settles at Agafya Pshenitsyna’s house there."],
    ["Zakhar and the serf household", "Zakhar was born a serf of the Oblomov family and came with Ilya to Petersburg; the household of an old landowner kept such valets, cooks and coachmen as a matter of course."],
    ["Ranks and titles", "Oblomov is a “collegiate secretary”, a modest civil-service rank of the Table of Ranks; “general” and “councillor” in the novel mean civil ranks, not military. A landowner’s wealth was counted in “souls” (serfs) and in roubles of the yearly rent (obrok)."],
    ["rouble, kopeck, verst, sazhen", "the rouble (100 kopecks) was the Russian money; a verst is about 1.07 km (two thirds of an English mile); a sazhen is seven feet."],
    ["dacha", "a country house taken for the summer; Olga and her aunt spend the summer at one in the pine and birch woods outside Petersburg, where Oblomov visits them."],
    ["“Casta diva”", "the aria from Bellini’s opera Norma that Olga sings to Oblomov; its first words (“chaste goddess”) stay in Italian in the Russian."],
    ["floating bridges of the Neva", "in the 1850s the bridges over the Neva were pontoon bridges, taken up for the autumn ice and replaced in winter; when the bridges are down or not yet laid, Oblomov cannot cross to Olga, which is one of his excuses."],
    ["kvass", "a mildly fermented bread drink, the everyday soft drink of Russia."],
]
B = {
    "slug": "oblomov", "prefix": "Oblomov", "lang": "en",
    "title": "Oblomov", "author": "Ivan Goncharov", "author_ru": "Иван Гончаров", "year": 1859, "title_original": "Обломов",
    "publication_note": "first published in «Отечественные записки» (Notes of the Fatherland), January to April 1859; the chapter «Oblomov’s Dream» had been printed separately in 1849",
    "source_note": SRC_EN, "translated_from": "the Russian original",
    "text_note": "The English text was translated with AI (Claude) from the Russian for this edition. It is complete, paragraph for paragraph, and has not been revised by a human translator.",
    "toc_num_mm": 14, "parts": K, "names": NAMES, "art": ART, "figures": FIGS, "art_alt": ALT, "focus": FOCUS, "fx": FX, "glossary": G,
    "thumb_art": ART["1.I"], "thumb_position": "50% 60%", "thumb_sub": "A NOVEL<br>IN FOUR PARTS", "cover_bg": ["#2a1e24", "#1a1216"],
    "summary": "Ilya Ilyich Oblomov, a gentle, good-hearted landowner, cannot get up from his sofa in Petersburg. His friend Stolz drags him into society and into love with Olga, and still the day-to-day tasks, the dust and the debts win. Goncharov’s novel of inertia, friendship and love gave the Russian language the word “Oblomovshchina”.",
    "site_description": "Ilya Ilyich Oblomov lies in bed one morning in a flat in Gorokhovaya Street, and he is lying there still, a little over thirty, kind, dreamy and quite unable to start the day, answer his steward’s letter or move house, while his old valet Zakhar grumbles, the visitors come and go, and the dream of Oblomovka, the sleepy country estate of his childhood, comes back to him. His boyhood friend, the energetic half-German Stolz, tries to wake him; Olga Ilyinskaya, young and clear-eyed, nearly does. In the end the quiet house on the Vyborg Side and the plump, loving Agafya Pshenitsyna win him back. Goncharov wrote the novel over ten years (1847–1858) and it appeared in 1859; “Oblomovshchina” became the Russian word for his condition. Complete in four parts and 46 chapters without cuts, in an AI translation made from the Russian for this edition, with illustrations.",
    "tags": ["Goncharov", "Ivan Goncharov", "Oblomov", "Oblomovshchina", "Stolz", "Olga Ilyinskaya", "Russian literature", "classic literature", "novel", "Saint Petersburg", "public domain", "English translation"],
    "hashtags": "#Goncharov #Oblomov #classicliterature #russianliterature #publicdomain #novel",
    "ru": {
        "title": "Обломов", "author": "Иван Гончаров", "names": NAMES_RU,
        "note": "Роман в четырёх частях, 1859. Полный русский текст для чтения с английским переводом, сделанным с помощью ИИ, и оригинальными иллюстрациями.",
        "source_note": SRC_RU, "contents": "Содержание", "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Иллюстрации к «Сну Обломова» взяты из издания «Сон Обломова» этой же библиотеки, остальные сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "«В Гороховой улице, в одном из больших домов, народонаселения которого стало бы на целый уездный город, лежал утром в постели, на своей квартире, Илья Ильич Обломов». Ему немного за тридцать, он добр, мечтателен и никак не может начать день, ответить на письмо старосты или переехать на другую квартиру; ворчит старый слуга Захар, приходят и уходят гости, а во сне возвращается Обломовка, сонная деревня его детства. Друг детства, деятельный Штольц, пытается разбудить его; Ольга Ильинская, молодая и ясная, почти будит. В конце концов тихий дом на Выборгской стороне и добрая, хлопотливая Агафья Пшеницына возвращают его покою. Роман писался десять лет (1847–1858) и вышел в 1859 году; «обломовщина» стала русским словом для его состояния. Полностью, четыре части, 46 глав; полный английский перевод, сделанный с помощью ИИ, рядом с русским текстом.",
        "thumb_sub": "РОМАН<br>В ЧЕТЫРЁХ ЧАСТЯХ", "hashtags": "#Гончаров #Обломов #русскаяклассика #общественноедостояние #роман",
        "tags": ["Гончаров", "Иван Гончаров", "Обломов", "обломовщина", "Штольц", "Ольга Ильинская", "русская классика", "роман", "читать онлайн", "Петербург"],
    },
}
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(K), "chapters,", len(ART), "part pictures,", len(FIGS), "figures,", len(used), "pictures in the PDF;", len(items), "pictures in art_meta")
