#!/usr/bin/env python3
"""Writes book.json for the site and the PDFs (reading edition: no voice scripts, scenes or episodes; art_meta_k*.json keeps the whole picture series with chapter + paragraph anchors).
Keys: 0.I = the author's foreword, "<book>.<chapter>" (books 1-12), E.I-E.III = the Epilogue. Dostoevsky titles every chapter and every book; headings carry the chapter titles (EN: Garnett's, RU: the author's),
the first chapter of each book also names the book."""
import glob, json
src = json.load(open("source_clean.json", encoding="utf-8"))
K = [x["part"] for x in src]
ru = {x["part"]: x["paragraphs"] for x in src}
al = json.load(open("alignment.json", encoding="utf-8"))["chapters"]
ENT = json.load(open("raw/en_titles.json", encoding="utf-8")); RUT = json.load(open("raw/titles_ru.json", encoding="utf-8"))
RB = {"1": "I", "2": "II", "3": "III", "4": "IV", "5": "V", "6": "VI", "7": "VII", "8": "VIII", "9": "IX", "10": "X", "11": "XI", "12": "XII"}
RBR = {"1": "первая", "2": "вторая", "3": "третья", "4": "четвёртая", "5": "пятая", "6": "шестая", "7": "седьмая", "8": "восьмая", "9": "девятая", "10": "десятая", "11": "одиннадцатая", "12": "двенадцатая"}
def tc(s):   # Garnett's titles come in title case ("He Gets Rid Of His Eldest Son"): lower the small words
    small = {"A", "An", "The", "Of", "Of", "And", "To", "In", "On", "At", "By", "For", "With", "From", "Is", "Or", "As", "Over", "Into", "His", "Her"}
    w = s.split(); out = []
    for i, x in enumerate(w):
        out.append(x.lower() if i > 0 and x in small and not out[-1].endswith((":", ".", "?", "!")) else x)
    return " ".join(out)
EN_BOOK = {b: tc(t) for b, t in ENT["books"].items()}
EN_BOOK["5"] = "Pro and Contra"
RU_BOOK = {b: t.split(". ", 1)[1] for b, t in RUT["books"].items() if b.isdigit()}
NAMES, NAMES_RU = {}, {}
# headings must fit the contents page, so a few long chapter titles are shortened (the full titles: raw/en_titles.json, raw/titles_ru.json)
SHORT_EN = {"3.III": "Confession of a Passionate Heart: Verse", "3.IV": "Confession of a Passionate Heart: Anecdote", "3.V": "Confession of a Passionate Heart: “Heels Up”",
            "5.VII": "“Worth Speaking to a Clever Man”", "6.II": "The Life of the Elder Zossima", "6.III": "Zossima’s Conversations and Exhortations",
            "12.VI": "The Prosecutor’s Speech: Characters", "12.IX": "The Galloping Troika", "12.X": "The Speech for the Defense"}
SHORT_RU = {"6.II": "Из жития старца Зосимы", "9.III": "Хождение души по мытарствам: первое", "12.IX": "Психология на всех парах. Скачущая тройка"}
for k in K:
    b, c = k.split(".")
    en, rt = tc(ENT["chapters"][k]), RUT["chapters"][k]
    if k == "6.II": en = "The Life of the Elder Zossima, Taken from His Own Words"
    if k == "6.III": en = "Conversations and Exhortations of Father Zossima"
    if k == "0.I": en, rt = "From the Author", "От автора"
    NAMES[k], NAMES_RU[k] = SHORT_EN.get(k, en), SHORT_RU.get(k, rt)

items = [it for f in sorted(glob.glob("art_meta_k*.json")) for it in json.load(open(f, encoding="utf-8"))]
names = [it["name"] for it in items]; assert len(names) == len(set(names))
order = {k: i for i, k in enumerate(K)}
items.sort(key=lambda it: (order[it["part"]], it["para"]))
ART = {it["part"]: it["name"] for it in items if it.get("art_part")}
assert set(ART) == {f"{b}.I" for b in RB} | {"E.I"}, sorted(ART)
def nbody(ps): return sum(1 for p in ps if not p.startswith("§ "))
FIGS = [{"part": it["part"], "after": max(1, it["para"] - 1), "art": it["name"], "caption": it["fig"]["caption"], "caption_ru": it["fig"]["caption_ru"]}
        for it in items if it.get("fig") and not it.get("art_part")]
used = set(ART.values()) | {f["art"] for f in FIGS}
ALT = {it["name"]: it["alt"][:170] for it in items if it["name"] in used}
for k, n in ART.items():
    b = k.split(".")[0]
    ALT[n] = ((f"Book {RB[b]}, {EN_BOOK[b]}. " if b != "E" else "Epilogue. ") + ALT[n])[:200]
