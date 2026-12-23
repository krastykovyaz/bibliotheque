#!/usr/bin/env python3
"""Writes book.json (site fields, contents names, glossary, figures, translation credit).  Run in this folder after build_inputs.py and make_art.py."""
import json, sys
sys.dont_write_bytecode = True
from make_art import REG

PARTS = [str(i) for i in range(1, 24)]
ONE, LAST, WOMAN, FEAST = "Part One", "The Last Landowner", "The Peasant Woman", "A Feast for the Whole Village"
EN = [(None, "Prologue"), (None, "I. The Priest"), (None, "II. The Village Fair"), (None, "III. The Drunken Night"), (None, "IV. The Happy Ones"), (None, "V. The Landowner"),
      (LAST, "I. Haymaking"), (LAST, "II. The Die-Hard"), (LAST, "III. Klim the Elder"),
      (WOMAN, "Prologue"), (WOMAN, "I. The Wedding"), (WOMAN, "II. Songs"), (WOMAN, "III. Savely"), (WOMAN, "IV. Dyomushka"), (WOMAN, "V. The She-Wolf"),
      (WOMAN, "VI. A Hard Year"), (WOMAN, "VII. The Governor’s Lady"), (WOMAN, "VIII. The Woman’s Legend"),
      (FEAST, "Prologue"), (FEAST, "I. Bitter Songs"), (FEAST, "II. Pilgrims"), (FEAST, "III. Old and New"), (FEAST, "IV. Good Songs")]
RU_LAST, RU_WOMAN, RU_FEAST = "Последыш", "Крестьянка", "Пир на весь мир"
RU = [(None, "Пролог"), (None, "I. Поп"), (None, "II. Сельская ярмонка"), (None, "III. Пьяная ночь"), (None, "IV. Счастливые"), (None, "V. Помещик"),
      (RU_LAST, "I. Петровки"), (RU_LAST, "II. Помещик наш особенный"), (RU_LAST, "III. Пошли за Власом"),
      (RU_WOMAN, "Пролог"), (RU_WOMAN, "I. До замужества"), (RU_WOMAN, "II. Песни"), (RU_WOMAN, "III. Савелий"), (RU_WOMAN, "IV. Дёмушка"), (RU_WOMAN, "V. Волчица"),
      (RU_WOMAN, "VI. Трудный год"), (RU_WOMAN, "VII. Губернаторша"), (RU_WOMAN, "VIII. Бабья притча"),
      (RU_FEAST, "Вступление"), (RU_FEAST, "I. Горькие песни"), (RU_FEAST, "II. Странники и богомольцы"), (RU_FEAST, "III. Старое и новое"), (RU_FEAST, "IV. Добрые песни")]
# the group's name is printed at its first part only, to keep the contents on one line each
def names(rows):
    return {p: (f"{g}. {n}" if g and (i == 0 or rows[i - 1][0] != g) else n) for i, (p, (g, n)) in enumerate(zip(PARTS, rows))}
NAMES, NAMES_RU = names(EN), names(RU)
NAMES["1"], NAMES_RU["1"] = "Part One. Prologue", "Часть первая. Пролог"
NAMES["19"], NAMES_RU["19"] = "A Feast. Prologue", "Пир на весь мир"

add = json.load(open("additions.json", encoding="utf-8"))
where = {}
for a in add:
    if a["op"] != "move":
        where.setdefault(a["part"], []).append(a["russian_lines"])
TITLE_OF = lambda p: (f"{EN[int(p)-1][0]}, " if EN[int(p)-1][0] else "Part One, ") + EN[int(p)-1][1]
LIST = "; ".join(f"{TITLE_OF(p)}: {', '.join(v)}" for p, v in where.items())
N = sum(a["lines"] for a in add)

SRC_EN = ("Russian text from ru.wikisource.org: Parts One to Three after N. A. Nekrasov, Complete Works and Letters, vol. 5 (Nauka), Part Four after the Maxim Moshkov "
          "library text on the same site. English text: «Who Can Be Happy and Free in Russia?», translated by Juliet M. Soskice (Oxford University Press, The World’s Classics, 1917), "
          "from Project Gutenberg, ebook #9619; in the public domain. Passages missing from that translation were translated for this edition by AI (Claude); each such passage is marked † at its beginning and end.")
SRC_RU = ("Текст с ru.wikisource.org: части первая — третья по изданию: Н. А. Некрасов, Полное собрание сочинений и писем, т. 5 (Наука), часть четвёртая — "
          "по тексту библиотеки Максима Мошкова, размещённому там же.")
TEXT_NOTE = (f"The English is Juliet M. Soskice’s verse translation of 1917. Where it lacks or garbles lines of the Russian text used here (mostly songs and passages of Part Four "
             f"that the censor had removed from older editions), AI (Claude) translated them: {N} English lines in all, each passage marked † at its beginning and end. "
             f"One song of Soskice’s in “Old and New” was moved to its place in the Russian order. By Russian line numbers within each part, the passages translated by AI are: {LIST}.")

