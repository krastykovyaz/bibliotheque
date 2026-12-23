#!/usr/bin/env python3
"""Writes book.json (site-only package: no voice scripts, no video scenes). Pictures come from make_art.py, captions from review/captions_scenes.json."""
import json
from make_art import ART
T = json.load(open("translation_en.json")); RU = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json"))}
CS = json.load(open("review/captions_scenes.json"))["captions"]
K = list(RU)
ALT = {
 "attic_waiting": "A shabby attic room in St. Petersburg with green walls: a coarse-featured young woman smoking at a table, a pock-marked man beside her and a small lame man at the door",
 "blue_paper": "A young poet on an iron bed in the smoky room while a man holds a blue paper over a lit match and a woman looks on",
 "tutors_post": "An elegant gentleman in a frock coat seated before an embarrassed young man in a dark coat, a small lame man watching from the side",
 "lilies_drawing_room": "A bright drawing room with open windows and vases of lilies of the valley: a fair lady in a low chair and a red-haired dandy pulling off his gloves",
 "first_dinner": "A long dinner table in a country house: a fair lady, a young tutor, a red-haired guest and a dark-haired girl with a samovar between them",
 "name_day_church": "A village church on a name-day: a priest in gold vestments before the iconostasis, the gentry in front and peasant women and a child behind",
 "birch_wood": "A young birch wood in late May: a young man sitting on a stump looks up at a girl and a bearded man who have stopped short on the path",
 "night_drive": "A night drive through a provincial town: two men in an old carriage drawn by two horses past lit windows and a street lamp",
 "markelov_farm": "A poorly furnished lamplit room at night: a stern bearded man gestures, a young man paces and two friends sit listening",
 "boudoir": "A cosy flower-scented boudoir: a fair lady in a light dress in an armchair questions a young man seated opposite",
 "fir_grove": "A clearing among fir trees with lilies of the valley: a young man and a girl sit on the round bench around a birch trunk",
 "dinner_quarrel": "A dinner table in a country house: a red-haired dandy and a young man face each other angrily while the master of the house raises a finger",
 "factory_yard": "A sooty factory yard with a puddle and a sow with piglets: two visitors stand before a tall fair manager coming from his wing",
 "golushkin_zakuska": "A merchant’s study with a table of zakuska, bottles and glasses: a stout host fusses over three guests seated on the right",
 "public_garden": "A town public garden: a small lame man in a light suit talks to three men on a bench, a governor’s house behind the trees",
 "old_subotchevs": "An old-fashioned drawing-room: two plump old people in matching grey gowns sing beside a tiny spinet while three young men look on",
 "golushkin_banknotes": "A merchant’s dining room: a flushed host throws banknotes on the table, a small man raises both arms, two men watch",
 "portrait": "A lamplit study at night: a stern bearded man shows a young man a small framed portrait of a girl on the table, an old servant by the door",
 "birch_grove_bench": "A windy day in an old birch grove: a girl and a young man sit side by side on a fallen birch trunk",
 "paper_mill": "A paper mill with a tall chimney: a tall visitor in a black coat walks with the owner and a red-haired gentleman over the yard",
 "dinner_arjanov": "A formal dinner with printed menu cards: the lady of the house between two guests, the master at the end, a girl and a young man seated apart",
 "night_with_solomin": "A candle-lit room at night: a fair man sits astride a chair, a girl in a plaid shawl and a young man listen to him",
 "dawn_flight": "Dawn at a garden gate by a birch grove: a girl with a bundle meets a young man, a carriage waiting on the right",
 "arrival_at_factory": "A small neat room in the factory manager’s wing: two travellers in their coats before the smiling host, a plump young woman by a samovar",
 "going_to_the_people": "A plain factory room: a young man in a shabby nankin coat with a blue kerchief and a girl in a faded print dress stand before two seated friends",
 "letter_by_candle": "A young man bent over a three-legged table writing by a tallow candle, rain on the window-panes at night",
 "sermon_at_granary": "A village by a granary: a young man in a cart waves his arms before bearded peasants and a huge butcher in a white apron",
 "news_of_arrests": "A room in the factory lodge: a frightened small man brings news to a tall manager and a girl while a young man sags in the doorway",
 "carriage_to_sipiagin": "A blue carriage on a country road drawn by two horses, a grey-haired official and a small man smoking a cigar sitting inside",
 "governors_study": "A governor’s study: the governor in a dressing-gown, two gentlemen, and a bruised man in a torn coat brought in by an adjutant, a small man waiting in the corner",
 "last_talk": "A plain room in the factory lodge: a pale young man on a couch with a girl holding his hand while a tall man comes in",
 "apple_tree": "A grey drizzly day behind a lodge: an old apple tree, a dark cap lying in the wet grass and a woman running from the house",
 "petersburg_flat": "A cramped St. Petersburg flat in winter: a small lame man and a short-haired woman drink tea at a table with a samovar, a woman in the doorway",
 "cover": "Virgin Soil: a plough team on a field of deep furrows at dusk under birches and a rising moon",
}
OPEN = {ch: n for n, (f, ch, o) in ART.items() if o}
FIG = [(n, ch) for n, (f, ch, o) in ART.items() if not o]
def pick(ch):   # 1-based number of a longish narrative paragraph after the third
    for i, p in enumerate(RU[ch][3:], 4):
        if len(p) > 220 and not p.startswith("—") and T[ch][i - 1]: return i
    return 4