FOCUS = {it["name"]: it["focus"] for it in items if it["name"] in used}
FX = {it["name"]: it["fx"] for it in items if it["name"] in used and it.get("fx")}
SRC_EN = ("Russian text from ru.wikisource.org («Братья Карамазовы», the text of Dostoevsky’s Complete Works in 30 volumes), compared with az.lib.ru: the author’s foreword, four parts in twelve books, and the epilogue, 96 chapters, unabridged; "
          "only markup and footnotes were left out, the wiki’s own marks of edition misprints were resolved and obvious scan errors were corrected (see source_fixes.json). "
          "English translation by Constance Garnett (first published 1912), from Project Gutenberg ebook #28054; her nine footnotes are left out and her paragraphing was adapted to the Russian, so that every English paragraph faces its Russian paragraph. "
          "Her version is sometimes free or shorter than the original and has no English for the foreword, which was translated here with AI from the Russian; where she left something out, the English is left empty and nothing is added.")
SRC_RU = ("Текст с ru.wikisource.org («Братья Карамазовы», по Полному собранию сочинений Достоевского в 30 томах), сверен с az.lib.ru: предисловие «От автора», четыре части в двенадцати книгах и эпилог, 96 глав, без сокращений; "
          "убраны только разметка и сноски, исправлены отмеченные в викитеке опечатки издания и явные ошибки распознавания (см. source_fixes.json). "
          "Английский перевод Констанс Гарнетт (впервые 1912) по изданию Project Gutenberg № 28054; сноски переводчицы опущены, абзацы приведены к русскому тексту. "
          "Перевод местами свободный и короче оригинала. Предисловия в нём нет, оно переведено с русского с помощью ИИ; остальное, чего переводчица не переводила, остаётся пустым и не восполняется.")
