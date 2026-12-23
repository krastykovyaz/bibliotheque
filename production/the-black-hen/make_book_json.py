#!/usr/bin/env python3
"""Writes book.json from scenes.json (build_inputs.py) and the picture list in make_art.py. Run after both."""
import json
import make_art as A

scenes = json.load(open("scenes.json"))
rows = json.load(open("The_Black_Hen_voice_script.json", encoding="utf-8"))
NAMES = {"I": "The Boarding School", "II": "Saving Blackie", "III": "The Director Comes to Dinner", "IV": "Under the Bed", "V": "The Knights Wake Up",
         "VI": "The Second Night", "VII": "The Little King", "VIII": "Underground Wonders", "IX": "The Magic Seed", "X": "The Lost Seed", "XI": "The Broken Promise", "XII": "Goodbye, Blackie"}
NAMES_RU = {"I": "Пансион", "II": "Спасение Чернушки", "III": "Приезд директора", "IV": "Из-под кровати", "V": "Рыцари просыпаются",
            "VI": "Вторая ночь", "VII": "Маленький король", "VIII": "Подземные чудеса", "IX": "Волшебное зёрнышко", "X": "Потерянное зёрнышко", "XI": "Нарушенное слово", "XII": "Прощай, Чернушка"}
ART = {"I": "01_city", "II": "07_preparing", "III": "11_follows", "IV": "18_underbed", "V": "22_parrot", "VI": "27_secondnight", "VII": "32_king",
       "VIII": "36_garden", "IX": "44_monday", "X": "48_silent", "XI": "54_recite", "XII": "59_minister"}
