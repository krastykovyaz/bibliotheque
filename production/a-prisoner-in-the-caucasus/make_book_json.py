#!/usr/bin/env python3
"""book.json of "A Prisoner in the Caucasus" (site package: reading edition only, no voices, no video yet). Run from this folder after
build_inputs.py and make_art.py."""
import json
import make_art as A
KEYS = ["I", "II", "III", "IV", "V", "VI"]
NAMES = dict(zip(KEYS, ["The Road", "The Master", "The Dolls", "The Lie of the Land", "The First Escape", "The Pit"]))
NAMES_RU = dict(zip(KEYS, ["Дорога", "Хозяин", "Куклы", "Разведка", "Первый побег", "Яма"]))
ART = dict(zip(KEYS, ["1_road", "3_dina_water", "6_wheel", "8_lookout", "9_night", "13_pole"]))
T = json.load(open("translation_en.json", encoding="utf-8"))
RU = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
def n(part, start):
    return next(i for i, p in enumerate(T[part], 1) if p.startswith(start))
FIG = [  # part, English beginning of the paragraph the picture follows (the Russian has the same number), art, captions
 ("I", "One day he received", "2_letter", "A letter from home: his old mother wants to see him.", "Письмо из дома: старуха мать хочет повидать сына."),
 ("II", "'Wait a bit!'", "4_room", "Zhílin will not be frightened, and names his own price.", "Жилин не робеет и стоит на своём."),
 ("III", "In the morning, at daybreak", "5_doll", "Dina rocks the clay doll like a baby.", "Дина качает куклу, как ребёнка."),
 ("III", "He took it to pieces", "7_clock", "The broken clock ticks again.", "Сломанные часы снова идут."),
 ("V", "'It's a stag.", "10_deer", "“It's a stag. We were afraid of him, and he is afraid of us.”", "«Это олень. Мы его боимся, а он нас боится»."),
 ("V", "'No I won't go.", "11_carry", "It won't do to desert a comrade.", "Не годится товарища бросать."),
 ("VI", "He cleared out", "12_toys", "Clay toys for Dina, and cherries from above.", "Игрушки из глины для Дины, а сверху сыплются черешни."),
 ("VI", "Then the soldiers came running", "14_home", "Among friends at last.", "Наконец среди своих."),
]
ALT = {k: v[1] for k, v in A.REG.items()}
b = {
 "slug": "a-prisoner-in-the-caucasus", "prefix": "A_Prisoner_in_the_Caucasus", "lang": "en", "title": "A Prisoner in the Caucasus",
 "author": "Leo Tolstoy", "author_ru": "Лев Толстой", "year": 1872, "title_original": "Кавказский пленник",
 "publication_note": "a true story («быль») for children, 1872",
 "source_note": "English translation by Louise and Aylmer Maude (Twenty-Three Tales, 1906), from the transcription at marxists.org. A few phrases the translators left out were translated for this edition. Russian original: ru.wikisource.org, «Кавказский пленник (Толстой)».",
 "translated_from": "the Russian original, by Louise and Aylmer Maude",
 "parts": KEYS, "names": NAMES, "art": ART, "art_alt": ALT, "focus": {k: v[2] for k, v in A.REG.items()}, "fx": {k: v[3] for k, v in A.REG.items() if v[3]},
 "scenes": [],
 "figures": [{"part": p, "after": n(p, s), "art": a, "caption": c, "caption_ru": cr} for p, s, a, c, cr in FIG],
 "glossary": [
  ["Zhílin, Kostílin", "the names suit the men: they recall the Russian words for a sinew (wiry, tough) and a crutch."],
  ["Tartars", "in Tolstoy's time Russians used this word for the mountain peoples of the North Caucasus, who were Muslims."],
  ["Aoul", "a mountain village in the Caucasus."],
  ["Nogáy", "a man of the Nogai, one of the peoples of the North Caucasus."],
  ["Dzhigit", "a bold, skilful horseman; a brave fellow."],
  ["buza", "a thick drink made from millet."],
  ["Mullah", "a Muslim religious teacher who leads the prayers."],
  ["Hajji", "a man who has made the pilgrimage to Mecca."],
  ["Iván", "a very common Russian name; the villagers call every Russian by it."],
  ["ruble", "the Russian unit of money."],
  ["Cossacks", "free horsemen who served as soldiers and guarded the borders."]],
 "thumb_art": "3_dina_water",
 "cover_bg": ["#ffe6c0", "#fff6e0"],
 "kids": True,
 "summary": "The Russian officer Zhílin is captured in the mountains of the Caucasus and held for ransom. Clever with his hands and brave at heart, he wins the friendship of his captor's young daughter Dina and plans his escape. Leo Tolstoy's true story for children.",
 "site_description": "On his way home to see his old mother, the Russian officer Zhílin is taken prisoner in the mountains and held for ransom. He mends clocks, models clay dolls for his captor's little daughter Dina, and watches for a chance to escape, without leaving his weaker comrade behind. Leo Tolstoy's true story of 1872 for children, in the Maudes' English translation, with a free illustrated PDF.",
 "tags": ["Tolstoy", "Leo Tolstoy", "A Prisoner in the Caucasus", "short story", "story for kids", "Russian literature", "school reading", "public domain"],
 "hashtags": "#kidsstory #Tolstoy #Russianliterature #publicdomain",
 "text_note": "",
 "ru": {"title": "Кавказский пленник", "author": "Лев Толстой", "names": NAMES_RU,
  "note": "Быль Льва Толстого (1872) в издании для детей и семейного чтения, с иллюстрациями.",
  "source_note": "Текст с ru.wikisource.org, страница «Кавказский пленник (Толстой)», без редакторских сносок.",
  "contents": "Содержание", "back": "О тексте",
  "description": "Офицер Жилин едет домой к старой матери и попадает в плен в кавказских горах. Он чинит часы, лепит кукол для хозяйской дочки Дины и ищет случая бежать, не бросая товарища. Быль Льва Толстого (1872) для детей, с иллюстрациями и бесплатным PDF.",
  "hashtags": "#рассказдлядетей #длядетей #КавказскийПленник #Толстой #русскаялитература",
  "tags": ["Толстой", "Лев Толстой", "Кавказский пленник", "рассказы Толстого для детей", "быль", "школьная программа", "русская литература"]},
}
for f in b["figures"]:
    print(f["art"], "|", T[f["part"]][f["after"] - 1][:60], "|", RU[f["part"]][f["after"] - 1][:60])
json.dump(b, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
