#!/usr/bin/env python3
"""Writes translation_en.json, review/differences_all.json and book.json for Crime and Punishment (site package; no voice scripts: voicing comes later)."""
import glob, json
en = json.load(open("raw/en_paras_fixed.json", encoding="utf-8"))
ru = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
al = json.load(open("alignment.json"))
json.dump(en, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
diffs = [x for f in sorted(glob.glob("review/reader*.json")) for x in json.load(open(f))["differences"]]
json.dump(diffs, open("review/differences_all.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
PARTS = list(en)
PN = {"1": ("Part One", "Часть первая"), "2": ("Part Two", "Часть вторая"), "3": ("Part Three", "Часть третья"), "4": ("Part Four", "Часть четвёртая"),
      "5": ("Part Five", "Часть пятая"), "6": ("Part Six", "Часть шестая"), "E": ("Epilogue", "Эпилог")}
names = {k: PN[k.split(".")[0]][0] for k in PARTS}; names_ru = {k: PN[k.split(".")[0]][1] for k in PARTS}
# pictures
meta = [m for p in "123456e" for m in json.load(open(f"art_meta_p{p}.json", encoding="utf-8"))]
meta.sort(key=lambda m: (PARTS.index(m["part"]), m["para"]))
def n_before(paras, idx):        # paragraphs that are not "§" markers among the first idx+1 ones (build_pdf counts only these)
    return sum(1 for p in paras[:idx + 1] if not p.startswith("§"))
ART, ALT, FIG = {}, {}, []
for m in meta:
    ALT[m["name"]] = m["alt"]
    if m.get("art_part"):
        assert m["para"] == 1 and m["part"] not in ART; ART[m["part"]] = m["name"]; continue
    g = next(x for x in al[m["part"]] if m["para"] - 1 in x["ru"])
    after_ru = max(1, n_before(ru[m["part"]], m["para"] - 1))
    ej = min(g["en"]) if g["en"] else None
    if ej is None:   # a group with no English: take the English paragraph before it
        later = [x for x in al[m["part"]] if x["en"] and min(x["ru"] or [10**6]) > m["para"] - 1]
        ej = (min(later[0]["en"]) if later else len(en[m["part"]])) - 0
    after_en = max(1, n_before(en[m["part"]], ej))
    FIG.append({"part": m["part"], "after": after_en, "after_ru": after_ru, "art": m["name"], "caption": m["fig"]["caption"], "caption_ru": m["fig"]["caption_ru"]})
assert len(ART) == 7, ART
ruw = sum(len(p.split()) for v in ru.values() for p in v); enw = sum(len(p.split()) for v in en.values() for p in v if not p.startswith("§"))
print("pictures", len(meta), "figures", len(FIG), "RU words", ruw, "EN words", enw)
GLOSS = [
 ["Russian names", "Each person has a first name, a patronymic from the father’s name and a surname: Rodion Romanovitch Raskolnikov is Rodion, son of Roman. Friends use pet forms: Rodya, Rodka (Raskolnikov), Dounia (Avdotya), Sonia (Sofya), Nastasya. Garnett’s spellings are kept: Razumihin, Svidrigaïlov, Porfiry Petrovitch."],
 ["Rouble, copeck", "A rouble is a hundred copecks. Sums in the book are small: a pawnbroker’s loan is a few roubles, and a poor clerk’s whole month is some tens of roubles."],
 ["Versta, pood, arshin", "Russian measures: a verst is about two thirds of a mile (1.07 km), a pood about 36 lb (16 kg), an arshin 28 inches (71 cm)."],
 ["The Haymarket (Sennaya)", "The great market square of the poorest quarter of St Petersburg, where much of the novel is set: taverns, stalls, brothels, and the streets round it."],
 ["Ranks (tchinovnik)", "Civil servants held numbered ranks: titular councillor (Marmeladov), collegiate assessor, court councillor (Luzhin) and so on. The rank decided how one was addressed and how much one counted."],
 ["Yellow ticket", "The police ‘yellow ticket’ replaced a passport for women registered as prostitutes. Sonia lives by it."],
 ["Samovar, kvass", "The samovar is the urn for tea; kvass is a weak fermented drink made from bread."],
 ["Lazarus", "Sonia reads Raskolnikov the Gospel of John, chapter 11: Christ raises Lazarus from the dead after four days."],
 ["Nihilist, Fourierist", "Words of the 1860s. A ‘nihilist’ believes in no authority; Lebeziatnikov’s ‘progress’ and communes follow the French socialist Fourier."],
 ["Napoleon", "Raskolnikov’s theory divides men into ‘ordinary’ and ‘extraordinary’ ones, to whom the law does not apply, as it did not apply to Napoleon."],
 ["The Neva, Nikolaevsky bridge", "The great river of St Petersburg, crossed in the city by the Nikolaevsky (Annunciation) bridge; Raskolnikov’s walks take him to its banks and islands."],
 ["Translator’s notes", "Garnett’s three footnotes are left out of the text: ‘the great hour struck’ (3.V) means the emancipation of the serfs in 1861; the ‘Wanderers’ (4.V?) are a religious sect; one note remarks that Dostoevsky seems to forget it is after sunset (6.VI). Her preface is not part of the novel."],
]
GLOSS[2][0] = "Verst, pood, arshin"; GLOSS[-1][1] = ("Garnett’s three footnotes are left out of the text: the ‘great hour struck’ in Luzhin’s speech (2.V) means the emancipation of the serfs in 1861; the ‘Wanderers’ (6.II) are a religious sect; and a note in 6.VIII remarks that Dostoevsky seems to forget that it is already after sunset. Her preface is not part of the novel.")
B = {
 "slug": "crime-and-punishment", "prefix": "Crime_and_Punishment", "lang": "en", "title": "Crime and Punishment", "author": "Fyodor Dostoevsky", "author_ru": "Фёдор Достоевский",
 "year": 1866, "title_original": "Преступление и наказание", "toc_num_mm": 16,
 "publication_note": "first published in the monthly «The Russian Messenger» (Русский вестник), January to December 1866 (first book edition 1867, in six parts and an epilogue)",
 "source_note": ("Russian text from az.lib.ru (the novel in six parts with an epilogue, as printed in the Collected Works with G. M. Fridlender’s notes; the page does not name the edition), "
                 "with the editors’ translations of foreign phrases and page numbers removed and a few obvious scan errors corrected (listed in source_fixes.json). "
                 "English text: «Crime and Punishment», translated by Constance Garnett (1914), from Project Gutenberg, ebook #2554; public domain."),
 "translated_from": "the Russian original (existing English translation by Constance Garnett, 1914; Project Gutenberg #2554)",
 "translation_credit": {"translator": "Constance Garnett", "year": 1914, "work": "Crime and Punishment", "publisher": "William Heinemann, London (first edition of this translation, 1914)",
   "source": "Project Gutenberg ebook #2554", "gutenberg_id": 2554, "url": "https://www.gutenberg.org/ebooks/2554",
   "status": "public domain: the translator Constance Garnett (1861-1946) died in 1946, and Project Gutenberg gives the book as public domain in the USA; the year 1914 is the translation’s first publication date, which the Gutenberg file itself does not state",
   "edits": "typography only: line breaks joined, italics marks dropped, double hyphens made into em dashes, the translator’s preface and three footnotes left out of the text, and two of the five ‘*****’ breaks of the Gutenberg file kept where the Russian also has a break; Garnett’s spellings of names are kept; her English is not corrected"},
 "text_note": ("The English text is Constance Garnett’s translation (1914, public domain), kept as she wrote it. It is a complete reading of the novel, but Garnett softens or drops some words and short passages; "
               "the places found by the second readers are listed in the project’s differences list (140 entries). The Russian edition is Dostoevsky’s own text."),
 "parts": PARTS, "names": names, "art": ART, "figures": FIG, "art_alt": ALT, "glossary": GLOSS,
 "thumb_art": "p1_street_heat", "thumb_position": "50% 55%", "thumb_sub": "A NOVEL<br>AUDIOBOOK", "cover_bg": ["#1a1a22", "#6a5a3a"],
 "summary": "St Petersburg, a hot July: Rodion Raskolnikov, a penniless former student, believes that a few extraordinary men may step over the law, and acts on it. Dostoevsky’s great novel of 1866 follows him through fever, his love for Sonia, the cat-and-mouse talks with the examining magistrate Porfiry, and to confession and Siberia.",
 "site_description": ("“On an exceptionally hot evening early in July a young man came out of the garret in which he lodged…” Rodion Raskolnikov, a student too poor to study, has made up his mind to kill a vicious old pawnbroker and use her money to do good. "
   "After the deed, which Dostoevsky tells without a word of triumph, he is ill, haunted and drawn to the very people he must avoid: his devoted friend Razumihin, his mother and sister who have come to the capital for a marriage that is a sale, "
   "the drunken clerk Marmeladov and his daughter Sonia, who sells herself so that the children may eat, the magistrate Porfiry Petrovitch, who plays with him as a cat with a mouse, and the sinister Svidrigaïlov. "
   "Crime and Punishment (1866; six parts and an epilogue, 41 chapters, about 200,000 words in this English version) is Dostoevsky’s first of the great novels, a detective story turned inside out and a study of conscience and of a theory that cannot survive a living soul. "
   "English text by Constance Garnett (1914, public domain), set against the Russian original, which you can read in the Russian edition."),
 "tags": ["Dostoevsky", "Fyodor Dostoevsky", "Crime and Punishment", "Raskolnikov", "Sonia", "Russian literature", "classic literature", "novel", "19th century novel", "public domain", "Constance Garnett", "English translation"],
 "hashtags": "#Dostoevsky #CrimeAndPunishment #classicliterature #russianliterature #publicdomain #novel",
 "ru": {"title": "Преступление и наказание", "author": "Фёдор Достоевский", "names": names_ru,
   "note": "Роман 1866 года, полный текст: шесть частей и эпилог. Издание для чтения с иллюстрациями; Достоевский нумерует главы и не называет их, поэтому в содержании стоят номера частей и глав.",
   "source_note": "Текст с az.lib.ru (роман в шести частях с эпилогом, с примечаниями Г. М. Фридлендера; издание на странице не указано). Убраны редакторские переводы иностранных фраз, номера страниц и сноски; исправлено несколько явных опечаток распознавания (список в source_fixes.json).",
   "contents": "Содержание", "back": "О тексте", "small": "Текст романа находится в общественном достоянии. Иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
   "description": ("«В начале июля, в чрезвычайно жаркое время, под вечер, один молодой человек вышел из своей каморки…» Бедный бывший студент Родион Раскольников решает убить гадкую старуху-процентщицу и деньгами её сделать добро людям. "
     "После преступления он болен, преследуем и тянется к тем самым людям, которых должен избегать: к верному другу Разумихину, к матери и сестре, приехавшим ради брака-продажи, "
     "к пьяному чиновнику Мармеладову и его дочери Соне, к следователю Порфирию Петровичу, играющему с ним, как кошка с мышью, и к зловещему Свидригайлову. "
     "Роман Достоевского (1866) — детектив наизнанку и исследование совести и теории, которая не выдерживает встречи с живой душой."),
   "thumb_sub": "РОМАН<br>АУДИОКНИГА", "hashtags": "#Достоевский #Преступлениеинаказание #аудиокнига #русскаяклассика #общественноедостояние",
   "tags": ["Достоевский", "Фёдор Достоевский", "Преступление и наказание", "Раскольников", "Соня Мармеладова", "роман", "русская классика", "слушать книгу"]},
}
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json written:", len(PARTS), "parts")