G = [
    ["Names and patronymics", "Russians address one another by first name and patronymic: Alexey Fyodorovitch is Alexey, son of Fyodor, and Fyodor Pavlovitch is Fyodor, son of Pavel. Intimates use diminutives: Alyosha (Alexey), Mitya or Mitenka (Dmitri), Vanya (Ivan), Grushenka (Agrafena Alexandrovna), Katya (Katerina Ivanovna), Lise (Elizaveta). Garnett’s spellings are kept: Pavlovitch, Dmitri Fyodorovitch, Zossima, Smerdyakov."],
    ["Elder (starets)", "In Russian monasteries a starets was a venerated monk, a spiritual guide to whom both monks and laymen came for counsel and confession; Father Zossima is such an elder, and his cell is in the hermitage beside the monastery."],
    ["Hermitage and monastery", "The hermitage (skete) was a quieter, stricter settlement of monks within the monastery grounds, where the elder lived apart; guests were received in the guest-house and the Father Superior’s rooms."],
    ["Rouble, kopeck, verst", "The rouble was divided into a hundred kopecks; three thousand roubles, the sum at the heart of the plot, was a considerable fortune for a young officer or a clerk. A verst is about two thirds of a mile (1.07 km)."],
    ["Ranks and titles", "The Table of Ranks gave every official or officer a numbered rank (staff-captain, collegiate assessor, councillor of state); forms of address follow rank. A “marshal of the nobility” was an elected provincial noble official."],
    ["Fasts and saints’ days", "The Orthodox Church has long fasts (the Lenten fast before Easter, the Assumption fast) and many saints’ days; Zossima’s funeral, the “odour of corruption” and Ferapont’s fast all turn on these customs."],
    ["Klikushi", "“Shriekers”: peasant women, often thought possessed, who cried out in church, in the presence of holy things; the elder lays his stole on them at the monastery gate."],
    ["Schiller", "In Book III, Mitya recites lines of Schiller (the “Hymn to Joy” and the Ceres and Proserpine verses of “The Eleusinian Festival”) in Russian versions; Schiller’s ode to joy and brotherhood is the background of Mitya’s “confession of a passionate heart”."],
    ["Pro and Contra; the Grand Inquisitor", "Book V is headed “Pro and Contra”, the case for and against God and the world as it is; Ivan tells Alyosha his “poem” of the Grand Inquisitor, set in sixteenth-century Seville, in which Christ returns and is arrested by the aged cardinal."],
    ["Pestle; troika", "A troika is a sleigh or carriage drawn by three horses abreast, the fastest road transport; Mitya’s mad drive to Mokroe and the final image of the prosecutor’s speech use it. The pestle is the brass pestle that Mitya takes from Fenya’s kitchen."],
    ["The jury trial", "Russian trial by jury, introduced in the judicial reform of 1864, with an examining magistrate and a prosecutor, a defence counsel (here brought from Petersburg), and a jury of local townsmen and peasants, is the setting of Book XII."],
]
BKS = [{"book": b, "part": p, "en": EN_BOOK[b], "ru": RU_BOOK[b]} for b, p in (("1", 1), ("2", 1), ("3", 1), ("4", 2), ("5", 2), ("6", 2), ("7", 2), ("8", 3), ("9", 3), ("10", 4), ("11", 4), ("12", 4))]
B = {
    "slug": "the-brothers-karamazov", "prefix": "The_Brothers_Karamazov", "lang": "en",
    "title": "The Brothers Karamazov", "author": "Fyodor Dostoevsky", "author_ru": "Фёдор Достоевский", "year": 1880, "title_original": "Братья Карамазовы",
    "publication_note": "first published in «Русский вестник» (The Russian Messenger), January 1879 to November 1880; as a book in 1880",
    "source_note": SRC_EN, "translated_from": "the Russian original (existing English translation by Constance Garnett, 1912; Project Gutenberg #28054)",
    "translation_credit": {
        "translator": "Constance Garnett", "year": 1912, "work": "The Brothers Karamazov", "source": "Project Gutenberg ebook #28054", "gutenberg_id": 28054,
        "url": "https://www.gutenberg.org/ebooks/28054",
        "status": "public domain (Garnett’s translation published before 1929; the Gutenberg catalogue lists Garnett, Constance, 1861-1946, and marks the work as public domain in the USA)",
        "year_note": "The Gutenberg file names the translator (Constance Garnett) and the imprint “The Lowell Press, New York” but gives no year; 1912 is the commonly given year of her translation and is not verified from the file itself.",
        "edits": "typography only (line breaks joined, _italics_ marks dropped, nine footnotes left out of the text, her paragraphs re-cut to the Russian paragraphs, Book VI re-sorted into the Russian chapters); typographical slips of the Gutenberg text corrected (10, see review/applied_log.json); none of her words changed otherwise",
        "differences": "alignment.json and review/differences_all.json: Garnett is generally faithful; the foreword “From the Author” is missing from her version and was translated with AI, and about 120 smaller differences are listed"},
    "text_note": "The English text is Constance Garnett’s translation (1912, public domain), cut to the Russian paragraphs. Garnett has no English for Dostoevsky’s foreword, so it was translated with AI from the Russian; in a few places she is free or shorter than the Russian; where she left something out, the English is left empty or short and nothing is added.",
    "toc_num_mm": 14, "parts": K, "names": NAMES, "art": ART, "figures": FIGS, "art_alt": ALT, "focus": FOCUS, "fx": FX, "glossary": G, "books": BKS,
    "thumb_art": ART["1.I"], "thumb_position": "50% 60%", "thumb_sub": "A NOVEL<br>IN TWELVE BOOKS", "cover_bg": ["#10162a", "#1a1620"],
    "summary": "Three brothers, a wicked old father, an elder in a monastery, a quarrel over money and a woman, and a murder: Dostoevsky’s last and greatest novel, with Ivan’s Grand Inquisitor, Zossima’s teaching and the trial of Mitya.",
    "site_description": "“Alexey Fyodorovitch Karamazov was the third son of Fyodor Pavlovitch Karamazov, a land owner well known in our district in his own day.” In a small Russian town an old buffoon and sensualist, Fyodor Pavlovitch, is murdered thirteen years after the story begins; around him stand his three sons: the passionate officer Dmitri, the intellectual Ivan, the novice Alyosha, and the servant Smerdyakov, who may be a fourth. Dostoevsky’s last novel (1879–1880) carries the story through the monastery and the elder Zossima, Ivan’s “Rebellion” and the Grand Inquisitor, the inn at Mokroe and the great trial. Complete: the foreword, four parts in twelve books and the epilogue, 96 chapters, in Constance Garnett’s English translation (1912), paragraph by paragraph beside the Russian original, with illustrations.",
    "tags": ["Dostoevsky", "Fyodor Dostoevsky", "The Brothers Karamazov", "Grand Inquisitor", "Alyosha", "Dmitri Karamazov", "Russian literature", "classic literature", "novel", "public domain", "English translation", "Constance Garnett"],
    "hashtags": "#Dostoevsky #TheBrothersKaramazov #classicliterature #russianliterature #publicdomain #novel",
    "ru": {
        "title": "Братья Карамазовы", "author": "Фёдор Достоевский", "names": NAMES_RU,
        "note": "Роман в четырёх частях с эпилогом, 1879–1880. Полный текст для чтения с английским переводом Констанс Гарнетт и оригинальными иллюстрациями.",
        "source_note": SRC_RU, "contents": "Содержание", "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "«Алексей Федорович Карамазов был третьим сыном помещика нашего уезда Федора Павловича Карамазова, столь известного в свое время». В маленьком русском городе спустя тринадцать лет после начала рассказа убит старый шут и сластолюбец Фёдор Павлович; вокруг него три сына — страстный офицер Дмитрий, мыслитель Иван, послушник Алёша — и слуга Смердяков. Последний роман Достоевского (1879–1880): монастырь и старец Зосима, «Бунт» Ивана и Великий инквизитор, Мокрое и великий суд. Полностью: предисловие, четыре части в двенадцати книгах и эпилог, 96 глав; английский перевод Констанс Гарнетт (1912) абзац за абзацем рядом с русским текстом.",
        "thumb_sub": "РОМАН<br>В ДВЕНАДЦАТИ КНИГАХ", "hashtags": "#Достоевский #БратьяКарамазовы #русскаяклассика #общественноедостояние #роман",
        "tags": ["Достоевский", "Фёдор Достоевский", "Братья Карамазовы", "Великий инквизитор", "Алёша Карамазов", "русская классика", "роман", "читать онлайн"],
    },
}
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(K), "chapters,", len(ART), "book openers,", len(FIGS), "figures,", len(used), "pictures in the PDF;", len(items), "pictures in art_meta")
