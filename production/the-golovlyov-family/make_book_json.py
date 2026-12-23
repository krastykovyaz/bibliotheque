#!/usr/bin/env python3
"""Writes book.json (reading edition only: no voices, no video). Pictures come from art_meta.json."""
import json, re

K = ["I", "II", "III", "IV", "V", "VI", "VII"]
EN = ["The Family Court", "As Kinfolk Should", "The Family Reckoning", "The Little Niece", "Forbidden Family Joys", "The Last of the Line", "Settling Accounts"]
RU = ["Семейный суд", "По-родственному", "Семейные итоги", "Племяннушка", "Недозволенные семейные радости", "Выморочный", "Расчёт"]

pics = json.load(open("art_meta.json", encoding="utf-8"))
art = {p["part"]: p["name"] for p in pics if not p["figure"]}
figures = []
for p in pics:
    if p["figure"]:
        # "para" numbers the blocks of tr/NN.ru.txt; build_pdf counts neither "§ " lines nor the empty spacers
        s = open(f"tr/{K.index(p['part']) + 1:02d}.ru.txt", encoding="utf-8").read()
        got = re.findall(r"^\[(\d+)\] ?(.*)", s, re.M)
        after = sum(1 for n, t in got if int(n) <= p["para"] and t.strip() and not t.startswith("§ "))
        figures.append({"part": p["part"], "after": after, "art": p["name"], "caption": p["caption"], "caption_ru": p["caption_ru"]})
assert sorted(art, key=K.index) == K, sorted(art)

SRC_EN = ("Russian text from ru.wikisource.org, as transcribed from az.lib.ru (the edition behind that transcription is not stated). The words are those of the "
          "transcription, misprints included; the editor's glosses of French phrases are left out, the author's two footnotes are kept. "
          "The English translation is complete and was made for this edition from the Russian by an AI (Claude).")
SRC_RU = ("Текст из русской Викитеки (по публикации az.lib.ru; издание, по которому сделана расшифровка, не указано). Слова сохранены по этой расшифровке; "
          "слова оставлены как в источнике; редакторские переводы французских фраз опущены, две авторские сноски сохранены. Английский перевод полный и сделан "
          "для этого издания искусственным интеллектом (Claude).")

B = {
    "slug": "the-golovlyov-family", "prefix": "The_Golovlyov_Family", "lang": "en",
    "title": "The Golovlyov Family", "author": "Mikhail Saltykov-Shchedrin", "author_ru": "Михаил Салтыков-Щедрин",
    "year": 1880, "title_original": "Господа Головлёвы", "publication_note": "published in parts from 1875, as a book in 1880",
    "source_note": SRC_EN, "translated_from": "the Russian original",
    "text_note": "Our own complete translation, made by an AI (Claude).",
    "parts": K, "names": dict(zip(K, EN)), "toc_num_mm": 14,
    "art": art, "figures": figures, "art_alt": {p["name"]: p["alt"] for p in pics},
    "glossary": [
        ["Iudushka", "“little Judas”, the family's name for Porfiry Vladimirych."],
        ["Krovopivushka", "“little bloodsucker”, another of his names."],
        ["Styopka the dunce", "the family's name for Stepan, the eldest son."],
        ["bailiff", "the burmistr, a peasant who managed an estate or village for its owner."],
        ["quit-rent", "money paid to the landowner by serfs allowed to work elsewhere."],
        ["militia", "the volunteer force raised during the Crimean War."],
        ["Board of Trustees", "the institution that lent money on estates and sold them at auction for debt."],
        ["Barkov", "an 18th-century poet famous for obscene verse."],
        ["desyatina", "a measure of land, about 1.1 hectares."],
        ["verst", "about 1.07 km."],
        ["pood, funt, zolotnik", "old weights: about 16.4 kg, 410 g and 4.3 g."],
        ["kvass", "a light fermented drink made from rye bread."],
    ],
    "cover_bg": ["#2a1e24", "#2a1e24"],
    "summary": "The slow ruin of a landowning family: a tyrannical mother, her cast-off sons, and Porfiry, called Iudushka, who smothers them all in pious talk.",
    "site_description": "Saltykov-Shchedrin's novel of 1875-1880 about the decline of a landowning family. Arina Petrovna builds up a great estate and discards her children; her son Porfiry, called Iudushka (little Judas), takes it over with unctuous, endless pious talk while those around him perish. Complete English translation made by an AI (Claude). Illustrated PDF.",
    "tags": ["Saltykov-Shchedrin", "The Golovlyov Family", "novel", "Russian literature", "classic literature", "public domain"],
    "hashtags": "#SaltykovShchedrin #classicliterature #russianliterature #publicdomain",
    "ru": {
        "title": "Господа Головлёвы", "author": "Михаил Салтыков-Щедрин", "names": dict(zip(K, RU)),
        "note": "Роман М. Е. Салтыкова-Щедрина. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU, "contents": "Содержание", "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Роман Салтыкова-Щедрина 1875—1880 годов об угасании помещичьей семьи. Арина Петровна собирает большое имение и отталкивает детей; её сын Порфирий, прозванный Иудушкой, прибирает всё к рукам, опутывая близких нескончаемым благочестивым пустословием.",
        "hashtags": "#СалтыковЩедрин #господаголовлёвы #русскаяклассика #общественноедостояние",
        "tags": ["Салтыков-Щедрин", "Господа Головлёвы", "роман", "русская классика"],
    },
}
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(pics), "pictures,", len(figures), "figures")
