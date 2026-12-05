#!/usr/bin/env python3
"""Writes book.json for "The Tale of the Priest and of His Workman Balda" (Pushkin). Run build_inputs.py first (scenes.json)."""
import json
sc = json.load(open("scenes.json"))
A = {"1_market": "A sunny market with striped stalls and bunting; a plump priest with a thick shiny forehead meets a cheerful workman in a green cap",
     "2_work": "A cosy room with a tiled stove: Balda in a green cap peels an egg while the priest's wife, the daughter and the little boy smile at him",
     "3_plan": "An evening room with a candle: the worried priest and his clever wife whisper a plan, while Balda sleeps on straw in the corner",
     "4_rope": "Balda sits on the beach with a long rope dipped in the sea, and a round blue old devil with a seaweed beard looks out of the waves",
     "5_imp_race": "A little lilac imp waves at Balda by the sea, while two devils and a sack of coins wait in the waves behind",
     "6_hares": "The tired little imp, tongue out, arrives at the shore, and Balda cheerfully strokes a hare while another hare sits by a tree",
     "7_stick": "Balda points a stick at a big white cloud, and the old devil and the little imp watch with round, worried eyes",
     "8_mare": "A little imp holds a grey mare high above his head while Balda laughs beside him on a flowery meadow",
     "9_sack": "The devils happily load a sack of golden coins for Balda, who stands smiling by the sea",
     "10_priest_hides": "Balda arrives at the red-roofed house with a sack of gold, and the priest hides behind his smiling wife",
     "11_flicks": "Balda gives a flick on the forehead and the priest hops up high in the room, while his family watches in wonder"}
F = {"1_market": [[.26, .72], [.68, .7], [.5, .4]], "2_work": [[.5, .65], [.17, .55], [.85, .68]], "3_plan": [[.33, .7], [.66, .7], [.9, .92]],
     "4_rope": [[.68, .65], [.27, .82], [.55, .78]], "5_imp_race": [[.3, .8], [.65, .8], [.76, .66]], "6_hares": [[.2, .85], [.6, .85], [.86, .76]],
     "7_stick": [[.33, .7], [.75, .68], [.65, .2]], "8_mare": [[.48, .52], [.47, .85], [.8, .8]], "9_sack": [[.44, .8], [.58, .8], [.82, .88]],
     "10_priest_hides": [[.24, .75], [.78, .8], [.7, .45]], "11_flicks": [[.46, .58], [.33, .8], [.78, .88]]}
FX = {"1_market": "leaves", "6_hares": "leaves", "8_mare": "leaves", "10_priest_hides": "leaves", "2_work": "flicker", "3_plan": "flicker", "11_flicks": "flicker"}
# (part, after paragraph n, picture, English caption, Russian caption): about one picture for every 300 words besides the part openings
FIG = [("I", 5, "2_work", "Balda lives in the priest's house and does the work of seven.", "Балда живёт у попа и работает за семерых."),
       ("I", 9, "3_plan", "The priest and his clever wife make a plan.", "Поп и сметливая попадья придумывают, как избавиться от платы."),
       ("II", 4, "5_imp_race", "A little imp offers Balda a race around the sea.", "Бесёнок предлагает Балде бегать наперегонки вокруг моря."),
       ("II", 7, "6_hares", "The tired imp finds Balda stroking a hare.", "Усталый бесёнок видит, что Балда гладит зайку."),
       ("II", 10, "7_stick", "Balda is waiting for a cloud, and he will throw the stick right through it.", "Балда ждёт тучку, чтобы зашвырнуть туда палку."),
       ("III", 6, "10_priest_hides", "The priest hides behind his wife when he sees Balda with the sack.", "Поп прячется за попадью, завидя Балду с мешком."),
       ("III", 8, "11_flicks", "Three flicks, and the priest has learned his lesson.", "Три щелка, и поп получил урок.")]
