#!/usr/bin/env python3
"""Writes book.json, the narrator-only voice scripts (not voiced: no audio is planned yet) and the voice tables."""
import json
T = json.load(open("translation_en.json", encoding="utf-8"))
S = json.load(open("source_clean.json", encoding="utf-8"))
parts = [x["part"] for x in S]
assert parts == list(T)
names, ru_names = {}, {}
for p in parts:
    a, c = p.split(".")
    names[p] = f"Part {['One', 'Two', 'Three'][int(a) - 1]} · Chapter {c}" + (" · Conclusion" if p == "3.XIII" else "")
    ru_names[p] = f"Часть {['первая', 'вторая', 'третья'][int(a) - 1]} · Глава {c}" + (" · Заключение" if p == "3.XIII" else "")
art = {"1.I": "1_embankment", "2.I": "2_roulette", "3.I": "3_wanderer"}
alt = {"1_embankment": "A young man stands on a Petersburg canal embankment on an autumn morning, a hand over his breast pocket; yellow leaves fall.",
       "2_roulette": "A gaming room at night: a roulette wheel and gold coins on the green cloth, players under two lamps.",
       "3_wanderer": "An old white-bearded pilgrim sits on a low bench in a ray of the setting sun and talks with a young man."}
b = {
 "slug": "the-adolescent", "prefix": "The_Adolescent", "lang": "en", "title": "The Adolescent", "author": "Fyodor Dostoevsky", "author_ru": "Фёдор Достоевский",
 "year": 1875, "title_original": "Подросток", "publication_note": "first published in «Отечественные записки», 1875",
 "source_note": "Russian text from ru.wikisource.org («Подросток»), all three parts; the editors’ footnote numbers were removed, a few dropped letters and wrongly encoded French accents corrected. English: Constance Garnett, “A Raw Youth” (1916), taken from two Internet Archive scans, with scanning errors corrected.",
 "translated_from": "the Russian original (existing English translation by Constance Garnett, 1916)",
 "translation_credit": {"translator": "Constance Garnett", "year": 1916, "work": "A Raw Youth", "publisher": "Macmillan (New York) and Heinemann (London)",
   "source": "Internet Archive scans rawyouthnovelint00dost and rawyouth00dostuoft", "url": "https://archive.org/details/rawyouthnovelint00dost",
   "status": "public domain (published 1916)", "edits": "OCR errors corrected, line-end hyphens joined, quotation marks normalised, French accents restored from the Russian edition; one translator’s footnote left out"},
 "toc_num_mm": 14, "parts": parts, "names": names, "art": art, "art_alt": alt,
 "focus": {"1_embankment": [[0.55, 0.55], [0.2, 0.75], [0.8, 0.4]], "2_roulette": [[0.3, 0.8], [0.57, 0.5], [0.7, 0.75]], "3_wanderer": [[0.4, 0.6], [0.6, 0.6], [0.2, 0.35]]},
 "glossary": [
   ["Names", "Russians address each other by first name and patronymic (Andrey Petrovitch, Makar Ivanovitch); spellings here are Garnett’s."],
   ["Dolgoruky", "the narrator’s surname is that of an old princely family, to which he does not belong."],
   ["rouble, kopeck", "Russian money; a rouble is a hundred kopecks."],
   ["verst", "about 1.07 kilometres (two thirds of a mile)."],
   ["mont-de-piété", "a public pawnshop."],
   ["ikon", "a holy image; a small lamp often burns before it."],
   ["cher enfant", "French: dear child."]],
 "thumb_art": "1_embankment", "thumb_position": "55% 50%", "thumb_sub": "A NOVEL<br>IN THREE PARTS", "cover_bg": ["#14182c", "#100c16"],
 "summary": "Arkady Dolgoruky, twenty years old and the illegitimate son of the landowner Versilov, comes to Petersburg with a secret idea of his own, a document sewn into his coat and a great need to judge his father. Dostoevsky’s novel of 1875, also known in English as A Raw Youth.",
 "site_description": "Arkady Dolgoruky tells his own story: the son of a serf woman and the landowner Versilov, raised among strangers, he arrives in Petersburg determined to become as rich as Rothschild and to find out what sort of man his father is. A compromising letter, the gaming table, proud women and an old wandering pilgrim all cross his path in a few feverish months. Dostoevsky wrote The Adolescent in 1874–1875; it is read here in Constance Garnett’s translation, A Raw Youth.",
 "tags": ["Dostoevsky", "Fyodor Dostoevsky", "The Adolescent", "A Raw Youth", "Russian literature", "classic literature", "novel", "public domain", "Constance Garnett"],
 "hashtags": "#Dostoevsky #TheAdolescent #ARawYouth #classicliterature #russianliterature #publicdomain",
 "ru": {"title": "Подросток", "author": "Фёдор Достоевский", "names": ru_names,
   "note": "Полный текст романа в трех частях. Издание для чтения с оригинальными иллюстрациями.",
   "source_note": "Текст с ru.wikisource.org («Подросток»). Убраны номера редакционных примечаний, исправлены единичные пропуски букв и ошибки кодировки во французских словах.",
   "contents": "Содержание", "back": "О тексте",
   "small": "Текст романа находится в общественном достоянии. Иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
   "description": "Аркадий Долгорукий, двадцатилетний незаконный сын помещика Версилова, приезжает в Петербург со своей тайной «идеей», с зашитым в сюртук документом и с жаждой судить отца. Роман Достоевского 1875 года, написанный от лица самого подростка.",
   "thumb_sub": "РОМАН<br>В ТРЕХ ЧАСТЯХ", "hashtags": "#Достоевский #Подросток #русскаяклассика #общественноедостояние",
   "tags": ["Достоевский", "Фёдор Достоевский", "Подросток", "русская классика", "роман"]},
}
json.dump(b, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def rows(text):
    out = []
    for p, pars in text:
        n = 0
        for t in pars:
            if t.startswith("§ "):
                continue
            n += 1
            out.append({"id": len(out) + 1, "part": p, "paragraph": n, "speaker": "NARRATOR", "text": t})
    return out


for name, r in (("The_Adolescent_voice_script.json", rows(T.items())), ("The_Adolescent_voice_script_ru.json", rows((x["part"], x["paragraphs"]) for x in S))):
    json.dump(r, open(name, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(name, len(r), "rows")
for name, v in (("voices_gemini.json", {"voice": "Charon", "style": ""}), ("voices_gemini_en.json", {"voice": "Charon", "style": ""}), ("voices_kokoro.json", {"voice": "bm_george", "speed": 0.95, "lang": "en-gb"})):
    json.dump({"NARRATOR": v}, open(name, "w"), indent=1)