FIGURES = [{"part": ch, "after": pick(ch), "art": n, "caption": CS[ch]["en"], "caption_ru": CS[ch]["ru"]} for n, ch in FIG]
GLOSS = [
 ["going to the people", "the movement of the early 1870s in which young educated Russians left the towns to live and work among the peasants, hoping to rouse them; the novel’s young men and women prepare for it and try it."],
 ["the Cause", "the young radicals’ own phrase for their secret work; they speak of it in guarded words, because they are watched."],
 ["tutor", "a young man of the educated class hired to teach the children of a rich house; Nejdanov takes this post at Sipiagin’s country estate."],
 ["name-day", "the feast day of the saint whose name a person bears, celebrated like a birthday; the young Kolia’s name-day brings the household to church and to table."],
 ["zakuska", "the cold dishes, fish, caviar and spirits set out before a Russian meal; Golushkin’s tables are loaded with them."],
 ["tarantass", "a long springless Russian travelling carriage on poles; the friends drive through the night roads in one."],
 ["samovar", "the Russian urn with a tap and a chimney for boiling water; tea is the usual setting for a conversation."],
 ["verst", "a Russian measure of distance, a little more than a kilometre (two thirds of a mile)."],
 ["rouble, copeck", "a rouble is a hundred copecks; the banknotes Golushkin throws about are roubles."],
 ["governor, marshal of the nobility", "the governor was the tsar’s official in charge of a province; the marshal was the noblemen’s elected head."],
 ["Fomishka and Fimishka", "the pet names of the two old Subotchevs, the elderly couple who sing their old duets at home; the Russian names are Фомушка and Фимушка."],
 ["Revue des Deux Mondes", "a French literary and political review of the time, read by educated Russians; a copy lies on the table in Madame Sipiagina’s drawing room."],
 ["French in the text", "Turgenev’s characters from the upper class slip into French; the passages are kept as in the original, in both the English and the Russian text."],
]
B = {
 "slug": "virgin-soil", "prefix": "Virgin_Soil", "lang": "en", "title": "Virgin Soil", "author": "Ivan Turgenev", "author_ru": "Иван Тургенев", "year": 1877, "title_original": "Новь",
 "publication_note": "first published in «Вестник Европы» (The Messenger of Europe), January and February 1877",
 "source_note": ("Russian text from ru.wikisource.org («Новь», 38 chapters; Wikisource's text is itself taken from az.lib.ru), compared word for word with az.lib.ru and azbyka.ru; only obvious scan errors were corrected (52 word-level fixes: foreign letters with wrong accents in the French phrases, three stray commas and a few other misprints). "
                 "English translation by R. S. Townsend, from Project Gutenberg ebook #2466 (Everyman's Library, London: J. M. Dent; New York: E. P. Dutton, 1911), without the editor's introduction; "
                 "the paragraphing was adapted to the Russian (English sentences moved, no wording changed). The complete novel in two parts and 38 chapters; the chapter titles were added for this edition."),
 "translation_credit": {"translator": "R. S. Townsend (Rochelle S. Townsend)", "year": 1911, "gutenberg_id": 2466,
   "edition": "Everyman's Library no. 528, London: J. M. Dent & Sons; New York: E. P. Dutton, 1911 (introduction by Ernest Rhys, not included here)", "url": "https://www.gutenberg.org/ebooks/2466",
   "status": "public domain in the United States (published 1911; Project Gutenberg lists it as public domain in the USA)",
   "unverified": "The Gutenberg file names the translator but gives no year: 1911 and the Everyman number come from library and bookseller catalogues. The translator's death date was not found, so her status under life-plus-70 rules is not verified. The translation is NOT Constance Garnett's."},
 "translated_from": "the Russian original, in R. S. Townsend’s English translation (1911)",
 "epigraph": {"en": "“To turn over virgin soil it is necessary to use a deep plough going well into the earth, not a surface plough gliding lightly over the top.”—From a Farmer’s Notebook.", "ru": "«Поднимать следует новь не поверхностно скользящей сохой, но глубоко забирающим плугом». Из записок хозяина-агронома."},
 "parts": K, "names": {k: CS[k]["en"] for k in K}, "art": OPEN, "art_alt": ALT, "art_desc": ALT, "figures": FIGURES, "toc_num_mm": 14,
 "glossary": GLOSS, "thumb_art": "tutors_post", "thumb_position": "50% 50%", "thumb_sub": "A NOVEL", "cover_bg": ["#1c2038", "#3a2a22"],
 "summary": "Russia, 1868. Nejdanov, the poet son of a nobleman, and Mariana, a rebellious girl in her uncle’s house, fall in love and leave to “go to the people”. Turgenev’s last and longest novel follows the young revolutionaries, the officials who hunt them and the practical Solomin, who believes in small real work, to the tragic end.",
 "site_description": ("In a St. Petersburg attic in the spring of 1868 a circle of young radicals waits for money and for Nejdanov, a student who writes verses and doubts everything, himself the unacknowledged son of a nobleman. He takes a tutor’s post at the country house of the official Sipiagin, where he meets Mariana, the stern, high-minded niece of the lady of the house, and the two fall in love. "
                      "Then come the visits to the gloomy landowner Markelov, to Solomin, the calm factory manager who prefers one small useful deed to a hundred speeches, to the rich merchant Golushkin, and the flight, the disguises, the “going to the people”, the peasants who will not listen, and the arrests. "
                      "Turgenev, writing from Paris in 1877, drew a sympathetic and clear-eyed picture of the Populist generation, and the title comes from his epigraph about the deep plough needed to turn virgin soil. Fully illustrated; the novel is complete in 38 chapters, aligned paragraph by paragraph with the Russian."),
 "tags": ["Turgenev", "Ivan Turgenev", "Virgin Soil", "Nov", "Russian literature", "classic literature", "19th century novel", "Populists", "public domain"],
 "hashtags": "#Turgenev #VirginSoil #classicliterature #Russianliterature #publicdomain",
 "text_note": ("The complete novel, unabridged, in R. S. Townsend’s English translation (1911), aligned paragraph for paragraph with the Russian original. Townsend’s own paragraphs were re-cut to the Russian (sentences were moved, no wording changed); "
               "where he left a Russian paragraph untranslated, the English is empty, and some differences between his version and the Russian are noted in the edition’s records. Typographical scan errors were corrected; the Russian text kept exactly apart from 52 obvious scan errors."),
 "ru": {"title": "Новь", "author": "Иван Тургенев", "names": {k: CS[k]["ru"] for k in K},
   "note": "Полный текст романа для чтения, без сокращений: две части, 38 глав. Издание с иллюстрациями; русский текст приведён рядом с английским переводом Р. С. Таунсенда.",
   "source_note": "Текст с ru.wikisource.org (по az.lib.ru), сверенный со вторым источником (azbyka.ru). Исправлены лишь явные ошибки распознавания: неверные знаки над буквами во французских фразах, три лишние запятые и несколько опечаток (список исправлений в файле source_fixes.json). Роман дан полностью, в 38 главах; названия глав и иллюстрации сделаны для этого издания.",
   "contents": "Содержание", "back": "О тексте",
   "small": "Текст романа находится в общественном достоянии. Названия глав и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
   "description": "Россия, 1868 год. Нежданов, поэт и внебрачный сын дворянина, и Марианна, строптивая девушка в доме дяди, любят друг друга и уходят «в народ». Последний и самый большой роман Тургенева следует за юными революционерами, за чиновниками, которые их травят, и за практичным Соломиным, верящим в малое настоящее дело, до трагической развязки.",
   "epigraph": "«Поднимать следует новь не поверхностно скользящей сохой, но глубоко забирающим плугом». Из записок хозяина-агронома.",
   "figure_captions": "подписи под рисунками: названия глав"},
}
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(OPEN), "openers", len(FIGURES), "figures")
