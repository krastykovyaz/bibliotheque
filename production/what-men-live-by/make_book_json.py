#!/usr/bin/env python3
"""Writes book.json from scenes.json (build_inputs.py) and the picture list in make_art.py. Run after both."""
import json
import make_art as A

scenes = json.load(open("scenes.json"))
source = json.load(open("source_clean.json", encoding="utf-8"))
NAMES = {"I": "The Man by the Chapel", "II": "The Road Home", "III": "Matryona Waits", "IV": "The Last Crust", "V": "A New Workman",
         "VI": "Boots for a Gentleman", "VII": "The Soft Slippers", "VIII": "The Two Little Girls", "IX": "Marya's Story",
         "X": "The Light", "XI": "Three Words", "XII": "What Men Live By"}
NAMES_RU = {"I": "Человек у часовни", "II": "Дорога домой", "III": "Матрена ждет", "IV": "Последняя краюшка", "V": "Новый работник",
            "VI": "Сапоги для барина", "VII": "Босовики", "VIII": "Две девочки", "IX": "Рассказ Марьи", "X": "Свет", "XI": "Три слова",
            "XII": "Чем люди живы"}
ART = {"I": "01_cobbler", "II": "06_coat", "III": "08_bread", "IV": "12_stranger", "V": "15_morning", "VI": "17_sleigh", "VII": "22_cutting",
       "VIII": "24_window", "IX": "27_marya", "X": "29_light", "XI": "33_coldchapel", "XII": "35_ascend"}
