#!/usr/bin/env python3
"""Writes book.json (reading edition only: no voice scripts, no video scenes). Pictures and captions come from make_art.py."""
import json
from make_art import ART

SRC = json.load(open("source_clean.json", encoding="utf-8"))
RU = {x["part"]: x["paragraphs"] for x in SRC}
EN = json.load(open("translation_en.json", encoding="utf-8"))
K = list(RU)
assert all(len(RU[k]) == len(EN[k]) and all(EN[k]) for k in K)
EN_NAMES = ["Dedication", "The departure", "Sofia", "Tosna", "Lyubani", "Chudovo", "Spasskaya Polest", "Podberezye", "Novgorod", "Bronnitsy", "Zaitsovo",
            "Kresttsy", "Yazhelbitsy", "Valdai", "Yedrovo", "Khotilov", "Vyshny Volochok", "Vydropusk", "Torzhok", "Mednoye", "Tver", "Gorodnya", "Zavidovo",
            "Klin", "Peshki", "Chornaya Gryaz", "A word on Lomonosov"]
RU_NAMES = ["Посвящение", "Выезд", "София", "Тосна", "Любани", "Чудово", "Спасская Полесть", "Подберезье", "Новгород", "Бронницы", "Зайцово",
            "Крестьцы", "Яжелбицы", "Валдай", "Едрово", "Хотилов", "Вышний Волочок", "Выдропуск", "Торжок", "Медное", "Тверь", "Городня", "Завидово",
            "Клин", "Пешки", "Черная Грязь", "Слово о Ломоносове"]
assert len(K) == len(EN_NAMES) == len(RU_NAMES)

OPEN = {v[1]: n for n, v in ART.items() if v[2]}
FIG = []
for n, (_, part, opener, mark, alt, en, ru) in ART.items():
    if opener:
        continue
    if mark == "§1":
        i = next(i for i, p in enumerate(RU[part]) if p == "§ 1") - 1
    else:
        i = next(i for i, p in enumerate(RU[part]) if mark in p)
    after = sum(1 for p in RU[part][:i + 1] if not p.startswith("§ "))     # build_pdf.py does not count subheadings
    FIG.append({"part": part, "after": max(1, after), "art": n, "caption": en, "caption_ru": ru})
assert len(OPEN) == len(K), set(K) - set(OPEN)
ALT = {n: v[4] for n, v in ART.items()}
ALT["cover"] = "A Journey from Petersburg to Moscow: a post-cart drawn by horses on the road at evening, the domes of Moscow ahead"
GLOSS = [
 ["verst", "a little more than a kilometre (about two-thirds of a mile)."],
 ["kibitka", "a covered cart or sledge used for long journeys."],
 ["post-station", "where travellers changed horses; the commissar in charge gave them out against an official order."],
 ["serf", "a peasant bound to the land and owned by a landowner; until 1861."],
 ["corvée, quit-rent", "the two dues of a serf: unpaid labour on the master’s fields, or a yearly payment in money."],
 ["poll tax, soul", "male peasants were counted as “souls”, and tax was levied on each."],
 ["rouble, kopeck", "a rouble is a hundred kopecks."],
 ["samovar, kvass", "the Russian urn for tea water; a mildly fermented drink made from rye bread."],
 ["collegiate assessor", "a civil rank that carried hereditary nobility."],
 ["Novgorod", "a free merchant city until Moscow subdued it in the 15th century; its assembly bell was its sign of liberty."],
 ["iambus", "the two-syllable metre, weak then strong, in which Lomonosov set the pattern of Russian verse."],
]
RU_SOURCE = ("Русский текст с ru.wikisource.org («Путешествие из Петербурга в Москву (Радищев)»); на этой странице печатное издание-источник не указано. Слова не изменялись: "
             "убраны вики-разметка и примечания позднейших редакторов; авторские сноски поставлены отдельными абзацами со знаками * и †. "
             "Ода «Вольность» напечатана в том виде, в каком автор включил ее в книгу: часть строф целиком, часть отрывками и в пересказе.")
