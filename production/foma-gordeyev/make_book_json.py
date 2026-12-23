#!/usr/bin/env python3
"""Writes book.json (site-only package: no voice scripts, no video scenes). Pictures from make_art.py, captions and positions from art_meta.json."""
import json
from make_art import ART
M = json.load(open("art_meta.json")); P = M["pictures"]; CN = M["chapter_names"]
RU = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json"))}
K = list(RU)
OPEN = {ch: n for n, (f, ch, o) in ART.items() if o}
FIG = [{"part": ch, "after": P[n]["after"], "art": n, "caption": P[n]["caption"], "caption_ru": P[n]["caption_ru"]} for n, (f, ch, o) in ART.items() if not o]
assert len(OPEN) == 13 and all(0 < f["after"] <= len(RU[f["part"]]) for f in FIG)
ALT = {n: P[n]["alt"] for n in ART}; ALT["cover"] = "Foma Gordeyev: a young man on a bank of the Volga at sunset watching a paddle steamer"
GLOSS = [
 ["barge, pumper", "Ignat begins as a water-pumper on a barge: the hand who keeps the hold dry. Later he owns barges and tugs of his own."],
 ["the Volga", "the great river of European Russia; its grain and freight trade made the merchant fortunes of the novel."],
 ["merchant", "in Russia the merchants (kupechestvo) were a separate estate with their own guilds, customs and pride, distinct from both nobility and peasants."],
 ["godfather", "Mayakin stood godfather to Foma; the tie counted almost as kinship."],
 ["pood", "a Russian weight, about 16 kilograms (36 pounds)."],
 ["rouble, kopeck", "a rouble is a hundred kopecks."],
 ["verst", "a Russian measure of distance, a little more than a kilometre (two thirds of a mile)."],
 ["kvass", "a mildly fermented drink made from rye bread."],
 ["samovar", "the Russian urn for boiling water; tea is the usual setting for a conversation."],
 ["mayor", "the head of the town council (gorodskoi golova), elected from among property owners, usually a leading merchant."],
]
B = {
 "slug": "foma-gordeyev", "prefix": "Foma_Gordeyev", "lang": "en", "title": "Foma Gordeyev", "author": "Maxim Gorky", "author_ru": "Максим Горький", "year": 1899, "title_original": "Фома Гордеев",
 "publication_note": "first published in the magazine «Жизнь» (Life), 1899",
 "source_note": ("Russian text from ru.wikisource.org («Фома Гордеев», 13 chapters), Gorky’s revised text as printed in the collected works; Wikisource took it from az.lib.ru, and no independent second source or printed edition was compared. Only obvious scan errors were corrected (list in source_fixes.json). "
                 "English translation by Herman Bernstein (1901), Project Gutenberg ebook #2709, without its introductory note; the paragraphing was adapted to the Russian. "
                 "Bernstein translated an earlier, longer version of the novel: passages that Gorky later cut and that have no Russian counterpart are not printed here, and a few passages of the revised Russian text have no English."),
 "translation_credit": {"translator": "Herman Bernstein", "year": 1901, "gutenberg_id": 2709, "url": "https://www.gutenberg.org/ebooks/2709",
   "status": "public domain in the United States (Project Gutenberg lists it so; translator died in 1935)",
   "unverified": "The Gutenberg file names the translator but gives no year; 1901 comes from the usual bibliographic record. The death year 1935 is from general knowledge, not checked here. The title page of the source reads «Foma Gordyeeff (The Man Who Was Afraid)»."},
 "translated_from": "the Russian original, in Herman Bernstein’s English translation (1901)",
 "parts": K, "names": {k: CN[k]["en"] for k in K}, "art": OPEN, "art_alt": ALT, "art_desc": ALT, "figures": FIG, "toc_num_mm": 14,
 "glossary": GLOSS, "thumb_art": M["thumb_art"], "thumb_position": "50% 50%", "thumb_sub": "A NOVEL", "cover_bg": M["cover_bg"],
 "summary": "On the Volga, the rich merchant Ignat Gordeyev leaves his fortune to his son Foma, who cannot make peace with the merchants’ world. Gorky’s first novel follows his search for a meaning in life to open revolt.",
 "site_description": ("Ignat Gordeyev began as a water-pumper on a barge and became one of the rich men of the Volga: strong, greedy, violent and open-handed by turns. His son Foma grows up with an aunt’s tales, on his father’s steamers, and under the eye of his godfather Mayakin, a shrewd old merchant with a complete philosophy of money and mastery. "
                      "When Foma inherits the business he can neither manage it nor give it up. He looks for an answer in love, in drink, among journalists and printers, and at last turns on the whole merchant society at a feast on a steamer. "
                      "Published in 1899, this was Maxim Gorky’s first novel and made a broad picture of the Russian merchant class. Fully illustrated, with the Russian text."),
 "tags": ["Gorky", "Maxim Gorky", "Foma Gordeyev", "The Man Who Was Afraid", "Russian literature", "classic literature", "novel", "merchants", "Volga", "public domain"],
 "hashtags": "#Gorky #FomaGordeyev #classicliterature #Russianliterature #publicdomain",
 "text_note": ("Herman Bernstein’s English translation (1901), aligned paragraph for paragraph with Gorky’s revised Russian text. The translation was made from an earlier version of the novel: passages Gorky later cut are not printed, and where the translation lacks a passage of the Russian text the English is empty. "
               "His spelling of names (Gordyeeff, Yozhov, Lubov) is kept."),
 "ru": {"title": "Фома Гордеев", "author": "Максим Горький", "names": {k: CN[k]["ru"] for k in K},
   "note": "Полный текст романа в тринадцати главах. Издание с иллюстрациями; есть английский перевод Германа Бернстайна.",
   "source_note": "Текст с ru.wikisource.org (по az.lib.ru), в позднейшей авторской редакции. Исправлены лишь явные ошибки распознавания (список в файле source_fixes.json). Названия глав и иллюстрации сделаны для этого издания.",
   "contents": "Содержание", "back": "О тексте",
   "small": "Текст романа находится в общественном достоянии. Названия глав и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
   "description": "Купец Игнат Гордеев, начинавший водоливом на барже, оставляет богатство сыну Фоме, но тот не может ужиться в купеческом мире. Первый роман Горького — о поисках смысла жизни и о бунте против хозяев Волги.",
   "figure_captions": "подписи под рисунками: названия глав"},
}
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(OPEN), "openers", len(FIG), "figures")