FIG = [  # part, after paragraph (in part I the eight verses of the epigraph count), art, English caption, Russian caption
 ("I", 15, "03_road", "Semyon talks to himself all the way home.", "Всю дорогу Семен разговаривает сам с собой."),
 ("I", 18, "04_chapel", "Something white behind the chapel.", "За часовней что-то белеется."),
 ("II", 21, "07_walking", "“Come home with me.”", "«Пойдем ко мне в дом»."),
 ("III", 4, "09_sewing", "Matryona waits for her husband.", "Матрена ждет мужа."),
 ("III", 17, "11_scolding", "Matryona is very angry.", "Матрена сердится."),
 ("IV", 11, "13_supper", "The stranger smiles for the first time.", "Странник в первый раз улыбнулся."),
 ("V", 12, "16_thread", "Mikhaila learns the shoemaker's trade.", "Михайла учится сапожному делу."),
 ("VI", 3, "18_gentleman", "A gentleman who fills half the hut.", "Барин занял весь угол."),
 ("VI", 37, "20_corner", "Mikhaila sees what no one else can see.", "Михайла видит то, чего не видят другие."),
 ("VII", 18, "23_lad", "Boots are not needed any more.", "Сапоги больше не нужны."),
 ("VIII", 10, "25_girls", "Two little sisters, as like as two peas.", "Две девочки, одна в одну."),
 ("IX", 3, "28_neighbour", "Marya fed all three as if they were her own.", "Марья выкормила всех троих."),
 ("X", 11, "31_mother", "“Let me stay with my children.”", "«Дай мне самой детей вспоить, вскормить»."),
 ("XI", 6, "34_twins", "A stranger's love brought them up.", "Их вырастила любовь чужой женщины."),
 ("XII", 8, "36_after", "The hut is just as it was.", "Изба стоит по-прежнему."),
]
b = {
 "slug": "what-men-live-by", "prefix": "What_Men_Live_By", "lang": "en", "title": "What Men Live By",
 "author": "Leo Tolstoy", "author_ru": "Лев Толстой", "year": 1881, "title_original": "Чем люди живы",
 "publication_note": "first published in 1881 in the children's magazine Detsky Otdykh, No. 12",
 "source_note": "Russian text from ru.wikisource.org, after L. N. Tolstoy, Collected Works in 22 volumes (Moscow, 1982), volume 10. Newly translated for this edition; the pictures were made for it, and the chapter titles are ours.",
 "translated_from": "the Russian original",
 "epigraph": 8,
 "parts": list(NAMES), "names": NAMES, "art": ART,
 "art_alt": {n: v[1] for n, v in A.REG.items()},
 "figures": [{"part": p, "after": a, "art": n, "caption": c, "caption_ru": cr} for p, a, n, c, cr in FIG],
 "scenes": scenes,
 "focus": {n: v[2] for n, v in A.REG.items()},
 "fx": {n: v[3] for n, v in A.REG.items() if v[3]},
 "shot_seconds": 20,
 "glossary": [
  ["Semyon, Syoma", "the shoemaker; Syoma is the short, homely form of his name."],
  ["Mikhaila", "the everyday village way of saying Mikhail, that is, Michael."],
  ["rouble, kopeck", "Russian money: a hundred kopecks make a rouble."],
  ["kaftan", "a long coat of thick cloth."],
  ["felt boots", "warm winter boots pressed from wool."],
  ["nankeen", "a strong cotton cloth."],
  ["kvass", "a drink made from rye bread."],
  ["sleeping shelf", "wide boards under the ceiling, a warm place to sleep, like the top of the big stove."],
  ["your honour, your worship", "respectful ways of speaking to someone of higher rank."],
  ["vershok", "an old measure, a little under two inches."],
  ["vamps", "the front parts of boots."],
  ["welted, turned", "two ways of joining a shoe to its sole."],
  ["soft slippers", "in Russian “bosoviki”: light shoes without hard soles, put on the dead."],
  ["bidden us all live long", "an old, gentle way of saying that someone has died."],
  ["wax in my candle", "all that she lives for."]],
 "thumb_art": "06_coat", "thumb_position": "56% 50%", "thumb_sub": "A TALE FOR THE WHOLE FAMILY<br>FULL-CAST AUDIOBOOK",
 "cover_bg": ["#232a5c", "#cfd8f4"],
 "summary": "A poor shoemaker, who went out to buy sheepskins for a winter coat, finds a man sitting naked in the frost, gives him his own kaftan and takes him home. Leo Tolstoy's tale about kindness, for reading and listening together.",
 "site_description": "Semyon the shoemaker has no house of his own and one winter coat to share with his wife. On the way home he finds a young man freezing behind a roadside chapel, wraps him in his kaftan and brings him home. The stranger, Mikhaila, becomes the finest workman in the district, says little, and in six years smiles only three times. Leo Tolstoy's tale of 1881, complete with its epigraph from the First Epistle of John, newly translated and with many illustrations, for the whole family.",
 "tags": ["Tolstoy", "Leo Tolstoy", "What Men Live By", "Tolstoy short stories", "angel story", "Christmas story", "family audiobook", "audiobook", "full cast audiobook", "Russian literature", "parable", "public domain", "English audiobook"],
 "hashtags": "#Tolstoy #WhatMenLiveBy #audiobook #familyreading #publicdomain",
 "ru": {
  "title": "Чем люди живы", "author": "Лев Толстой", "names": NAMES_RU,
  "note": "Рассказ для семейного чтения. Издание с иллюстрациями.",
  "source_note": "Текст с ru.wikisource.org по изданию: Толстой Л. Н. Собрание сочинений в 22 томах. М.: Художественная литература, 1982, том 10. Названия глав и иллюстрации сделаны для этого издания.",
  "contents": "Содержание", "back": "О тексте",
  "small": "Текст рассказа находится в общественном достоянии. Иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
  "description": "Бедный сапожник Семен пошел купить овчин на шубу, а встретил у часовни замерзающего человека, отдал ему свой кафтан и привел домой. Рассказ Льва Толстого (1881) о доброте и любви, с эпиграфом из Первого послания Иоанна. Чтобы читать и слушать всей семьей.",
  "thumb_sub": "РАССКАЗ ДЛЯ ВСЕЙ СЕМЬИ<br>АУДИОКНИГА",
  "hashtags": "#ЧемЛюдиЖивы #Толстой #аудиокнига #семейноечтение #русскаяклассика",
  "tags": ["Толстой", "Лев Толстой", "Чем люди живы", "Чем люди живы слушать", "рассказы Толстого", "аудиокнига для всей семьи", "притча об ангеле", "рождественский рассказ", "слушать рассказ", "внеклассное чтение", "русская классика"]}}
json.dump(b, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)

# checks
cnt = {x["part"]: len(x["paragraphs"]) for x in source}
for f in b["figures"]:
    assert f["after"] <= cnt[f["part"]], f
used = set(ART.values()) | {f["art"] for f in b["figures"]} | {s["art"] for s in scenes}
assert used <= set(A.REG)
print("book.json:", len(ART), "opening pictures,", len(b["figures"]), "figures,", len(scenes), "video scenes,", len(A.REG), "pictures, unused:", set(A.REG) - used)