SOURCE = ("Russian text from ru.wikisource.org («Путешествие из Петербурга в Москву»), which does not name the printed edition it follows; the words are unaltered, "
          "the later editors’ annotations are left out, and Radishchev’s own footnotes are kept, marked * and †. The English translation was made for this edition with AI (Claude), "
          "from the Russian original, paragraph for paragraph; it has not been checked by a human translator, and some obscure or corrupt places are rendered by their likely sense. "
          "The ode “Liberty” appears as the author put it into the book: some stanzas whole, others in fragments or prose summary. "
          "The dedication’s title and the separate heading for the essay on Lomonosov are arranged as parts of this edition.")
B = {
 "slug": "journey-petersburg-moscow", "prefix": "Journey_From_Petersburg_To_Moscow", "lang": "en",
 "title": "A Journey from Petersburg to Moscow", "author": "Alexander Radishchev", "author_ru": "Александр Радищев", "year": 1790,
 "title_original": "Путешествие из Петербурга в Москву",
 "publication_note": "printed by the author at his own press, 1790",
 "source_note": SOURCE,
 "translation_credit": {"translator": "made with AI (Claude) for this edition", "year": 2026, "work": "A Journey from Petersburg to Moscow", "status": "our own translation",
                        "unverified": "Not reviewed by a human translator."},
 "translated_from": "the Russian original, with AI (Claude) for this edition",
 "parts": K, "names": dict(zip(K, EN_NAMES)), "art": OPEN, "art_alt": ALT, "art_desc": ALT, "figures": FIG, "toc_num_mm": 16,
 "glossary": GLOSS, "thumb_art": "departure", "thumb_position": "50% 50%", "thumb_sub": "1790", "cover_bg": ["#1a2244", "#3a3430"],
 "summary": "A traveller goes by post-horses from Petersburg to Moscow, and at every station meets another face of serfdom, bureaucracy and arbitrary power. The book for which Catherine II had its author condemned to death, a sentence commuted to Siberian exile.",
 "site_description": ("A traveller sets out from Petersburg by post-horses, and every station on the road to Moscow brings a story: a peasant ploughing on Sunday because the other six days belong to his master, a wreck on the Gulf of Finland, a dream of a tsar whose eyes are opened by Truth, a serf family sold at auction, recruits torn from their homes. "
                      "Between them come a father’s counsel to his sons, a history of censorship, fragments of the ode “Liberty” and a tribute to Lomonosov. "
                      "Radishchev printed the book on his own press in 1790; Catherine II called him a rebel, and he was sentenced to death, then exiled to Siberia. A complete new English translation made with AI (Claude), illustrated, with the Russian text."),
 "tags": ["Radishchev", "Alexander Radishchev", "A Journey from Petersburg to Moscow", "Russian literature", "classic literature", "serfdom", "Enlightenment", "censorship", "public domain"],
 "hashtags": "#Radishchev #JourneyFromPetersburgToMoscow #classicliterature #Russianliterature #publicdomain",
 "text_note": "A complete new English translation made with AI (Claude) from the Russian, paragraph for paragraph; not reviewed by a human translator.",
 "ru": {"title": "Путешествие из Петербурга в Москву", "author": "Александр Радищев", "names": dict(zip(K, RU_NAMES)),
   "note": "Полный текст книги 1790 года, включая оду «Вольность» и «Слово о Ломоносове». Издание с иллюстрациями; есть английский перевод.",
   "source_note": RU_SOURCE, "contents": "Содержание", "back": "О тексте",
   "small": "Текст книги находится в общественном достоянии. Иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
   "description": "Путешественник едет на почтовых из Петербурга в Москву, и на каждой станции ему открывается новая сторона крепостного права и самовластия. За эту книгу, напечатанную в 1790 году в собственной типографии, Радищев был приговорен к смерти и сослан в Сибирь.",
   "figure_captions": "подписи под рисунками"},
}
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(OPEN), "openers", len(FIG), "figures", [(f["art"], f["part"], f["after"]) for f in FIG])