FIRST = {p: f"{p}_" for p in PARTS}
ART = {p: next(k for k in REG if k.startswith(f"{p}_")) for p in PARTS}
EN_DESC = ("Seven peasants meet on a high road and quarrel over one question: who in Russia is happy and free? The priest, the landowner, the official, the merchant, "
           "the minister, the Tsar? They swear not to go home until they find out. On the way they meet a village fair, an old prince who will not believe the serfs are free, "
           "and Matrona, a peasant woman whose life is one long answer. Nekrasov’s great unfinished poem of Russia after the end of serfdom.")
book = {
    "slug": "who-is-happy-in-russia", "prefix": "Who_Is_Happy_in_Russia", "lang": "en", "title": "Who Is Happy in Russia?", "author": "Nikolai Nekrasov",
    "author_ru": "Николай Некрасов", "year": 1877, "title_original": "Кому на Руси жить хорошо",
    "publication_note": "written from the early 1860s until the poet’s death in 1877; the parts appeared separately, A Feast for the Whole Village in full only in 1881",
    "source_note": SRC_EN, "translated_from": "the English verse translation by Juliet M. Soskice (1917), with missing passages translated by AI (Claude)",
    "translation": {"translator": "Juliet M. Soskice", "year": 1917, "publisher": "Oxford University Press (The World’s Classics)", "source": "Project Gutenberg",
                    "gutenberg_id": 9619, "gutenberg_url": "https://www.gutenberg.org/ebooks/9619", "status": "public domain",
                    "additions": f"AI (Claude), {N} lines", "verse": "mostly unrhymed short lines, after the metre of the original"},
    "text_note": TEXT_NOTE,
    "parts": PARTS, "names": NAMES, "art": ART, "toc_num_mm": 10,
    "art_alt": {k: v[1] for k, v in REG.items()}, "focus": {k: v[2] for k, v in REG.items()}, "fx": {k: v[3] for k, v in REG.items() if v[3]},
    "glossary": [
        ["Pomyeshchick", "Soskice’s spelling of pomeshchik, a landowner, the owner of serfs."],
        ["Barin", "the master; what a peasant calls a gentleman."],
        ["Pope", "here an Orthodox village priest, not the Pope of Rome."],
        ["Village names", "the peasants’ villages have speaking names: Patched, Barefoot, Burnt-Out, Hungry."],
        ["Barschin, obrok", "serf labour on the master’s land, and the money rent that could replace it."],
        ["Emancipation", "the manifesto of 1861 that freed the serfs; the peasants had to pay for their land for many years."],
        ["Temporarily bound", "freed serfs who still owed dues until the land settlement was complete."],
        ["Posrednik", "the arbitrator who settled matters between landowners and freed peasants."],
        ["Volost, Government", "a rural district, and a province of the Russian Empire."],
        ["Versta, sazhen, arshin", "old measures: about 1.07 km, 2.13 m and 71 cm."],
        ["Kvass, kasha, stchee", "a sour bread drink, porridge and cabbage soup."],
        ["Laput (lapti)", "shoes plaited from bark."],
        ["Burlak", "a barge hauler on the Volga."],
        ["Bogatyr", "a mighty warrior of the old Russian epics."],
        ["Sevastopol", "the siege of 1854–55 in the Crimean War."],
    ],
    "thumb_art": "1_dispute", "thumb_position": "50% 60%", "thumb_sub": "A POEM OF PEASANT RUSSIA", "cover_bg": ["#1c2448", "#b89a48"],
    "summary": "Seven peasants set out to learn who is happy in Russia. Nekrasov’s great poem of the village after serfdom, in Juliet Soskice’s translation of 1917.",
    "site_description": EN_DESC,
    "tags": ["Nekrasov", "Nikolai Nekrasov", "Who Is Happy in Russia", "Russian poetry", "narrative poem", "peasants", "serfdom", "classic literature", "Russian literature",
             "public domain", "English translation", "Soskice"],
    "hashtags": "#Nekrasov #poetry #russianliterature #publicdomain",
    "ru": {
        "title": "Кому на Руси жить хорошо", "author": "Николай Некрасов", "names": NAMES_RU,
        "note": "Поэма. Издание для чтения с оригинальными иллюстрациями.", "source_note": SRC_RU, "contents": "Содержание", "back": "О тексте",
        "small": "Текст поэмы находится в общественном достоянии. Иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Семеро временнообязанных крестьян сходятся на столбовой дороге и спорят, кому живётся весело, вольготно на Руси: помещику, чиновнику, попу, купцу, министру или царю? Они зарекаются не возвращаться домой, пока не найдут ответ. По пути — сельская ярмонка, старый князь, не верящий в отмену крепости, крестьянка Матрёна Корчагина и пир на берегу Волги. Главная, незаконченная поэма Некрасова.",
        "thumb_sub": "ПОЭМА О КРЕСТЬЯНСКОЙ РУСИ", "hashtags": "#Некрасов #КомуНаРусиЖитьХорошо #поэзия #русскаяклассика #школьнаяпрограмма",
        "tags": ["Некрасов", "Николай Некрасов", "Кому на Руси жить хорошо", "поэма", "крестьяне", "русская классика", "школьная программа", "поэзия"],
    },
}
json.dump(book, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("book.json written;", len(book["glossary"]), "glossary entries;", N, "added lines")