FIG = [  # part, after paragraph, art, English caption, Russian caption
 ("I", 2, "02_house", "The boarding school on Vasilievsky Island.", "Пансион на Васильевском острове."),
 ("I", 4, "04_books", "Alyosha reads about knights and magic.", "Алёша читает про рыцарей и волшебство."),
 ("I", 6, "06_hens", "Blackie was his favourite hen of all.", "Чернушку он любил больше всех."),
 ("II", 2, "08_cook", "The cook comes into the yard, and the hens flutter away.", "Кухарка выходит во двор, и курочки разбегаются."),
 ("II", 9, "08b_rescue", "“Please don't touch my Blackie!”", "«Пожалуйста, не тронь мою Чернуху!»"),
 ("II", 17, "10_coin", "He gives away his gold coin to save his friend.", "Он отдаёт золотую монету, чтобы спасти друга."),
 ("III", 3, "13_sleigh", "The “knight” arrives in a hired sleigh.", "«Рыцарь» приезжает на извозчичьих санях."),
 ("III", 7, "16_evening", "“Alyosha, Alyosha! Stay with me!”", "«Алёша, Алёша! Останься со мною!»"),
 ("IV", 14, "19_candles", "Tiny candles make the night as bright as day.", "Маленькие свечки: светло, как днём."),
 ("V", 3, "23_cat", "“Fool! Fool!” screeches the parrot.", "«Дурррак! дурррак!» — кричит попугай."),
 ("V", 6, "24_knights", "The hall of the sleeping knights.", "Зала с рыцарями."),
 ("V", 7, "25_bighen", "Blackie grows very, very big.", "Чернушка сделалась большая-большая."),
 ("VI", 14, "28_dolls", "Alyosha cannot help bowing to the china dolls.", "Алёша не может не поклониться куколкам."),
 ("VI", 15, "29_armour", "They were only empty suits of armour!", "То были пустые латы!"),
 ("VII", 9, "33_minister", "The minister is his own dear Blackie.", "Министр и есть его любезная Чернушка."),
 ("VII", 17, "34_seed", "One little hemp seed on a golden dish.", "Одно конопляное семечко на золотом блюде."),
 ("VIII", 7, "37_menagerie", "The fearsome beasts of the royal menagerie.", "Дикие звери королевского зверинца."),
 ("VIII", 16, "40_hunt", "A hunt on galloping sticks.", "Охота верхом на палочках."),
 ("VIII", 26, "43_asleep", "Alyosha falls asleep in the middle of the story.", "Алёша засыпает посреди рассказа."),
 ("IX", 6, "46_proud", "Alyosha begins to think too much of himself.", "Алёша начинает много о себе думать."),
 ("IX", 8, "47_pranks", "No need to study, so there is time for pranks.", "Учить не надо — можно шалить."),
 ("X", 9, "49_search", "Where can the little seed be?", "Где же конопляное зёрнышко?"),
 ("X", 22, "51_alone", "Nobody will talk to him.", "Никто не хочет с ним говорить."),
 ("X", 29, "53_seedback", "Blackie brings the seed back, with a warning.", "Чернушка возвращает зёрнышко и предупреждает."),
 ("XI", 13, "55_teacher", "“When did you learn the lesson?”", "«Когда выучили вы урок?»"),
 ("XI", 25, "57_telling", "Out comes the secret.", "Тайна рассказана."),
 ("XII", 13, "60_chain", "“Try to be as good a boy as you were before.”", "«Будь опять таким же добрым мальчиком»."),
 ("XII", 17, "61_leaving", "The little people set off for a new home.", "Маленький народ уходит искать новый дом."),
 ("XII", 20, "63_good", "Alyosha is kind and modest again, and has his friends back.", "Алёша снова добрый и скромный, и друзья снова с ним."),
]
ru_note = "Волшебная повесть для детей. Издание для чтения вслух, с иллюстрациями."
b = {
 "slug": "the-black-hen", "prefix": "The_Black_Hen", "lang": "en", "title": "The Black Hen, or The Underground Dwellers",
 "author": "Antony Pogorelsky", "author_ru": "Антоний Погорельский", "year": 1829, "title_original": "Чёрная курица, или Подземные жители",
 "publication_note": "«a magic tale for children», first published in 1829; Antony Pogorelsky is the pen name of Alexey Perovsky (1787–1836)",
 "source_note": "Text from ru.wikisource.org, the full text after az.lib.ru (Moscow, Rosmen, 1999). The part titles and pictures were made for this edition.",
 "translated_from": "the Russian original",
 "parts": list(NAMES), "names": NAMES, "art": ART,
 "art_alt": {n: v[1] for n, v in A.REG.items()},
 "figures": [{"part": p, "after": a, "art": n, "caption": c, "caption_ru": cr} for p, a, n, c, cr in FIG],
 "scenes": scenes,
 "focus": {n: v[2] for n, v in A.REG.items()},
 "fx": {n: v[3] for n, v in A.REG.items() if v[3]},
 "shot_seconds": 18,
 "episodes": [
  {"title": "The Underground King", "from_part": "I", "to_part": "VII", "thumb_art": "32_king",
   "blurb": "Alyosha saves his favourite black hen from the kitchen, and that night she leads him down to a kingdom of little people under the ground."},
  {"title": "The Magic Seed", "from_part": "VIII", "to_part": "XII", "thumb_art": "52_return",
   "blurb": "A magic hemp seed lets Alyosha know every lesson without learning it. But he has promised to keep a secret."}],
 "glossary": [
  ["Vasilievsky Island", "a large island in Saint Petersburg; its streets are called “lines”."],
  ["boarding school", "a school where the pupils also live."],
  ["Peter the Great", "the tsar who founded Saint Petersburg, about three hundred years ago."],
  ["imperial", "a Russian gold coin."],
  ["Finnish cook", "many people from the Finnish villages near Saint Petersburg worked in the city; this cook speaks Russian badly."],
  ["whist", "a card game for four players."],
  ["labradorite", "a dark stone that shimmers blue and green."],
  ["Schröckh", "a German historian whose World History was used as a school book."],
  ["hemp seed", "a small round seed that birds like to eat."],
  ["half an arshin", "about 35 centimetres, or 14 inches."],
  ["menagerie", "a collection of wild animals."],
  ["gnomes", "little people of fairy tales who live under the ground."],
  ["birch", "a bundle of twigs once used to beat children as a punishment. Schools no longer do this."],
  ["conscience", "the voice inside that tells us whether we are doing right."],
  ["Pogorelsky", "the pen name of Alexey Perovsky, who wrote this tale for his young nephew."]],
 "thumb_art": "52_return", "thumb_position": "50% 50%", "thumb_sub": "A MAGIC TALE FOR CHILDREN<br>FULL-CAST AUDIOBOOK",
 "cover_bg": ["#3a3f86", "#d8e4fa"],
 "kids": True,
 "summary": "A lonely schoolboy saves his favourite black hen, and she turns out to be a minister of a little people who live under the ground. A magic tale about friendship, a promise and pride, for children and for listening together.",
 "site_description": "Alyosha, a boy at a boarding school in old Saint Petersburg, saves his favourite black hen from the cook's knife. At night she speaks to him and leads him down to the kingdom of the underground people, where the king rewards him with a hemp seed that lets him know any lesson without learning it. But he must keep the secret. Antony Pogorelsky's magic tale of 1829, one of the first Russian books written for children, complete and with many illustrations, for children and for listening together.",
 "tags": ["Pogorelsky", "Antony Pogorelsky", "The Black Hen", "The Black Hen or The Underground Dwellers", "fairy tale", "bedtime story", "children's audiobook", "audiobook", "full cast audiobook", "Russian fairy tale", "Russian literature", "public domain", "English audiobook"],
 "hashtags": "#fairytale #bedtimestory #audiobook #Pogorelsky #publicdomain",
 "playlist": "PLVuswr3XMg9E",
 "ru": {
  "title": "Чёрная курица, или Подземные жители", "author": "Антоний Погорельский", "names": NAMES_RU, "note": ru_note,
  "source_note": "Текст с ru.wikisource.org, полный текст по az.lib.ru (М.: Росмэн, 1999). Названия частей и иллюстрации сделаны для этого издания.",
  "contents": "Содержание", "back": "О тексте",
  "small": "Текст повести находится в общественном достоянии. Названия частей и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
  "description": "Мальчик Алёша спасает любимую чёрную курочку, а она оказывается министром маленького подземного народа. Волшебная повесть Антония Погорельского (1829) о дружбе, данном слове и о том, как портит человека гордость. Чтобы читать и слушать вместе с детьми.",
  "thumb_sub": "СКАЗКА ДЛЯ ДЕТЕЙ<br>АУДИОКНИГА",
  "hashtags": "#сказка #аудиокнига #длядетей #Чёрнаякурица #Погорельский",
  "tags": ["Погорельский", "Антоний Погорельский", "Чёрная курица", "Чёрная курица или подземные жители", "сказки русских писателей", "сказка на ночь", "аудиокнига для детей", "аудиосказка", "сказки для детей", "слушать сказку", "внеклассное чтение"]}}
json.dump(b, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)

# checks
cnt = {}
for r in rows:
    cnt[r["part"]] = max(cnt.get(r["part"], 0), r["paragraph"])
for f in b["figures"]:
    assert f["after"] <= cnt[f["part"]], f
used = set(ART.values()) | {f["art"] for f in b["figures"]} | {s["art"] for s in scenes}
assert used <= set(A.REG)
print("book.json:", len(ART), "opening pictures,", len(b["figures"]), "figures,", len(scenes), "video scenes,", len(A.REG), "pictures")
