#!/usr/bin/env python3
"""Writes book.json (run after build_inputs.py and make_art_cherry.py; scenes come from scenes_plan.json). Keeps series_playlist if already set."""
import json, os
plan = json.load(open("scenes_plan.json"))
old = json.load(open("book.json", encoding="utf-8")) if os.path.exists("book.json") else {}
names = {"I": "The Nursery", "II": "The Field", "III": "The Ball", "IV": "The Departure"}
b = {
 "slug": "the-cherry-orchard", "prefix": "The_Cherry_Orchard", "lang": "en", "title": "The Cherry Orchard", "author": "Anton Chekhov",
 "author_ru": "Антон Чехов", "year": 1904, "title_original": "Вишнёвый сад",
 "publication_note": "a comedy in four acts, written 1903, first printed in the «Znanie» miscellany, 1904, first staged by the Moscow Art Theatre on 17 January 1904",
 "source_note": "Russian text from ru.wikisource.org (the page «Вишнёвый сад (Чехов)», after the Complete Works of Chekhov, vol. 13). English translation by Julius West, from «Plays by Anton Chekhov, Second Series» (New York: Scribner, 1916; London: Duckworth), via Project Gutenberg ebook #7986; the translator died in 1918 and the translation is in the public domain.",
 "translated_from": "the Russian original (existing English translation by Julius West, 1916; Project Gutenberg #7986)",
 "translation_credit": {"translator": "Julius West", "year": 1916, "work": "Plays by Anton Chekhov, Second Series", "source": "Project Gutenberg ebook #7986", "status": "public domain (US publication before 1929; translator d. 1918)"},
 "parts": ["I", "II", "III", "IV"], "names": names,
 "art": {"I": "1_nursery", "II": "2_field", "III": "3_ball", "IV": "4_departure"},
 "scenes": plan["scenes"], "art_alt": plan["art_alt"], "focus": plan["focus"], "fx": plan["fx"],
 "episodes": [
  {"title": "Home Again", "from_part": "I", "to_part": "II", "thumb_art": "1_nursery", "blurb": "May, before dawn. Lubov Andreyevna Ranevsky comes home to her estate after five years in Paris, and the old nursery fills with joy and tears. But the estate is deep in debt, and the merchant Lopakhin, a peasant's son, has a plan to save it: cut up the cherry orchard for summer cottages.",
   "title_ru": "Возвращение", "blurb_ru": "Май, перед рассветом. Любовь Андреевна Раневская возвращается в имение после пяти лет в Париже, и старая детская наполняется радостью и слезами. Но имение в долгах, и купец Лопахин, сын мужика, предлагает выход: разбить вишнёвый сад на дачные участки."},
  {"title": "The Auction", "from_part": "III", "to_part": "IV", "thumb_art": "3_ball", "blurb": "The evening of the sale. While a hired band plays and the guests dance, Gaev and Lopakhin are in town at the auction. Who has bought the orchard? Then autumn comes, the trunks are packed, everyone leaves, and the stage is left to the old footman Fiers and the sound of an axe.",
   "title_ru": "Торги", "blurb_ru": "Вечер торгов. Пока играет нанятый оркестр и гости танцуют, Гаев и Лопахин в городе на аукционе. Кто купил вишнёвый сад? Потом осень, чемоданы собраны, все уезжают, и на сцене остаются старый Фирс и стук топора."}],
 "glossary": [["Lubov Andreyevna", "Russians are addressed by first name and patronymic: Lubov, daughter of Andrey; Ermolai Alexeyevitch is Ermolai, son of Alexey. Close friends and family use short forms: Anya, Varya, Petya (here “Peter”)."],
   ["Petya", "the short form of Pyotr. Julius West writes “Peter” for Petya Trofimov, the “eternal student”."],
   ["estate", "a landowner’s country property with the house, the land and the peasants’ village; Ranevsky’s is mortgaged and will be sold at auction if the debt is not paid."],
   ["mortgage", "a debt secured on the estate; when the interest is not paid, the property is put up for public sale."],
   ["roubles", "the Russian currency; a copeck is a hundredth of a rouble."],
   ["kvass", "a mildly sour drink made from fermented rye bread, a Russian summer favourite."],
   ["the Freedom", "the emancipation of the serfs in 1861; Fiers, who stayed with his masters, calls it “the misfortune”."],
   ["summer cottages", "Lopakhin’s plan: dachas, small country houses rented by townspeople for the summer, built on the orchard land."],
   ["footman", "a manservant in a gentleman’s house; Fiers, eighty-seven, has served the family all his life."],
   ["governess", "a woman employed to teach and look after the children of a household; Charlotta is a circus performer’s daughter."],
   ["goloshes", "rubber overshoes worn over boots in wet weather."],
   ["billiards", "Gaev’s passion: he mutters the strokes of the game (“pot the red in the corner”) whenever he is agitated."]],
 "thumb_art": "1_nursery", "thumb_position": "50% 50%", "thumb_sub": "A PLAY IN FOUR ACTS<br>FULL-CAST AUDIOBOOK", "cover_bg": ["#1f2a3a", "#e8dde0"],
 "summary": "A Russian estate and its cherry orchard are about to be sold for debt. A family that cannot give up the past, a merchant who can buy it, and a student who dreams of the future. Chekhov's last play, a comedy that makes you cry, in a full-cast English audiobook.",
 "site_description": "Lubov Andreyevna Ranevsky comes home to her estate in May, after five years abroad, to find it mortgaged and the cherry orchard, the pride of the whole province, due to be sold at auction in August. Lopakhin, a rich merchant whose father was a serf on this land, offers a way out: cut the orchard up for summer cottages. Ranevsky and her brother Gaev cannot bring themselves to do it. Chekhov's last play, first staged in 1904 and called by its author a comedy, is about the end of an old way of life, in four acts. Full cast, English translation by Julius West (1916), Russian text from the original.",
 "tags": ["Chekhov", "Anton Chekhov", "The Cherry Orchard", "audiobook", "full cast audiobook", "play", "radio play", "classic literature", "Russian literature", "drama", "public domain", "English audiobook"],
 "hashtags": "#Chekhov #CherryOrchard #audiobook #classicliterature #russianliterature #publicdomain", "playlist": "PLVuswr3XMg9E",
 "text_note": "Stage directions are shortened: cues of tone or of whom a speaker addresses are left out. The English is Julius West's 1916 translation, aligned to the Russian act by act and speech by speech.",
 "ru": {"title": "Вишнёвый сад", "author": "Антон Чехов", "names": {"I": "Детская", "II": "В поле", "III": "Бал", "IV": "Отъезд"},
        "note": "Пьеса в издании для чтения с оригинальными иллюстрациями.", "source_note": "Текст с ru.wikisource.org (страница «Вишнёвый сад (Чехов)», по Полному собранию сочинений Чехова, т. 13).",
        "contents": "Содержание", "back": "О тексте",
        "small": "Текст пьесы находится в общественном достоянии. Названия действий и иллюстрации сделаны для этого издания; имя говорящего набрано заглавными. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Май. Любовь Андреевна Раневская возвращается в родное имение после пяти лет за границей, а имение заложено, и вишнёвый сад, гордость всей губернии, назначен к продаже за долги. Купец Лопахин, сын бывшего крепостного, предлагает выход: сдать землю под дачи. Раневская и её брат Гаев не могут на это решиться. Последняя пьеса Чехова, «Вишнёвый сад», 1904."}}
if "series_playlist" in old: b["series_playlist"] = old["series_playlist"]
json.dump(b, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("book.json written:", len(b["scenes"]), "scenes")
