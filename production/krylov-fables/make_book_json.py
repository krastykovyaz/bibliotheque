#!/usr/bin/env python3
"""Writes book.json for "Krylov's Fables for Children". Run build_inputs.py first (scenes.json, figures.json)."""
import json
from fables_data import F, PARTS
import krylov_kit as K, kpics1, kpics2, kpics3
sc = json.load(open("scenes.json")); figs = json.load(open("figures.json"))
used = []
for s in sc:
    if s["art"] not in used: used.append(s["art"])
assert set(used) == set(K.REG), set(K.REG) ^ set(used)
ALT = {n: K.REG[n][1] for n in used}; FOCUS = {n: K.REG[n][2] for n in used}; FX = {n: K.REG[n][3] for n in used if K.REG[n][3]}
NAMES = {k: v[0] for k, v in PARTS.items()}; NAMES_RU = {k: v[1] for k, v in PARTS.items()}
ART = {}
for f in F: ART.setdefault(f["part"], f["art"])
CAP = {f["art"]: (f["cap"], f["cap_ru"]) for f in F}
FIG = [{"part": f["part"], "after": f["after"], "art": f["art"], "caption": CAP[f["art"]][0], "caption_ru": CAP[f["art"]][1]} for f in figs]
GLOSS = [
 ["fable", "a short story, often in verse, in which animals act like people; at the end there is a lesson, called the moral."],
 ["moral", "the lesson at the end of a fable. Krylov usually puts it in two or three lines, at the beginning or at the end."],
 ["Krylov", "Ivan Krylov (say KRIH-lov), 1769-1844, the most loved fable writer in Russia; he took some of his stories from Aesop and La Fontaine and made them Russian."],
 ["Pug", "a small, flat-faced dog with a curly tail, a lapdog."],
 ["Crane", "a very tall bird with long legs and a long neck and beak."],
 ["Nightingale", "a small brown bird that sings beautifully, mostly at dusk and dawn."],
 ["quartet", "a piece of music for four players, or the four players themselves. A string quartet needs two fiddles, an alto and a bass."],
 ["casket", "a small, beautiful box for treasures, with a lid and a catch."],
 ["ox", "a big, strong farm animal like a bull, used to pull ploughs and carts."],
 ["Museum of Curiosities", "in the fable, the Kunstkamera, a museum in St Petersburg, full of rare animals, insects, and strange things."],
 ["Bruin", "an old, friendly name for a bear in stories."],
 ["breeze", "a light, soft wind. Krylov's Russian word, zephyr, was the name of the gentle west wind."],
 ["spruce", "a tall evergreen tree with needles, like a Christmas tree."]]
pages = ", ".join("«" + f["ru"] + "»" for f in F)
b = {
 "slug": "krylov-fables", "prefix": "Krylov_Fables", "lang": "en", "title": "Fables for Children",
 "author": "Ivan Krylov", "author_ru": "Иван Крылов", "year": 1809, "title_original": "Басни",
 "publication_note": "23 fables in verse chosen for small children from Krylov's nine books of fables (1809-1843)",
 "source_note": "Texts from ru.wikisource.org, pages named «Title (Крылов)» (23 pages), after I. A. Krylov, Works in two volumes (Moscow, Goslitizdat, 1955) and Complete Works (1945-1946, 1946); the spelling of each page is kept as it stands there. The fables «The Dragonfly and the Ant» and «The Wolf and the Crane» go back to Aesop and La Fontaine; Krylov retold them in his own way.",
 "translated_from": "the Russian original",
 "parts": list(NAMES), "names": NAMES, "art": ART, "art_alt": ALT, "focus": FOCUS, "fx": FX, "scenes": sc, "figures": FIG, "glossary": GLOSS,
 "thumb_art": "01_crow_fox", "thumb_position": "50% 60%", "thumb_sub": "23 FABLES IN VERSE<br>FULL-CAST AUDIOBOOK",
 "cover_bg": ["#bfe4f6", "#fff2d6"], "kids": True,
 "summary": "Twenty-three of Ivan Krylov's best-loved fables, in verse, for small children: the crow and the cheese, the dragonfly and the ant, the quartet of the monkey, the donkey, the goat and the bear, the elephant and the pug, and many more. Each little animal story ends with a moral. For listening together.",
 "site_description": "Twenty-three fables of Ivan Krylov (1769-1844), the Russian fable writer every child knows, in a full-cast English audiobook with a free illustrated PDF. A fox flatters a crow into dropping her cheese; a hungry fox decides the grapes are sour; a monkey tries on glasses upside down; a pug barks at an elephant; four musicians cannot find the right seats for their quartet; a swan, a pike and a crab pull a cart in three directions; and a clever mechanic cannot open a casket that opens quite simply. Four parts, with a picture for every fable. Each ends with its moral. For children and for listening together.",
 "tags": ["Krylov", "Ivan Krylov", "Krylov fables", "fables for children", "Russian fables", "The Crow and the Fox", "The Dragonfly and the Ant", "The Quartet", "The Elephant and the Pug", "bedtime stories", "story for kids", "children's audiobook", "audiobook", "full cast audiobook", "Russian literature", "public domain", "English audiobook"],
 "hashtags": "#kidsstory #bedtimestory #audiobook #Krylov #fables #publicdomain",
 "playlist": "PLVuswr3XMg9E",
 "text_note": "English verse written for children from the Russian original: a free rendering that keeps each story, its animals and its moral, but not the rhymes of the original; a few harsh moments (the wolf's threats, the frog's end, the lion's cage) are told more gently.",
 "ru": {"title": "Басни для детей", "author": "Иван Крылов", "names": NAMES_RU,
  "note": "Двадцать три басни Ивана Андреевича Крылова для малышей, в издании для чтения вслух, с иллюстрациями.",
  "source_note": "Тексты с ru.wikisource.org, страницы вида «Название (Крылов)» (23 страницы), по изданиям: И. А. Крылов. Сочинения в двух томах (М.: ГИХЛ, 1955), Полное собрание сочинений (1945—1946, 1946); орфография каждой страницы сохранена как на сайте. Басни «Стрекоза и Муравей» и «Волк и Журавль» восходят к Эзопу и Лафонтену.",
  "contents": "Содержание", "back": "О тексте",
  "small": "Тексты находятся в общественном достоянии. Названия частей, подписи и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
  "description": "Двадцать три басни Ивана Андреевича Крылова для самых маленьких: ворона и лисица с кусочком сыра, стрекоза и муравей, квартет из мартышки, осла, козла и косолапого Мишки, слон и моська и другие. В конце каждой басни есть мораль. Чтобы слушать вместе с детьми.",
  "hashtags": "#басни #аудиокнига #длядетей #Крылов #русскаялитература #сказкадлядетей",
  "thumb_sub": "23 БАСНИ В СТИХАХ<br>АУДИОКНИГА",
  "tags": ["Крылов", "Иван Крылов", "басни Крылова", "басни для детей", "Ворона и Лисица", "Стрекоза и Муравей", "Квартет", "Слон и Моська", "аудиокнига для детей", "слушать басни", "русская литература"]},
 "shot_seconds": 15,
}
json.dump(b, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(len(sc), "scenes;", len(FIG), "figures;", len(ART), "openings;", sorted(FX))
