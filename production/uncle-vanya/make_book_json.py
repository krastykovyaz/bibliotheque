#!/usr/bin/env python3
"""Writes book.json (run after build_inputs.py and make_art_vanya.py). Keeps series_playlist if already set."""
import json, os
plan = json.load(open("scenes_plan.json")); old = json.load(open("book.json", encoding="utf-8")) if os.path.exists("book.json") else {}
names = {"I": "Tea in the Garden", "II": "A Night of Storm", "III": "The Professor's Plan", "IV": "The Departure"}
b = {
 "slug": "uncle-vanya", "prefix": "Uncle_Vanya", "lang": "en", "title": "Uncle Vanya", "author": "Anton Chekhov", "author_ru": "Антон Чехов", "year": 1897, "title_original": "Дядя Ваня",
 "publication_note": "scenes from country life in four acts, written about 1896, first printed in Chekhov's «Plays» (St Petersburg: Suvorin), 1897, first staged by the Moscow Art Theatre on 26 October 1899",
 "source_note": "Russian text from ru.wikisource.org (the page «Дядя Ваня (Чехов)», after the Complete Works of Chekhov, vol. 13). English translation by Marian Fell, from «Plays by Anton Tchekoff» (New York: Scribner, 1912), via Project Gutenberg ebook #1756; Project Gutenberg lists the text as public domain in the USA, and the translator died in 1938.",
 "translated_from": "the Russian original (existing English translation by Marian Fell, 1912; Project Gutenberg #1756)",
 "translation_credit": {"translator": "Marian Fell", "year": 1912, "work": "Plays by Anton Tchekoff (first series)", "publisher": "Charles Scribner's Sons, New York", "source": "Project Gutenberg ebook #1756", "gutenberg_id": 1756, "url": "https://www.gutenberg.org/ebooks/1756",
                        "status": "public domain (US publication in 1912; Project Gutenberg rights note: public domain in the USA). The Gutenberg file itself does not name the translator or the year: they are taken from Wikisource and Wikipedia, which attribute this text to Marian Fell's 1912 translation.",
                        "edits": "typography only: square brackets in stage directions become round brackets, double hyphens become dashes, italics marks are dropped, ALL-CAPS names in the prose are set in normal case; one correction in a stage direction (Voitski 'S arm -> Voitski's arm)"},
 "parts": ["I", "II", "III", "IV"], "names": names,
 "art": {"I": "1_tea", "II": "2_storm", "III": "3_sketch", "IV": "4_departure"},
 "scenes": plan["scenes"], "art_alt": plan["art_alt"], "focus": plan["focus"], "fx": plan["fx"],
 "episodes": [
  {"title": "A Cloudy Afternoon", "from_part": "I", "to_part": "II", "thumb_art": "1_tea",
   "blurb": "Three o'clock on a cloudy day. The old nurse pours tea under the poplar, the doctor complains of a wasted life, and the retired Professor arrives with his young wife. Vanya, who has worked for years to support him, cannot stop looking at her, and that night, in a storm, the household cannot sleep.",
   "title_ru": "Пасмурный день", "blurb_ru": "Третий час дня, пасмурно. Старая няня разливает чай под тополем, доктор жалуется на пропавшую жизнь, а в имение возвращается отставной профессор с молодой женой. Дядя Ваня, годами работавший на него, не может отвести от неё глаз, а ночью, в грозу, в доме никому не спится."},
  {"title": "The Professor's Plan", "from_part": "III", "to_part": "IV", "thumb_art": "3_sketch",
   "blurb": "The Professor gathers the family and announces a plan to sell the estate. Vanya, robbed of everything he lived for, fires a pistol, and misses. When the visitors leave, what is left is work: Sonia and her uncle bend over the account books and promise each other rest.",
   "title_ru": "План профессора", "blurb_ru": "Профессор собирает семью и объявляет, что собирается продать имение. Войницкий, у которого отнято всё, ради чего он жил, стреляет и промахивается. Гости уезжают, и остаётся работа: Соня и дядя склоняются над счетами и обещают друг другу отдых."}],
 "glossary": [["Ivan Petrovitch (Vanya)", "Russians are addressed by first name and patronymic: Ivan, son of Peter. Close friends and family use short forms: Vanya is Ivan, Sonia is Sofia, Helena is Elena Andreyevna. Fell writes “Voitski” for the surname Voinitsky and “Astroff” for Astrov."],
   ["Waffles", "Telegin's nickname in the village, because of his pock-marked face; in Russian, Vafla."], ["Your Excellency", "the form of address for a high official or a retired professor with a rank in the civil service; Telegin uses it to Serebrakoff."],
   ["samovar", "a metal urn with a tap and a chimney, kept boiling all day for tea; the Professor's wish for tea in the middle of the night is a household affliction."], ["privy councillor", "a high rank in the civil service (class three); Mme. Voitskaya is the widow of one."],
   ["Lent", "the forty days before Easter; the doctor went to a typhoid epidemic in the third week of Lent."], ["rouble", "the Russian unit of money, divided into 100 kopecks; the Professor lives on his estate's income, in thousands of roubles a year."],
   ["Kharkoff", "Kharkov, a city in Ukraine; Mme. Voitskaya's pamphleteer correspondent lives there."], ["Aibazofski", "Ivan Aivazovsky (1817–1900), the Russian painter of seas and storms."],
   ["the forest", "Astrov plants and protects woods in the district, and makes a map to show how the forests are disappearing; it is the doctor's life's work."]],
 "thumb_art": "1_tea", "thumb_position": "50% 50%", "thumb_sub": "A PLAY IN FOUR ACTS<br>FULL-CAST AUDIOBOOK", "cover_bg": ["#2c3a4a", "#8aa0b0"],
 "summary": "A Russian country estate, a retired Professor and his young wife, a doctor who plants forests, and an uncle who has wasted his life on a fraud. Chekhov's tragicomedy of wasted years and patient work, in a full-cast English audiobook.",
 "site_description": "Vanya Voitski and his niece Sonia have spent twenty years running the estate that supports her father, the retired Professor Serebrakoff, whom they once thought a genius. When he arrives with his beautiful young wife Helena, the household falls apart: Vanya and the doctor Astroff both fall in love with her, Sonia loves Astroff, and the Professor announces a plan to sell the estate. Chekhov's play, written about 1896 and staged by the Moscow Art Theatre in 1899, is about wasted years and the patience to go on living. Full cast, four acts, English translation by Marian Fell (1912), Russian text from the original.",
 "tags": ["Chekhov", "Anton Chekhov", "Uncle Vanya", "audiobook", "full cast audiobook", "play", "radio play", "classic literature", "Russian literature", "drama", "public domain", "English audiobook"],
 "hashtags": "#Chekhov #UncleVanya #audiobook #classicliterature #russianliterature #publicdomain", "playlist": "PLVuswr3XMg9E",
 "text_note": "Stage directions are shortened: cues of tone or of whom a speaker addresses are left out. The English is Marian Fell's 1912 translation, aligned to the Russian act by act and speech by speech; where the translation leaves out or merges a speech of the Russian text, the Russian edition keeps it.",
 "ru": {"title": "Дядя Ваня", "author": "Антон Чехов", "names": {"I": "Чай в саду", "II": "Ночь", "III": "План профессора", "IV": "Отъезд"},
        "note": "Пьеса в издании для чтения с оригинальными иллюстрациями.", "source_note": "Текст с ru.wikisource.org (страница «Дядя Ваня (Чехов)», по Полному собранию сочинений Чехова, т. 13).",
        "contents": "Содержание", "back": "О тексте",
        "small": "Текст пьесы находится в общественном достоянии. Названия действий и иллюстрации сделаны для этого издания; имя говорящего набрано заглавными. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Третий час дня, пасмурно. В имение возвращается отставной профессор Серебряков с молодой женой Еленой Андреевной. Иван Петрович Войницкий, много лет управлявший имением и посылавший профессору деньги, влюбляется в неё, как и доктор Астров, а Соня любит Астрова. Пьеса Чехова «Дядя Ваня» в четырёх действиях."}}
if "series_playlist" in old: b["series_playlist"] = old["series_playlist"]
json.dump(b, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("book.json written:", len(b["scenes"]), "scenes")
