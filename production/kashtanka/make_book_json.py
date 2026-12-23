#!/usr/bin/env python3
"""Writes book.json from scenes.json (build_inputs.py) and the picture list in make_art.py. Run after both."""
import json
import make_art as A

scenes = json.load(open("scenes.json"))
source = json.load(open("source_clean.json", encoding="utf-8"))
NAMES = {"I": "Bad Behaviour", "II": "A Mysterious Stranger", "III": "A New and Very Pleasant Acquaintance", "IV": "Wonders Never Cease",
         "V": "Talent! Talent!", "VI": "A Restless Night", "VII": "An Unsuccessful Debut"}
NAMES_RU = {x["part"]: x["title"] for x in source}          # the author's own chapter titles
ART = {"I": "01_lost", "II": "08_stranger", "III": "13_morning", "IV": "18_bell", "V": "24_speech", "VI": "29_restless", "VII": "38_circus"}
FIG = [  # part, after paragraph, art, English caption, Russian caption
 ("I", 4, "02_workshop", "“Come on, Kashtanka!”", "«Каштанка, пойдём!»"),
 ("I", 9, "04_grumble", "Luka Alexandrych talks to her as they go.", "По дороге Лука Александрыч разговаривает с ней."),
 ("I", 11, "05_band", "Kashtanka cannot bear music.", "Каштанка не выносит музыки."),
 ("II", 7, "09_dinner", "A warm room and plenty to eat.", "Тёплая комната и вкусный обед."),
 ("II", 13, "11_memory", "She remembers home and Fedyushka.", "Она вспоминает дом и Федюшку."),
 ("III", 3, "14_hiss", "A gander and a cat are not pleased to see her.", "Гусь и кот ей совсем не рады."),
 ("III", 13, "17_trough", "Ivan Ivanych shares his peas.", "Иван Иваныч делится горохом."),
 ("IV", 13, "20_hoop", "The gander jumps through the hoop.", "Гусь прыгает сквозь обруч."),
 ("IV", 21, "22_pyramid", "The Egyptian pyramid.", "Египетская пирамида."),
 ("V", 6, "26_evening", "Two dear figures that smell of glue and shavings.", "Две фигурки, от которых пахнет клеем и стружками."),
 ("V", 9, "28_talent", "“Talent! Talent!”", "«Талант! Талант!»"),
 ("VI", 6, "30_dreamtub", "A dream about two big black dogs.", "Сон про двух больших чёрных собак."),
 ("VI", 12, "32_greeneyes", "Two green sparks: the old cat has come to her.", "Две зелёные искорки: к ней подошёл старый кот."),
 ("VI", 24, "33_saucer", "“Drink, my dear fellow.”", "«Пей, голубчик»."),
 ("VI", 31, "35_undersofa", "Auntie is very sad.", "Тётке грустно."),
 ("VII", 7, "37_sleigh", "Off to work in a sledge.", "В санях на представление."),
 ("VII", 12, "41_clown", "Is that really her master?", "Неужели это хозяин?"),
 ("VII", 19, "42_suitcase", "“Come, Auntie!”", "«Иди, Тётка!»"),
 ("VII", 25, "43_ring", "“And here I am!”", "«А вот и я!»"),
 ("VII", 31, "45_flute", "A song on the little pipe.", "Песенка под дудочку."),
 ("VII", 35, "46_gallery", "“Kashtanka! Kashtanka!”", "«Каштанка! Каштанка!»"),
 ("VII", 40, "48_home", "Going home.", "Домой."),
]
ru_note = "Рассказ для детей и взрослых. Издание для чтения вслух, с иллюстрациями."
b = {
 "slug": "kashtanka", "prefix": "Kashtanka", "lang": "en", "title": "Kashtanka",
 "author": "Anton Chekhov", "author_ru": "Антон Чехов", "year": 1887, "title_original": "Каштанка",
 "publication_note": "first published on 25 December 1887 in the newspaper Novoye Vremya under the title “In Learned Society”; the author later enlarged it and called it “Kashtanka”",
 "source_note": "Russian text from ru.wikisource.org, after A. P. Chekhov, Complete Works, volume 6 (the author's final version). The pictures were made for this edition.",
 "translated_from": "the Russian original",
 "parts": list(NAMES), "names": NAMES, "art": ART,
 "art_alt": {n: v[1] for n, v in A.REG.items()},
 "figures": [{"part": p, "after": a, "art": n, "caption": c, "caption_ru": cr} for p, a, n, c, cr in FIG],
 "scenes": scenes,
 "focus": {n: v[2] for n, v in A.REG.items()},
 "fx": {n: v[3] for n, v in A.REG.items() if v[3]},
 "shot_seconds": 18,
 "glossary": [
  ["Kashtanka", "from the Russian word for chestnut: a little reddish-brown one."],
  ["Alexandrych, Ivanych", "friendly short forms of the second name taken from a father's name: “son of Alexander”, “son of Ivan”."],
  ["joiner", "a craftsman who makes fine things from wood; a carpenter does rougher work."],
  ["horse-drawn tram", "a carriage on rails, pulled by horses."],
  ["“In sin did my mother…”", "words from a church psalm, which Luka gets muddled."],
  ["fiery hyena", "Luka means Gehenna, an old name for hell, and says “hyena” by mistake."],
  ["galoshes", "rubber overshoes."],
  ["siskin", "a small greenish songbird."],
  ["snuff", "powdered tobacco that people used to sniff."],
  ["Russian letter P", "written П; it is shaped like a gateway."],
  ["Auntie", "in Russian “Tyotka”, the dog's new name."],
  ["Khavronya", "an old village nickname for a sow."],
  ["long rein", "a long strap with which a trainer leads an animal round in a circle."],
  ["kamarinsky", "a lively Russian folk dance."],
  ["Monsieur", "French for “Mister”; circus performers often took foreign names."]],
 "thumb_art": "16_auntie", "thumb_position": "50% 50%", "thumb_sub": "A STORY FOR THE WHOLE FAMILY<br>FULL-CAST AUDIOBOOK",
 "cover_bg": ["#232a5c", "#d8e4fa"],
 "kids": True,
 "summary": "A little ginger dog loses her master on a snowy evening and is taken home by a stranger who has a gander, a cat and a pig that can do tricks. Chekhov's much-loved story, for children and for listening together.",
 "site_description": "Kashtanka, a young ginger dog who looks like a fox, gets lost in the winter street. A kind stranger takes her home, calls her Auntie and introduces her to Ivan Ivanych the gander, Fyodor Timofeyich the cat and Khavronya Ivanovna the pig, who are all learning tricks. Auntie turns out to have a talent, but on the night of her first performance she hears a voice she knows. Anton Chekhov's story of 1887, complete, newly translated and with many illustrations, for children and for listening together.",
 "tags": ["Chekhov", "Anton Chekhov", "Kashtanka", "dog story", "circus story", "bedtime story", "children's audiobook", "audiobook", "full cast audiobook", "Russian literature", "classic stories for children", "public domain", "English audiobook"],
 "hashtags": "#Chekhov #Kashtanka #audiobook #bedtimestory #publicdomain",
 "ru": {
  "title": "Каштанка", "author": "Антон Чехов", "names": NAMES_RU, "note": ru_note,
  "source_note": "Текст с ru.wikisource.org по изданию: Чехов А. П. Полное собрание сочинений и писем, том 6. Иллюстрации сделаны для этого издания.",
  "contents": "Содержание", "back": "О тексте",
  "small": "Текст рассказа находится в общественном достоянии. Иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
  "description": "Рыжая собачка Каштанка теряет хозяина в снежный вечер и попадает к незнакомцу, у которого живут учёные гусь, кот и свинья. Рассказ Антона Чехова (1887), который любят дети: о верности, дружбе и доме. Чтобы читать и слушать всей семьёй.",
  "thumb_sub": "РАССКАЗ ДЛЯ ВСЕЙ СЕМЬИ<br>АУДИОКНИГА",
  "hashtags": "#Каштанка #Чехов #аудиокнига #длядетей #сказкананочь",
  "tags": ["Чехов", "Антон Чехов", "Каштанка", "Каштанка Чехов слушать", "рассказы Чехова", "аудиокнига для детей", "рассказ о собаке", "сказка на ночь", "слушать рассказ", "внеклассное чтение", "русская классика"]}}
json.dump(b, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)

# checks
cnt = {x["part"]: len(x["paragraphs"]) for x in source}
for f in b["figures"]:
    assert f["after"] <= cnt[f["part"]], f
used = set(ART.values()) | {f["art"] for f in b["figures"]} | {s["art"] for s in scenes}
assert used <= set(A.REG)
print("book.json:", len(ART), "opening pictures,", len(b["figures"]), "figures,", len(scenes), "video scenes,", len(A.REG), "pictures, unused:", set(A.REG) - used)
