#!/usr/bin/env python3
"""Writes book.json (site-only package: no voice scripts, no video scenes). Pictures and captions from make_art_minor.py; a framed picture is
placed after the paragraph that contains its anchor (the English and Russian texts are aligned, so the number is the same in both)."""
import json
from make_art_minor import PICS

SRC = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
OPEN = {p[0]: n for n, p in PICS.items() if p[3] is None}
FIG = []
for n, (act, _, _, anchor, cap, cap_ru, _) in PICS.items():
    if anchor is None:
        continue
    plain = [x for x in SRC[act] if not x.startswith("§ ")]
    hits = [i + 1 for i, x in enumerate(plain) if anchor in x]
    assert hits, (n, anchor)
    FIG.append({"part": act, "after": hits[0], "art": n, "caption": cap, "caption_ru": cap_ru})
FIG.sort(key=lambda f: (["I", "II", "III", "IV", "V"].index(f["part"]), f["after"]))
ALT = {n: p[6] for n, p in PICS.items()}
ALT["cover"] = "The Minor: Mrs. Prostakova and her son Mitrofan, with a pig"
B = {
 "slug": "the-minor", "prefix": "The_Minor", "lang": "en", "title": "The Minor", "author": "Denis Fonvizin", "author_ru": "Денис Фонвизин", "year": 1782, "title_original": "Недоросль",
 "publication_note": "a comedy in five acts, first staged in St Petersburg in September 1782, first printed in 1783",
 "source_note": ("Russian text from ru.wikisource.org (the page «Недоросль (Фонвизин)/1952»), unabridged and with its words unaltered; the annotations of that edition are left out. "
                 "The English translation was made with AI (Claude) for this edition."),
 "translated_from": "the Russian original",
 "translation_credit": {"translator": "made with AI (Claude) for this edition", "year": 2026, "work": "The Minor",
   "status": "our own translation", "unverified": "Not reviewed by a human translator."},
 "parts": ["I", "II", "III", "IV", "V"], "names": {"I": "Act One", "II": "Act Two", "III": "Act Three", "IV": "Act Four", "V": "Act Five"},
 "art": OPEN, "art_alt": ALT, "art_desc": ALT, "figures": FIG,
 "glossary": [["the minor", "in Russian «недоросль»: a young nobleman who had not yet entered the service. After this comedy the word came to mean an overgrown ignoramus."],
   ["Prostakov", "from «простак», a simpleton."],
   ["Skotinin", "from «скотина», cattle, a brute. Mrs. Prostakova was born a Skotinin."],
   ["Mitrofan", "a name from the Greek, often read as “shown by his mother”; Mitrofanushka is its pet form."],
   ["Starodum", "“old-thinking”: a man with the principles of Peter the Great’s time."],
   ["Pravdin", "from «правда», truth."],
   ["Milon", "from «милый», dear."],
   ["Sofya", "from the Greek for wisdom."],
   ["Count Chestan", "from «честь», honour."],
   ["Vralman", "from «врать», to lie, with a German ending. He speaks with a heavy German accent."],
   ["Kuteikin", "from «кутья», the boiled grain eaten at funerals, a nickname for the clergy; he talks in Church Slavonic."],
   ["Tsyfirkin", "from «цифирь», figures, sums."],
   ["patronymic", "a second name made from the father’s: Adam Adamych, Sidorych, Pafnutyich, Terentyevich."],
   ["kaftan", "a man’s long coat."],
   ["rouble, verst", "a rouble is a hundred kopecks; a verst is a little over a kilometre."],
   ["kvass", "a drink fermented from rye bread."],
   ["Book of Hours", "the prayer books, the Book of Hours and the Psalter, served as school readers."],
   ["Viceroy", "the governor set over a province or a group of provinces by the reform of 1775, which the Statute there mentioned."],
   ["decree on the liberty of the nobility", "the decree of 1762 that freed noblemen from compulsory service; Mrs. Prostakova takes it for leave to do as she pleases."],
   ["Fénelon", "French writer (1651–1715), author of “The Adventures of Telemachus” and of a book on the education of girls."]],
 "thumb_art": "o1", "thumb_position": "50% 50%", "thumb_sub": "A COMEDY IN FIVE ACTS", "cover_bg": ["#3a2430", "#4a3426"],
 "summary": "A tyrannical landowner spoils her idle son and plots to marry him to a rich orphan. Fonvizin’s comedy of ignorance and serfdom, 1782.",
 "site_description": ("Mrs. Prostakova rules her husband, her serfs and her household with her fists, and dotes on her son Mitrofan, sixteen years old, who does not want to study, he wants to get married. "
                      "When the orphan Sofya turns out to be an heiress, mother and uncle fall to fighting over her. «The Minor», first staged in 1782, is the great Russian comedy of the eighteenth century "
                      "and a classic of the Russian school course. Five acts, in a new English translation made with AI (Claude) for this edition, with the Russian text."),
 "tags": ["Fonvizin", "Denis Fonvizin", "The Minor", "Russian literature", "classic literature", "play", "comedy", "18th century", "public domain"],
 "hashtags": "#Fonvizin #TheMinor #classicliterature #russianliterature #publicdomain",
 "text_note": "Translated into English with AI (Claude) for this edition, aligned speech by speech with the Russian.",
 "ru": {"title": "Недоросль", "author": "Денис Фонвизин", "names": {"I": "Действие первое", "II": "Действие второе", "III": "Действие третье", "IV": "Действие четвертое", "V": "Действие пятое"},
   "note": "Комедия в пяти действиях в издании для чтения с оригинальными иллюстрациями.",
   "source_note": "Текст с ru.wikisource.org (страница «Недоросль (Фонвизин)/1952»), без сокращений и изменения слов; подстрочные примечания того издания опущены.",
   "contents": "Содержание", "back": "О тексте",
   "small": "Текст пьесы находится в общественном достоянии. Иллюстрации сделаны для этого издания; имя говорящего набрано заглавными. Набрано шрифтом Lora (SIL Open Font License).",
   "description": "Госпожа Простакова тиранит мужа, крепостных и весь дом и души не чает в сыне Митрофане, который не хочет учиться, а хочет жениться. Когда сирота Софья оказывается богатой наследницей, мать и дядя недоросля вступают из-за нее в драку. Самая знаменитая русская комедия XVIII века, 1782."},
}
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(OPEN), "openers", len(FIG), "figures", [(f["part"], f["after"]) for f in FIG])
