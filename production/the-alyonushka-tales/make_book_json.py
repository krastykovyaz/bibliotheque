#!/usr/bin/env python3
"""Writes book.json from figures.json, scenes.json (build_inputs.py) and the picture registry (aly_kit + pics_*.py)."""
import glob, json, os, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import aly_kit
for m in sorted(glob.glob(os.path.join(HERE, "pics_*.py"))):
    __import__(os.path.basename(m)[:-3])
os.chdir(HERE)
F = json.load(open("figures.json", encoding="utf-8"))
S = json.load(open("scenes.json", encoding="utf-8"))
REG = aly_kit.REG
parts = list(F["names"])

B = {
 "slug": "the-alyonushka-tales", "prefix": "The_Alyonushka_Tales", "lang": "en",
 "title": "The Alyonushka Tales", "author": "Dmitry Mamin-Sibiryak", "author_ru": "Дмитрий Мамин-Сибиряк", "year": 1896,
 "title_original": "Алёнушкины сказки",
 "publication_note": "bedtime tales written in the 1890s for the author's little daughter Alyonushka",
 "source_note": "Text from ru.wikisource.org, after D. N. Mamin-Sibiryak, «Аленушкины сказки», 3rd edition, Moscow, 1900.",
 "translated_from": "the Russian original",
 "parts": parts, "names": F["names"], "art": F["art"],
 "art_alt": {n: v[1] for n, v in REG.items()},
 "focus": {n: v[2] for n, v in REG.items() if v[2]},
 "fx": {n: v[3] for n, v in REG.items() if v[3]},
 "scenes": S, "figures": F["figures"],
 "glossary": [
  ["Alyonushka", "a tender pet form of the girl's name Alyona."],
  ["Sparrowich, Ruffovich, Ivanovich", "in Russian a polite name takes the father's name too; the creatures use such names for fun."],
  ["name day", "the feast of the saint a person is named after, kept like a birthday."],
  ["Petrushka", "the long-nosed hero of the Russian puppet theatre, a cousin of Punch."],
  ["ruff", "a small, prickly river fish."],
  ["verst", "a Russian measure of distance, about a kilometre."],
  ["rouble", "Russian money."],
  ["rowan", "a tree whose red berries hang on into winter."],
  ["Shiraz", "a city in Persia famous for its roses."],
  ["papyrus, lotus", "a tall reed and a water lily that grow in the Nile."],
  ["a Christmas tree for the birds", "an old custom: a sheaf of oats is put up on a pole in winter so that the birds may feast."],
 ],
 "thumb_art": "88_allfriends", "thumb_position": "50% 60%", "thumb_sub": "BEDTIME TALES<br>FULL CAST AUDIOBOOK",
 "cover_bg": ["#2c3678", "#7a5a7a"], "kids": True,
 "summary": "One little eye is asleep, the other is looking: Alyonushka's father tells her bedtime tales. A boastful Hare frightens a Wolf, an army of mosquitoes drives off a Bear, the toys have a name-day party, a Turkey is sure he is the cleverest of all, and Milk and Porridge quarrel on the stove.",
 "site_description": "Mamin-Sibiryak's bedtime tales for his little daughter, a book for children and for reading and listening together. While Alyonushka falls asleep, one eye and one ear at a time, we meet a boastful Hare, a curious Little Bug, an army of mosquitoes against a Bear, Vanka's toys at their name-day party, the last Fly of the year, a Crow who looks after a Canary, a very proud Turkey, Milk and Porridge, and at last fly round the world on a Ladybird. Ten tales and the opening lullaby, with many pictures.",
 "tags": ["Mamin-Sibiryak", "The Alyonushka Tales", "fairy tales for children", "bedtime stories", "audiobook for kids", "Russian fairy tales", "children's audiobook", "classic literature", "public domain", "English audiobook"],
 "hashtags": "#bedtimestories #fairytales #audiobookforkids #MaminSibiryak #publicdomain",
 "playlist": "PLVuswr3XMg9E", "text_note": "", "shot_seconds": 15,
 "ru": {
  "title": "Алёнушкины сказки", "author": "Дмитрий Мамин-Сибиряк", "names": F["names_ru"],
  "note": "Сказки, которые Д. Н. Мамин-Сибиряк рассказывал на ночь своей маленькой дочери. Издание для семейного чтения с оригинальными иллюстрациями.",
  "source_note": "Текст с ru.wikisource.org, по изданию: Д. Н. Мамин-Сибиряк, Аленушкины сказки, 3-е изд., М.: Товарищество Кушнерев, 1900.",
  "contents": "Содержание", "back": "О тексте",
  "small": "Тексты сказок находятся в общественном достоянии. Названия частей, подписи и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
  "description": "Сказки Мамина-Сибиряка для его маленькой дочери, книга для детей и для семейного чтения и слушания. Пока Алёнушка засыпает, один глазок и одно ушко за другим, мы встречаем храброго Зайца, Козявочку, комариное войско и Медведя, игрушки на Ванькиных именинах, последнюю Муху, Ворону и Канарейку, гордого Индюка, Молочко и Кашку, а в конце летим вокруг света на Божьей Коровке.",
  "thumb_sub": "СКАЗКИ НА НОЧЬ<br>АУДИОКНИГА ПО РОЛЯМ",
  "hashtags": "#сказки #сказкинаночь #аудиосказки #МаминСибиряк #длядетей",
  "tags": ["Мамин-Сибиряк", "Алёнушкины сказки", "сказки на ночь", "аудиосказки", "аудиокнига для детей", "русские сказки", "русская классика"],
 },
}
missing = {x["art"] for x in S} | {f["art"] for f in B["figures"]} | set(B["art"].values())
missing = [n for n in missing if not os.path.exists(f"art/png/{n}.png")]
assert not missing, missing
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("book.json:", len(parts), "parts,", len(S), "scenes,", len(B["figures"]), "figures")
