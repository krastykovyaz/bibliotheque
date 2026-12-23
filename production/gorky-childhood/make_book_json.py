#!/usr/bin/env python3
"""Writes book.json (reading edition only: no voice scripts, no video scenes). Pictures and captions come from make_art.py."""
import json
from make_art import ART
RU = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json"))}
EN = json.load(open("translation_en.json"))
K = list(RU)
assert all(len(RU[k]) == len(EN[k]) and all(EN[k]) for k in K)
NAMES = {
 "I": ("My father's death and the Volga", "Смерть отца. На Волге"),
 "II": ("In grandfather's house", "В доме деда"),
 "III": ("Tsiganok", "Цыганок"),
 "IV": ("Fire in the dye-works", "Пожар. Бабушка"),
 "V": ("Letters and grandfather's tales", "Грамота и дедовы рассказы"),
 "VI": ("A night of broken windows", "Осада"),
 "VII": ("Two Gods", "Два бога"),
 "VIII": ("“Good-business”", "Хорошее Дело"),
 "IX": ("Uncle Peter and the colonel's boys", "Дядя Петр. Барчуки"),
 "X": ("Mother comes home", "Возвращение матери"),
 "XI": ("How father and mother married", "Как женился отец"),
 "XII": ("School and the stepfather", "Школа и отчим"),
 "XIII": ("Into the world", "В люди"),
}
OPEN = {v[1]: n for n, v in ART.items() if v[2]}
FIG = [{"part": v[1], "after": v[3] + 1, "art": n, "caption": v[5], "caption_ru": v[6]} for n, v in ART.items() if not v[2]]
assert len(OPEN) == 13 and all(0 < f["after"] <= len(RU[f["part"]]) for f in FIG)
ALT = {n: v[4] for n, v in ART.items()}
ALT["cover"] = "My Childhood: a stout grandmother in black and a small boy by the Volga at sunset"
GLOSS = [
 ["Nijni, Nijni-Novgorod", "the great trading town where the Volga and the Oka meet; the boy grows up there."],
 ["Jaakov, Tsiganok", "the 1915 translation’s spelling of Yakov and Tsyganok (“the little gypsy”, a nickname)."],
 ["Alexei, Lexei, Lenka", "forms of the boy’s own name, Aleksei: Gorky was born Aleksei Peshkov."],
 ["dye-works", "grandfather’s trade: dyeing cloth in large vats."],
 ["icon", "a sacred picture; a small lamp burns before the icons in a corner of the room."],
 ["samovar", "the Russian urn for boiling water for tea."],
 ["Az, Buki, Viedi", "the old names of the first letters of the Church Slavonic alphabet."],
 ["rouble, kopeck", "a rouble is a hundred kopecks."],
 ["pood, verst", "a pood is about 16 kilograms (36 pounds); a verst is a little more than a kilometre."],
 ["kvass", "a mildly fermented drink made from rye bread."],
]
RU_SOURCE = ("Русский текст с ru.wikisource.org («Детство», главы I–XIII) по изданию: М. Горький. Полное собрание сочинений. Художественные произведения. Т. 15. М.: Наука, 1972. "
             "Текст не менялся: убраны только вики-разметка и два служебных заголовка «Примечания»; авторские сноски поставлены отдельными абзацами. С печатным изданием текст не сверялся.")
SOURCE = ("Russian text from ru.wikisource.org («Детство», chapters I–XIII), which gives as its source M. Gorky, Complete Works, vol. 15, Moscow: Nauka, 1972; it was not compared with a printed copy. "
          "English: “My Childhood” (New York: The Century Co., 1915), translator not named in the scan used (archive.org, mychildhood00gorkiala). The text is from an optical scan and was corrected chapter by chapter against the Russian, "
          "with page images consulted only at doubtful places. It was revised for this edition: several hundred sentences were replaced or rearranged where they departed in meaning or order from the Russian, and missing sentences and passages were translated anew by the makers of this edition (with an AI model). "
          "The edition’s misprinted family name “Kashmirin” is given as Kashirin.")
B = {
 "slug": "gorky-childhood", "prefix": "My_Childhood", "lang": "en", "title": "My Childhood", "author": "Maxim Gorky", "author_ru": "Максим Горький", "year": 1913, "title_original": "Детство",
 "publication_note": "serialised in the newspaper «Русское слово», 1913–1914",
 "source_note": SOURCE,
 "translation_credit": {"translator": "not named", "year": 1915, "publisher": "The Century Co., New York", "url": "https://archive.org/details/mychildhood00gorkiala",
   "status": "published in the United States in 1915, so in the public domain there",
   "revised": "OCR corrected; mistranslations replaced and omissions filled for this edition (see review/differences_all.json)",
   "unverified": "Page images were consulted only at doubtful places; the revision was not checked by a human reader."},
 "translated_from": "the Russian original, in the 1915 Century Co. translation, revised for this edition",
 "parts": K, "names": {k: NAMES[k][0] for k in K}, "art": OPEN, "art_alt": ALT, "art_desc": ALT, "figures": FIG, "toc_num_mm": 14,
 "glossary": GLOSS, "thumb_art": "on_the_volga", "thumb_position": "50% 50%", "thumb_sub": "A MEMOIR", "cover_bg": ["#14203c", "#241a26"],
 "summary": "After his father’s death a small boy is taken to live in his grandfather’s violent household at Nizhny Novgorod, where his grandmother’s tales and kindness keep him whole. The first book of Gorky’s autobiographical trilogy.",
 "site_description": ("The father lies dead on the floor, and the boy Alyosha travels up the Volga to his grandfather’s house: a dye-works, two quarrelling uncles, beatings, fires and drunken nights. Against all of it stands his grandmother, huge, gentle and full of songs, prayers and tales. "
                      "Around them pass the dancing foundling Tsiganok, blind Gregory, the strange lodger called “Good-business”, and the boy’s restless mother. Gorky’s account of his own early years, first published in 1913, is the first book of the trilogy continued in “In the World” and “My Universities”. Fully illustrated, with the Russian text."),
 "tags": ["Gorky", "Maxim Gorky", "My Childhood", "Detstvo", "Russian literature", "classic literature", "autobiography", "memoir", "Volga", "public domain"],
 "hashtags": "#Gorky #MyChildhood #classicliterature #Russianliterature #publicdomain",
 "text_note": "The 1915 English translation (translator not named), aligned paragraph for paragraph with Gorky’s Russian text, corrected and revised for this edition; missing passages translated anew.",
 "ru": {"title": "Детство", "author": "Максим Горький", "names": {k: NAMES[k][1] for k in K},
   "note": "Полный текст повести в тринадцати главах. Издание с иллюстрациями; есть английский перевод.",
   "source_note": RU_SOURCE + " Названия глав и иллюстрации сделаны для этого издания.",
   "contents": "Содержание", "back": "О тексте",
   "small": "Текст повести находится в общественном достоянии. Названия глав и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
   "description": "После смерти отца мальчик попадает в дом деда-красильщика в Нижнем Новгороде, где рядом с жестокостью живут бабушкина доброта и ее сказки. Первая часть автобиографической трилогии Горького.",
   "figure_captions": "подписи под рисунками"},
}
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(OPEN), "openers", len(FIG), "figures")
