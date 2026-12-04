import json
from stories_data import PARTS, CAP, GLOSSARY, STORIES
import ush_kit, pics1, pics2, pics3
from ush_kit import REG
sc = json.load(open("scenes.json")); figs = json.load(open("figures.json"))
used = []
for s in sc:
    if s["art"] not in used: used.append(s["art"])
assert set(used) == set(REG), set(REG) ^ set(used)
ALT = {n: REG[n][1] for n in used}; FOCUS = {n: REG[n][2] for n in used}; FX = {n: REG[n][3] for n in used if REG[n][3]}
NAMES = {k: v[0] for k, v in PARTS.items()}; NAMES_RU = {k: v[1] for k, v in PARTS.items()}
ART = {}
for st in STORIES:
    ART.setdefault(st[1], st[4][-1])
FIG = [{"part": f["part"], "after": f["after"], "art": f["art"], "caption": CAP[f["art"]][0], "caption_ru": CAP[f["art"]][1]} for f in figs]
pages = ", ".join("«" + s[3] + "»" for s in STORIES)
b = {
 "slug": "ushinsky-stories", "prefix": "Ushinsky_Stories", "lang": "en", "title": "The Stories of Ushinsky",
 "author": "Konstantin Ushinsky", "author_ru": "Константин Ушинский", "year": 1864, "title_original": "Рассказы Ушинского",
 "publication_note": "24 short stories and fables for small children, from Ushinsky's children's readers of the 1860s",
 "source_note": "Texts from ru.wikisource.org, category «Проза Константина Дмитриевича Ушинского» (24 pages, each named «Title (Ушинский)»); the pages name the 1949 Collected Works, vol. 6, and the sites «Хранители сказок» (hobbitaniya.ru) and «Планета сказок» as their sources. Some tales (The Turnip, The Fox and the Crane, The Wind and the Sun) are Ushinsky's retellings of folk tales and of Aesop.",
 "translated_from": "the Russian original",
 "parts": list(NAMES), "names": NAMES, "art": ART, "art_alt": ALT, "focus": FOCUS, "fx": FX, "scenes": sc, "figures": FIG, "glossary": GLOSSARY,
 "thumb_art": "06_petushok", "thumb_position": "12% 50%", "thumb_sub": "STORIES FOR CHILDREN<br>FULL-CAST AUDIOBOOK",
 "cover_bg": ["#bfe4f6", "#fff2d6"], "kids": True,
 "summary": "Twenty-four of Konstantin Ushinsky's best-loved short stories and fables for small children: a sly cat, a rooster who keeps the peace, a fox and a crane, a goose who boasts, bees looking for the first flower, a shirt that grows in a field, and the faithful horse who rang the town bell. Gentle, funny, and made for listening together.",
 "site_description": "Twenty-four short tales and fables by Konstantin Ushinsky (1823-1871), the teacher who wrote the first Russian readers for children, told in a full-cast English audiobook with a free illustrated PDF. In the farmyard we meet Vaska the cat, Peter the rooster and a hen who hatches a duckling; in the tales and fables a fox invites a crane to dinner and a turnip will not come out of the ground; through the year the bees look for the first flower and Tanya learns how a shirt grows in a field; and in the last part we hear about the Wind and the Sun, the two ploughs, the children in the grove, and the blind horse Catch-the-Wind who rang the town bell. For children and for listening together.",
 "tags": ["Ushinsky", "Konstantin Ushinsky", "The Stories of Ushinsky", "Russian fairy tales for kids", "fables for children", "bedtime stories", "story for kids", "children's audiobook", "audiobook", "full cast audiobook", "Russian literature", "public domain", "English audiobook", "The Turnip", "The Fox and the Crane", "The Wind and the Sun"],
 "hashtags": "#kidsstory #bedtimestory #audiobook #Ushinsky #fables #publicdomain",
 "playlist": "PLVuswr3XMg9E", "text_note": "",
 "ru": {"title": "Рассказы Ушинского", "author": "Константин Ушинский", "names": NAMES_RU,
  "note": "Двадцать четыре коротких рассказа и басни К. Д. Ушинского для малышей, в издании для чтения вслух, с иллюстрациями.",
  "source_note": "Тексты с ru.wikisource.org, категория «Проза Константина Дмитриевича Ушинского» (24 страницы вида «Название (Ушинский)»); источники, указанные на страницах: Собрание сочинений, т. 6 (1949), сайты «Хранители сказок» и «Планета сказок». Некоторые сказки (Репка, Лиса и журавль, Ветер и солнце) — пересказы Ушинского народных сказок и Эзопа.",
  "contents": "Содержание", "back": "О тексте",
  "small": "Тексты находятся в общественном достоянии. Названия частей, подписи и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
  "description": "Двадцать четыре коротких рассказа и басни Константина Ушинского для самых маленьких: хитрый кот Васька, петушок, который мирит семью, лиса и журавль, хвастливый гусь, пчёлки в поисках первого цветка, рубашка, которая выросла в поле, и верный конь, позвонивший в вечевой колокол. Добрые, весёлые, чтобы слушать вместе с детьми.",
  "hashtags": "#сказкадлядетей #аудиокнига #длядетей #Ушинский #басни #русскаялитература",
  "thumb_sub": "РАССКАЗЫ ДЛЯ ДЕТЕЙ<br>АУДИОКНИГА",
  "tags": ["Ушинский", "Константин Ушинский", "Рассказы Ушинского", "рассказы для детей", "басни для детей", "сказки Ушинского", "Репка", "Слепая лошадь", "Дети в роще", "аудиосказка", "аудиокнига для детей", "слушать сказки", "русская литература"]},
 "shot_seconds": 15,
}
json.dump(b, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(len(sc), "scenes;", len(FIG), "figures;", len(ART), "openings;", sorted(FX.items()))
