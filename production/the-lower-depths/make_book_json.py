#!/usr/bin/env python3
"""Writes book.json (run after build_inputs.py and make_art_depths.py)."""
import json, os
plan = json.load(open("scenes_plan.json"))
old = json.load(open("book.json", encoding="utf-8")) if os.path.exists("book.json") else {}
b = {
 "slug": "the-lower-depths", "prefix": "The_Lower_Depths", "lang": "en", "title": "The Lower Depths", "author": "Maxim Gorky",
 "author_ru": "Максим Горький", "year": 1902, "title_original": "На дне",
 "publication_note": "a play in four acts, written 1902, first staged by the Moscow Art Theatre on 31 December 1902",
 "dedication": "Dedicated by Gorky to Konstantin Petrovich Pyatnitsky",
 "source_note": "Russian text from ru.wikisource.org (the page «На дне (Горький)/ИС 1986», after M. Gorky, Selected Works, Moscow, 1986, pp. 890–951). English text: Jenny Covan's translation (Brentano's, New York, 1922, edited by Oliver M. Sayler), Project Gutenberg ebook #52468, public domain in the United States.",
 "translated_from": "the Russian original, in the English translation by Jenny Covan (1922)",
 "translation_credit": {"translator": "Jenny Covan", "year": 1922, "editor": "Oliver M. Sayler", "publisher": "Brentano's, New York", "source": "Project Gutenberg", "gutenberg_id": 52468,
                        "url": "https://www.gutenberg.org/ebooks/52468", "rights": "Published in the United States in 1922 (copyright notice: Morris Gest); in the public domain in the United States. The Russian original is by Maxim Gorky (died 1936)."},
 "parts": ["I", "II", "III", "IV"],
 "names": {"I": "The Cellar", "II": "Evening", "III": "The Waste", "IV": "Night"},
 "art": {"I": "1_cellar", "II": "2_cards", "III": "3_waste", "IV": "4_night"},
 "scenes": plan["scenes"], "art_alt": plan["art_alt"], "focus": plan["focus"], "fx": plan["fx"],
 "music": "quiet",
 "episodes": [
  {"title": "The Pilgrim Comes to the Cellar", "from_part": "I", "to_part": "II", "thumb_art": "2_cards",
   "blurb": "Acts one and two. A spring morning in a cellar full of lodgers: a locksmith, a thief, a baron who has lost everything, an actor who has lost his name, a dying woman. Into this place walks an old pilgrim, Luka, who has a kind word for everyone, and by evening the cellar is arguing about truth, pity and God.",
   "title_ru": "Странник приходит в ночлежку",
   "blurb_ru": "Первое и второе действия. Весеннее утро в подвале, где живут слесарь, вор, разорившийся барон, актёр, забывший своё имя, умирающая женщина. В ночлежку приходит старик странник Лука, у него для каждого есть доброе слово, и к вечеру весь подвал спорит о правде, жалости и Боге."},
  {"title": "The Waste and the Last Night", "from_part": "III", "to_part": "IV", "thumb_art": "3_waste",
   "blurb": "Acts three and four. In the waste ground behind the house the quarrels of the lodging-house come to a head, and a night of shouting, fighting and a sudden death changes everyone. In the last act the cellar is back as it was, without Luka, and its people say what they believe about man.",
   "title_ru": "Пустырь и последняя ночь",
   "blurb_ru": "Третье и четвёртое действия. На пустыре за домом ссоры ночлежки доходят до крайности, и ночь с криками, дракой и внезапной смертью меняет всех. В последнем действии подвал такой же, как в начале, но Луки в нём уже нет, и обитатели говорят о том, во что верят."}],
 "glossary": [
  ["night lodging", "a cheap shelter where the poorest paid a few kopecks a night for a bunk; Gorky's original title «На дне» means literally “At the Bottom”."],
  ["Luka", "the pilgrim (in Russian strannik): a wanderer on foot from shrine to shrine, living on alms and hospitality, expected to bring comfort and a blessing."],
  ["the Baron", "a ruined nobleman; in the play it is both his old rank and a name the others tease him with."],
  ["kopeck, ruble", "a ruble is a hundred kopecks; a bunk in the cellar costs the lodger a couple of rubles a month, a glass of vodka a few kopecks."],
  ["passport", "every Russian needed an internal passport to live anywhere; without one a man could be arrested, so “having no papers” marks the lowest rank of all."],
  ["Miedviedieff", "a policeman (in Russian gorodovoy), uncle of the two sisters; he is proud of hoping to become a sergeant."],
  ["Siberia", "exile and hard labour; the threat that hangs over every thief in the cellar."],
  ["Kvashnya", "sells pelmeni, small meat dumplings, in the market; her name comes from kvashnya, a dough tub."],
  ["Hamlet, Ophelia", "the Actor quotes the tragedy, “Ophelia, remember me in thy prayers”, the only role he still remembers."],
  ["Béranger", "Pierre-Jean de Béranger (1780–1857), the French songwriter loved in Russia; the Actor half-remembers lines of his verse."],
  ["Sicambrian", "an old Germanic tribe of Roman times; Satine uses it as a mocking, bookish word for a proud barbarian, a leftover of an education he once had."],
  ["the Waste", "the strip of rubbish-strewn ground behind the lodging house where Act Three takes place."],
  ["the Tartar", "a Muslim porter who is called “Prince” by the lodgers; he prays on his bunk and speaks of the Koran and Mohammed."]],
 "thumb_art": "2_cards", "thumb_position": "40% 50%", "thumb_sub": "A PLAY IN FOUR ACTS<br>FULL-CAST AUDIOBOOK", "cover_bg": ["#2a2a36", "#16161e"],
 "summary": "A cellar full of the lost: a thief, a locksmith, a ruined baron, a drunken actor, a dying woman, and an old pilgrim who comforts them all. Gorky's 1902 play in four acts, in a full-cast English audiobook.",
 "site_description": "In a basement night lodging in Russia in 1902, a locksmith, a thief, a ruined baron, a drunken actor, a fallen girl and a dying woman have nothing but each other. When the old pilgrim Luka arrives with a kind word and a story of a better life for everyone, the cellar begins to argue about truth, pity and what a person is. Maxim Gorky's play, first staged by the Moscow Art Theatre in 1902, in Jenny Covan's English translation. Full cast, four acts.",
 "tags": ["Gorky", "Maxim Gorky", "The Lower Depths", "Na dne", "audiobook", "full cast audiobook", "play", "radio play", "classic literature", "Russian literature", "drama", "public domain", "English audiobook"],
 "hashtags": "#Gorky #audiobook #classicliterature #russianliterature #publicdomain", "playlist": "PLVuswr3XMg9E",
 "text_note": "English text: Jenny Covan's 1922 translation (Project Gutenberg #52468), aligned to the Russian original. Short cues of tone and of whom a speaker addresses are left out of the audio; longer stage directions are read by the narrator.",
 "ru": {"title": "На дне", "author": "Максим Горький", "names": {"I": "Подвал", "II": "Вечер", "III": "Пустырь", "IV": "Ночь"},
        "note": "Пьеса в издании для чтения с оригинальными иллюстрациями.", "publication_note": "пьеса в четырёх действиях, 1902; первая постановка — Московский Художественный театр, 31 декабря 1902",
        "dedication": "Посвящается Константину Петровичу Пятницкому",
        "source_note": "Текст с ru.wikisource.org (страница «На дне (Горький)/ИС 1986», по изданию: М. Горький. Избранные сочинения. М.: Художественная литература, 1986, с. 890—951).",
        "contents": "Содержание", "back": "О тексте",
        "small": "Текст пьесы находится в общественном достоянии. Названия действий и иллюстрации сделаны для этого издания; имя говорящего набрано заглавными. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Подвал, похожий на пещеру: слесарь, вор, спившийся барон, актёр, забывший своё имя, умирающая Анна. Когда в ночлежку приходит старик странник Лука с добрым словом для каждого, подвал начинает спорить о правде, жалости и о том, что такое человек. Пьеса Максима Горького «На дне», 1902."}}
for k in ("series_playlist",):
    if k in old: b[k] = old[k]
json.dump(b, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("book.json written:", len(b["scenes"]), "scenes")