b = {
 "slug": "the-tale-of-the-priest-and-his-workman-balda", "prefix": "Priest_and_Balda", "lang": "en", "title": "The Tale of the Priest and His Workman Balda",
 "author": "Alexander Pushkin", "author_ru": "Александр Пушкин", "year": 1830,
 "title_original": "Сказка о попе и о работнике его Балде",
 "publication_note": "a fairy tale in verse, written in Boldino in autumn 1830, first published after the poet's death, in 1840",
 "source_note": "Text from ru.wikisource.org, page «Сказка о попе и о работнике его Балде (Пушкин)», after A. S. Pushkin, Complete Works in 10 volumes (Leningrad, Nauka, 1977-1979), vol. 4: Pushkin's own text with the priest (the first edition of 1840 had a merchant in his place).",
 "translated_from": "the Russian original",
 "parts": ["I", "II", "III"],
 "names": {"I": "A Workman for the Priest", "II": "The Devils by the Sea", "III": "The Grey Mare and the Three Flicks"},
 "art": {"I": "1_market", "II": "4_rope", "III": "8_mare"},
 "art_alt": A, "focus": F, "fx": FX, "scenes": sc,
 "figures": [{"part": p, "after": n, "art": a, "caption": c, "caption_ru": cr} for p, n, a, c, cr in FIG],
 "glossary": [
  ["Balda", "the name of the workman (say bal-DAH). In Russian the word also means a heavy hammer, and it was used playfully for a big, simple, strong fellow."],
  ["priest", "the man who leads the prayers in a village church; in old Russia he had a house, a wife and children like anyone else."],
  ["flick", "a quick, snappy tap with a finger that has been bent back against the thumb. Three flicks on the forehead are Balda's wages."],
  ["porridge", "boiled grain, eaten hot. Balda asks for a kind of porridge made from an old wheat called spelt."],
  ["rent", "a yearly payment. In the tale the devils are supposed to pay the priest rent, but they have forgotten to pay for three years."],
  ["devils", "in Russian folk tales, small, clumsy and rather silly creatures of the sea and the forest, who are easily tricked; here they are comic, not frightening."],
  ["imp", "a little devil, young and rather cheeky."],
  ["mare", "a grown-up female horse."],
  ["hare", "a long-eared wild animal, like a big rabbit, that runs very fast."]],
 "thumb_art": "5_imp_race", "thumb_position": "50% 75%", "thumb_sub": "A FUNNY TALE IN VERSE FOR CHILDREN<br>FULL-CAST AUDIOBOOK",
 "cover_bg": ["#cdeffd", "#fff2cc"],
 "kids": True,
 "summary": "A strong, cheerful workman called Balda asks only for three flicks on the priest's forehead as wages. When the priest tries to get rid of him by sending him to collect rent from the devils, Balda outwits them with a rope, two hares and a grey mare: Pushkin's funny tale in verse, for children and for listening together.",
 "site_description": "A priest with a very thick head hires a workman called Balda, who works for seven and asks for just three flicks on the forehead as his yearly wages. When the year is nearly over, the worried priest and his clever wife send Balda to collect old rent from the devils by the sea. But Balda stirs the sea with a rope, races a little imp with a hare, throws a stick at a cloud, and carries a whole mare, and the devils pay up. Alexander Pushkin's funny fairy tale in verse of 1830, in simple English verse for children and for listening together, as a full-cast audiobook with many illustrations.",
 "tags": ["Pushkin", "Alexander Pushkin", "Tale of the Priest and His Workman Balda", "Balda", "fairy tale", "fairy tale in verse", "bedtime story", "children's audiobook", "audiobook", "full cast audiobook", "funny story for kids", "Russian fairy tale", "Russian literature", "public domain", "English audiobook"],
 "hashtags": "#fairytale #bedtimestory #audiobook #Pushkin #publicdomain",
 "playlist": "PLVuswr3XMg9E",
 "text_note": "English verse written for children from the Russian original, a free rendering that keeps the story and its order of events but not the rhymes of the original; a few harsh words are made gentler for young listeners.",
 "ru": {"title": "Сказка о попе и о работнике его Балде", "author": "Александр Пушкин",
  "names": {"I": "Работник для попа", "II": "Черти на берегу моря", "III": "Сивая кобыла и три щелка"},
  "note": "Сказка в стихах в издании для чтения с иллюстрациями.",
  "source_note": "Текст с ru.wikisource.org, по изданию: А. С. Пушкин, Полное собрание сочинений в 10 томах (Л.: Наука, 1977—1979), т. 4; авторский текст с попом (в первом издании 1840 года вместо попа был купец).",
  "contents": "Содержание", "back": "О тексте",
  "small": "Текст сказки находится в общественном достоянии. Названия частей и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
  "description": "Поп нанимает работника Балду, который просит за год всего три щелка по лбу. Когда срок подходит, поп с попадьёй посылают Балду собирать оброк с чертей у моря, но Балда перехитрил их верёвкой, зайками и сивой кобылой. Весёлая сказка в стихах Александра Пушкина (1830), чтобы слушать вместе с детьми.",
  "hashtags": "#сказка #аудиокнига #длядетей #Пушкин #сказкавстихах #русскиесказки",
  "tags": ["Пушкин", "Александр Пушкин", "Сказка о попе и о работнике его Балде", "Балда", "сказка в стихах", "сказки Пушкина", "сказка на ночь", "аудиокнига для детей", "аудиосказка", "сказки для детей", "слушать сказку", "русская сказка"],
  "thumb_sub": "СКАЗКА В СТИХАХ<br>АУДИОКНИГА"},
 "shot_seconds": 15}
json.dump(b, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("book.json written;", len(b["figures"]), "figures,", len(sc), "scenes")
