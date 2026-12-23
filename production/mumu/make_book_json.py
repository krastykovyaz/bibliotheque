#!/usr/bin/env python3
"""Writes book.json from scenes.json (build_inputs.py) and the picture list in make_art.py. Run after both."""
import json
import make_art as A

scenes = json.load(open("scenes.json"))
source = json.load(open("source_clean.json", encoding="utf-8"))
NAMES = {"I": "The Yard-Keeper", "II": "Tatyana", "III": "The Butler's Trouble", "IV": "The Trick", "V": "Mumu", "VI": "The Mistress",
         "VII": "Lost and Found", "VIII": "The Promise", "IX": "On the River", "X": "The Road Home"}
NAMES_RU = {x["part"]: x["title"] for x in source}
ART = {"I": "01_house", "II": "06_mistress", "III": "10_butler", "IV": "14_council", "V": "18_farewell", "VI": "23_roses",
       "VII": "28_cab", "VIII": "33_lights", "IX": "37_walk", "X": "43_road"}
FIG = [  # part, after paragraph, art, English caption, Russian caption
 ("I", 1, "02_plough", "In the village Gerasim worked for four.", "В деревне Герасим работал за четверых."),
 ("I", 2, "04_geese", "Gerasim looks after the geese.", "Герасим ходит за гусями."),
 ("I", 3, "05_room", "His own little room, with a giant's bed.", "Своя каморка с богатырской кроватью."),
 ("II", 10, "08_gingerbread", "A gingerbread cockerel for Tatyana.", "Пряничный петушок для Татьяны."),
 ("II", 11, "09_table", "No one may tease her now.", "Теперь никто не смеет её обижать."),
 ("III", 2, "11_kapiton", "“Here I am. What might you be wanting?”", "«Вот, мол, я. Чего вам потребно?»"),
 ("III", 27, "12_plea", "“Why, he'll kill me!”", "«Ведь он меня убьет!»"),
 ("III", 41, "13_threshold", "“What are your orders?”", "«Что прикажете?»"),
 ("IV", 2, "15_gate", "Gerasim at the gate. Everyone is watching.", "Герасим у ворот. Все на него смотрят."),
 ("IV", 3, "17_alone", "Alone with his silent song.", "Один со своей беззвучной песней."),
 ("V", 1, "19_rescue", "A puppy in the mud by the bank.", "Щенок в тине у самого берега."),
 ("V", 2, "20_milk", "The first cup of milk.", "Первая чашечка молока."),
 ("V", 3, "22_watch", "Mumu keeps watch.", "Муму сторожит."),
 ("VI", 2, "50_window", "“What dog is that?”", "«Что это за собака?»"),
 ("VI", 11, "24_parlour", "“Mumu, Mumu, come here to me.”", "«Муму, Муму, подойди же ко мне»."),
 ("VI", 18, "25_shy", "Mumu is frightened.", "Муму испугалась."),
 ("VI", 24, "26_sofa", "The mistress is out of humour.", "Барыня не в духе."),
 ("VI", 30, "27_order", "A hard order.", "Жестокий приказ."),
 ("VII", 1, "29_search", "Gerasim looks everywhere.", "Герасим ищет повсюду."),
 ("VII", 3, "30_return", "Mumu has come back!", "Муму вернулась!"),
 ("VII", 4, "32_barking", "A bark in the night.", "Лай среди ночи."),
 ("VIII", 4, "34_stairs", "Up the stairs they go.", "Все лезут по лестнице."),
 ("VIII", 21, "35_doorway", "He seemed a giant beside them.", "Он казался перед ними великаном."),
 ("VIII", 28, "36_promise", "Gerasim gives his promise.", "Герасим даёт обещание."),
 ("IX", 1, "38_soup", "The last dinner together.", "Последний обед вдвоём."),
 ("IX", 3, "39_boat", "Up the river, away from the city.", "Вверх по реке, прочь от города."),
 ("IX", 4, "41_water", "Circles on the water.", "Круги на воде."),
 ("IX", 11, "42_supper", "“Gerasim's been here.”", "«Герасим был здесь»."),
 ("X", 1, "44_nightfields", "The road home, straight as an arrow.", "Дорога домой, прямая как стрела."),
 ("X", 2, "45_mowing", "Mowing in the good old way.", "Косить по-старинному."),
 ("X", 4, "47_hut", "In his own little hut.", "В своей одинокой избе."),
]
ru_note = "Рассказ, который читают в школе. Конец у него грустный. Издание для чтения вслух, с иллюстрациями."
b = {
 "slug": "mumu", "prefix": "Mumu", "lang": "en", "title": "Mumu",
 "author": "Ivan Turgenev", "author_ru": "Иван Тургенев", "year": 1854, "title_original": "Муму",
 "publication_note": "written in 1852; first published in 1854 in the magazine Sovremennik (The Contemporary), No. 3",
 "source_note": "Russian text from ilibrary.ru (https://ilibrary.ru/text/1250/), checked against the Russian Wikisource copy. The division into parts and the part titles were made for this edition, and so were the pictures.",
 "translated_from": "the Russian original",
 "parts": list(NAMES), "names": NAMES, "art": ART,
 "art_alt": {n: v[1] for n, v in A.REG.items()},
 "figures": [{"part": p, "after": a, "art": n, "caption": c, "caption_ru": cr} for p, a, n, c, cr in FIG],
 "scenes": scenes,
 "focus": {n: v[2] for n, v in A.REG.items()},
 "fx": {n: v[3] for n, v in A.REG.items() if v[3]},
 "shot_seconds": 20,
 "episodes": [
  {"title": "Gerasim and the Puppy", "title_ru": "Герасим и щенок", "from_part": "I", "to_part": "V", "thumb_art": "19_rescue",
   "blurb": "Gerasim, a deaf and dumb giant from the country, is made yard-keeper in a Moscow house. He loses the girl he loves, and then, by the river, he finds a puppy.",
   "blurb_ru": "Глухонемого богатыря Герасима привезли из деревни и сделали дворником в московском доме. Он теряет ту, кого полюбил, а потом находит у реки щенка."},
  {"title": "Mumu and the Mistress", "title_ru": "Муму и барыня", "from_part": "VI", "to_part": "X", "thumb_art": "23_roses",
   "blurb": "The mistress sees Mumu from her window, and from that day there is no peace. The second half of the story; its ending is sad.",
   "blurb_ru": "Барыня замечает Муму из окна, и с этого дня покоя больше нет. Вторая половина рассказа; конец у него грустный."}],
 "glossary": [
  ["Mumu", "the dog's name, taken from the only kind of sound Gerasim could make."],
  ["serfs, house serfs", "peasants who belonged to their owner and could not leave; house serfs worked as servants in the owner's house."],
  ["mistress, the lady", "the woman who owns the house and its serfs (in Russian, barynya)."],
  ["yard-keeper", "a man who sweeps the yard, carries water and wood and keeps watch (dvornik)."],
  ["Andreich, Garaska", "Andreich is a polite second name, “son of Andrei”; Garaska is a rough short form of Gerasim."],
  ["butler", "the head servant, who gives the others their orders."],
  ["wood goblin", "in Russian, leshy: a spirit of the forest in folk tales."],
  ["Minin and Pozharsky", "two heroes of 1612; their giant statues stand in Moscow."],
  ["Kolomna pot", "a plain clay pot made in the town of Kolomna."],
  ["St Peter's Day", "a summer feast, when haymaking began."],
  ["samovar", "a metal urn that heats water for tea."],
  ["rouble, copeck", "Russian money; there are a hundred copecks in a rouble."],
  ["Crimean Ford", "a crossing of the Moscow River."],
  ["Okhotny Ryad", "a busy market in the middle of Moscow."],
  ["cherry-laurel drops", "an old medicine for calming the nerves."],
  ["washing bats", "flat wooden paddles for beating wet laundry."],
  ["yearly due", "obrok: money a serf paid his owner to be allowed to work elsewhere."]],
 "thumb_art": "21_grown", "thumb_position": "8% 50%", "thumb_sub": "A CLASSIC STORY<br>FULL-CAST AUDIOBOOK",
 "cover_bg": ["#2c3a72", "#a8cc74"],
 "kids": True,
 "summary": "Gerasim, a deaf and dumb yard-keeper of enormous strength, rescues a puppy from the river and calls her Mumu. Turgenev's famous story, which Russian children read at school: about love, loneliness and the cruelty of having power over other people. Its ending is sad, so it is good to listen together and talk about it.",
 "site_description": "In a Moscow house ruled by a capricious old lady lives Gerasim, a yard-keeper who is deaf and dumb and as strong as a giant. He is a serf, and nothing he loves is safe: first Tatyana, the quiet laundress, is married to someone else, and then there is Mumu, the little spaniel he saved from the mud by the river. Ivan Turgenev's story of 1854, complete, newly translated and with many illustrations. Schoolchildren read it; the ending is sad, so it is a story to read or hear together and talk about afterwards.",
 "tags": ["Turgenev", "Ivan Turgenev", "Mumu", "Mumu audiobook", "dog story", "school reading", "children's audiobook", "audiobook", "full cast audiobook", "Russian literature", "classic stories for children", "public domain", "English audiobook"],
 "hashtags": "#Turgenev #Mumu #audiobook #classics #publicdomain",
 "ru": {
  "title": "Муму", "author": "Иван Тургенев", "names": NAMES_RU, "note": ru_note,
  "source_note": "Текст с ilibrary.ru (https://ilibrary.ru/text/1250/), сверен с ru.wikisource.org. Деление на части, их названия и иллюстрации сделаны для этого издания.",
  "contents": "Содержание", "back": "О тексте",
  "small": "Текст рассказа находится в общественном достоянии. Иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
  "description": "Глухонемой дворник Герасим, человек богатырской силы, спасает из реки щенка и называет его Муму. Знаменитый рассказ Ивана Тургенева (1854), который читают в школе: о привязанности, одиночестве и о жестокости власти над людьми. Конец у рассказа грустный, поэтому его хорошо читать и слушать вместе и потом обсудить.",
  "thumb_sub": "ШКОЛЬНОЕ ЧТЕНИЕ<br>АУДИОКНИГА",
  "hashtags": "#Муму #Тургенев #аудиокнига #школьнаяпрограмма #длядетей",
  "tags": ["Тургенев", "Иван Тургенев", "Муму", "Муму слушать", "Муму Тургенев аудиокнига", "аудиокнига для детей", "школьная программа 5 класс", "внеклассное чтение", "рассказ о собаке", "русская классика"]}}
json.dump(b, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)

# checks
cnt = {x["part"]: len(x["paragraphs"]) for x in source}
for f in b["figures"]:
    assert f["after"] <= cnt[f["part"]], f
used = set(ART.values()) | {f["art"] for f in b["figures"]} | {s["art"] for s in scenes}
assert used <= set(A.REG), used - set(A.REG)
pdf = set(ART.values()) | {f["art"] for f in b["figures"]}
print("book.json:", len(ART), "opening pictures,", len(b["figures"]), "figures,", len(scenes), "video scenes,", len(A.REG), "pictures, unused:", set(A.REG) - used, "| not in PDF:", len(set(A.REG) - pdf))
