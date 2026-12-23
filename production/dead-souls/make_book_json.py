#!/usr/bin/env python3
"""Writes translation_en.json and book.json for Dead Souls (reading edition only: no voice scripts yet)."""
import json
en = json.load(open("raw/en_paras_fixed.json", encoding="utf-8"))
json.dump(en, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
PARTS = list(en)
N = {
 "I": ("The Britchka Comes to Town", "Бричка въезжает в город"), "II": ("Manilov", "Манилов"), "III": ("Korobochka", "Коробочка"), "IV": ("Nozdrev", "Ноздрёв"),
 "V": ("Sobakevich", "Собакевич"), "VI": ("Plyushkin", "Плюшкин"), "VII": ("The Deeds of Purchase", "Купчие"), "VIII": ("Rumours and a Ball", "Слухи и бал"),
 "IX": ("The Two Ladies", "Две дамы"), "X": ("The Officials and Captain Kopeikin", "Чиновники и капитан Копейкин"),
 "XI": ("Chichikov’s Story and the Troika", "История Чичикова. Тройка"),
 "2.I": ("Volume Two: Tentetnikov", "Том второй. Тентетников"), "2.II": ("Volume Two: General Betrishchev", "Том второй. Генерал Бетрищев"),
 "2.III": ("Volume Two: Koshkarev and Petukh", "Том второй. Кошкарёв и Петух"), "2.IV": ("Volume Two: Kostanzhoglo and Khlobuev", "Том второй. Костанжогло и Хлобуев"),
 "2.V": ("Volume Two: The Last Surviving Chapter", "Том второй. Одна из последних глав")}
ART = {"I": "01_inn_arrival", "II": "02_manilov_gazebo", "III": "03_korobochka_yard", "IV": "04_tavern_nozdrev", "V": "05_sobakevich_dinner", "VI": "06_plyushkin_yard",
       "VII": "07_civil_chamber", "VIII": "08_governors_ball", "IX": "09_two_ladies", "X": "10_postmaster_story", "XI": "11_funeral_road",
       "2.I": "21_tentetnikov", "2.II": "22_general_betrishchev", "2.III": "23_petukh_dinner", "2.IV": "24_kostanzhoglo_farm", "2.V": "25_murazov_visit"}
FIGS = [
 {"part": "III", "after": 37, "art": "03b_night_gate", "caption": "Night, rain and barking dogs: Chichikov’s britchka at the gate of Korobochka’s farm.", "caption_ru": "Ночь, дождь и лай собак: бричка Чичикова у ворот Коробочки."},
 {"part": "IV", "after": 232, "art": "04b_draughts", "caption": "Nozdrev stakes the dead souls on a game with Chichikov.", "caption_ru": "Ноздрёв ставит мёртвые души на игру с Чичиковым."},
 {"part": "XI", "after": 43, "art": "11b_troika", "caption": "The troika flies on.", "caption_ru": "Тройка летит дальше."},
 {"part": "2.III", "after": 31, "art": "23b_koshkarev_office", "caption": "Colonel Koshkarev’s estate, run like a ministry of offices.", "caption_ru": "Имение полковника Кошкарёва, устроенное как министерство."},
 {"part": "2.V", "after": 63, "art": "25b_prince_speech", "caption": "The Prince faces the officials.", "caption_ru": "Князь перед чиновниками."}]
ALT = {
 "cover": "Cover: a night sky with a full moon and pale golden flames rising over a village of dark huts; a britchka with a troika of horses on the road; title Dead Souls by Nikolai Gogol.",
 "cover_ru": "Cover: a night sky with a full moon and pale golden flames rising over a village of dark huts; a britchka with a troika of horses on the road; Russian title Myortvye dushi by Nikolai Gogol.",
 "01_inn_arrival": "A smart britchka with a troika arrives at a long two-storey provincial inn, yellow above and bare brick below; two peasants discuss the wheel and a young man in tight white trousers looks on.",
 "02_manilov_gazebo": "Manilov’s estate on a hill above a pond: a gazebo called the Temple of Solitary Reflection where a fair, sweet-faced landowner stands with Chichikov, and his wife and small son on the lawn.",
 "03_korobochka_yard": "A widow’s farmyard at dawn: an old woman in a drab dress stands before her low house among hens and dogs, facing Chichikov in a lingonberry-coloured coat; the britchka waits at the fence.",
 "04_tavern_nozdrev": "A tavern table: a black-whiskered man in a red coat leans over the plates and bottles beside Chichikov and a fair-haired brother-in-law, with a hound and a pup on the floor.",
 "05_sobakevich_dinner": "A dining room hung with portraits of stern Greek heroes: a huge bear-like landlord in a brown coat, his wife in green, and Chichikov at a table carrying an enormous roast.",
 "06_plyushkin_yard": "A ruined manor with a sagging fence and heaps of rubbish: a thin grey-haired old man in a shabby coat faces Chichikov in the overgrown yard.",
 "07_civil_chamber": "The chamber of the civil court: clerks at a long green table piled with papers, a portrait of the Emperor on the wall, Chichikov and a bear-like landowner standing before the president.",
 "08_governors_ball": "The governor’s ball under three chandeliers: ladies in bright dresses and men in dark frock-coats, a slender fair girl in white, and Chichikov in his lingonberry coat.",
 "09_two_ladies": "Two provincial ladies at a tea table with a samovar, one in blue and one in rose, heads together over a piece of gossip.",
 "10_postmaster_story": "Officials sit around a long green table in the police-master’s room while the postmaster, in a dark blue coat, tells a story with a lifted hand.",
 "11_funeral_road": "A dusty town road: a coffin carried on a cart with mourners on foot, and Chichikov’s britchka stopped to let the procession pass.",
 "21_tentetnikov": "A languid young landowner in a dressing-gown sits on a worn sofa in a study of unread books while Chichikov in his lingonberry coat bows in the doorway.",
 "22_general_betrishchev": "A stout grey-haired general in a red dressing-gown on a sofa, a fair young girl in white beside the window and Chichikov bowing before them.",
 "23_petukh_dinner": "A feast at a landowner’s table: a huge sturgeon, a jolly stout host in a green coat, Chichikov, a fair young guest and two children standing by.",
 "24_kostanzhoglo_farm": "A model farm of neat fields in stripes, a windmill and cattle: a stern dark landowner points out his land to Chichikov and a fair-haired young man.",
 "25_murazov_visit": "A prison cell with a barred window and one candle: Chichikov in a dark coat sits by his box while an old man with a white beard in a plain grey coat stands before him.",
 "03b_night_gate": "A rainy night on a farm road: a britchka stands before a fence and a house with one lit window, dogs on the road.",
 "04b_draughts": "A broad-shouldered man in a red coat and Chichikov face each other across a board of black and cream squares with men set out.",
 "11b_troika": "A britchka drawn by three galloping horses at sunset over a misty plain.",
 "23b_koshkarev_office": "A bare office with shelves of ledgers and three clerks at small desks, a grey-haired colonel in a green coat and Chichikov standing in front.",
 "25b_prince_speech": "A grey-haired Prince in dark blue with a gold chain stands before a red table facing a crowd of frightened officials in a pillared hall."}
GLOSS = [
 ["Names", "A Russian has a first name, a patronymic from the father’s name and a surname: Pavel Ivanovich Chichikov is Paul, son of John. Hogarth’s spelling of Russian names differs from the usual one today: Tientietnikov is Tentetnikov, Sobakevitch is Sobakevich, Korobotchka is Korobochka, Betristchev is Betrishchev, Thetuk is Fetyuk."],
 ["Dead souls", "In Russia of 1842 landowners’ male serfs were called “souls” and were counted for the poll-tax only at the census, every few years. A serf who died between two censuses stayed on the tax roll and the owner still paid for him. Chichikov buys the names of such dead men so that he can show a large estate on paper."],
 ["Tchinovnik", "A civil servant with an official rank. The ranks formed a ladder of fourteen steps; “collegiate councillor” (Chichikov’s rank) was the sixth. A civil “General” is a high rank, not an army officer."],
 ["Britchka, tarantass, troika", "A britchka is a light spring carriage of the kind a bachelor drives; a tarantass is a heavier springless one; a troika is a team of three horses abreast."],
 ["Rouble, kopeck", "100 kopecks make a rouble. A “quarter” is a silver piece of 25 kopecks, a “piatak” is five kopecks."],
 ["Versts, desiatin, pood", "A verst is about two thirds of a mile; a desiatin is 2.86 acres; a pood is 40 Russian pounds, about 36 English pounds."],
 ["Obrok and barshchina", "Two ways of making serfs pay: obrok is a yearly money rent, barshchina is unpaid labour on the master’s land."],
 ["Samovar, shtchi, kvass", "A samovar is the Russian tea-urn; shtchi is cabbage soup; kvass is a sour, lightly fermented drink of bread."],
 ["Volume Two", "Gogol burned the finished second volume shortly before he died (1852). What survives are drafts of four chapters and one later fragment. This edition gives them as 2.I to 2.V; the text ends in mid-sentence, where the manuscript ends."],
 ["Translator’s notes", "The English text is D. J. Hogarth’s translation. His footnotes are left out of the text and the useful ones are repeated here."]]
B = {
 "slug": "dead-souls", "prefix": "Dead_Souls", "lang": "en", "title": "Dead Souls", "author": "Nikolai Gogol", "author_ru": "Николай Гоголь",
 "year": 1842, "title_original": "Мёртвые души",
 "publication_note": "Volume One first published in Moscow in 1842 under the title «The Adventures of Chichikov, or Dead Souls»; Volume Two survives only in drafts (published after Gogol’s death, 1855)",
 "source_note": ("Russian text from ru.wikisource.org (Мёртвые души, Том I, главы I–XI; Том II, главы I–IV and «Одна из последних глав»), kept as it stands there; eleven obvious scan errors are corrected (listed in source_fixes.json); "
                 "the editors’ marks of the Volume Two text (<…> and […]) and stress marks are kept. English text: «Dead Souls», translated by D. J. Hogarth, from Project Gutenberg, ebook #1081; public domain in the United States. "
                 "The translator’s introduction and footnotes are left out of the text; the useful notes are at the end."),
 "translated_from": "the Russian original (existing English translation by D. J. Hogarth; Project Gutenberg #1081)",
 "translation_credit": {"translator": "D. J. Hogarth", "year": "not stated in the Gutenberg file (the bibliography in its introduction runs to 1914, so the translation is from 1915 or earlier; usually dated 1915, J. M. Dent, Everyman’s Library — not verified from the file)",
   "work": "Dead Souls (with an introduction by John Cournos, left out here)", "source": "Project Gutenberg ebook #1081", "gutenberg_id": 1081, "url": "https://www.gutenberg.org/ebooks/1081",
   "status": "Project Gutenberg gives it as public domain in the USA",
   "edits": "typography only (line breaks joined, italics and footnote marks dropped, “--” set as an em dash, the translator’s bracketed remarks about gaps in the manuscript kept as small centred lines), plus 40 typing errors of the Gutenberg file fixed (review/en_fixes_applied.json). The translator’s romanisation and wording are kept; the many places where he omits, abridges or changes the Russian are listed in review/differences_all.json and are not repaired",
   "differences": "Hogarth’s version is free: it is longer than the Russian in most chapters and cuts or condenses others heavily (the story of Captain Kopeikin in X is about a third of the length; Plyushkin’s history and the garden in VI, the dress dialogue in IX and many digressions are missing). 823 differences were logged by nine second readers (omissions 304, mistranslations 351, additions 80, others 88): review/differences_all.json"},
 "text_note": ("The English text is D. J. Hogarth’s translation (public domain). It is a free version: parts of the Russian are cut or condensed and some phrases are mistranslated. "
               "Chapters are numbered I–XI for Volume One; 2.I–2.V are the surviving draft chapters of Volume Two, which stop where the manuscript stops."),
 "parts": PARTS, "names": {k: v[0] for k, v in N.items()}, "art": ART, "art_alt": ALT, "figures": FIGS, "toc_num_mm": 14, "glossary": GLOSS,
 "thumb_art": "01_inn_arrival", "thumb_position": "50% 50%", "thumb_sub": "A NOVEL<br>AUDIOBOOK", "cover_bg": ["#0e1428", "#3a3030"],
 "summary": "A smooth, pleasant stranger in a lingonberry-coloured coat drives into a provincial town and starts buying the names of dead serfs from the local landowners. Gogol’s 1842 comic epic of greed, vanity and the Russian road.",
 "site_description": ("Pavel Ivanovich Chichikov arrives in a provincial town in a smart britchka and quickly charms the governor, the police-master and every landowner’s table. "
   "Then he sets off to visit the neighbouring estates with a strange request: he wants to buy dead serfs, whose names are still on the tax rolls. He meets the sugary Manilov, the suspicious widow Korobochka, the liar and brawler Nozdrev, the bear-like Sobakevich and the miser Plyushkin, who lets his house and his people rot. "
   "When the scheme comes out, the town explodes in rumours, and Gogol ends the first volume with the troika flying across Russia. "
   "This edition has the whole of Volume One (11 chapters) and the surviving draft chapters of Volume Two, in D. J. Hogarth’s English version (public domain; about 137,000 words) with 21 new illustrations; the Russian original is in the Russian edition."),
 "tags": ["Gogol", "Nikolai Gogol", "Dead Souls", "Chichikov", "Myortvye dushi", "Russian literature", "classic literature", "19th century novel", "satire", "public domain", "reading edition", "English translation"],
 "hashtags": "#Gogol #DeadSouls #classicliterature #russianliterature #publicdomain #satire",
 "ru": {"title": "Мёртвые души", "author": "Николай Гоголь", "names": {k: v[1] for k, v in N.items()},
   "note": "Поэма 1842 года. Том первый полностью (одиннадцать глав) и уцелевшие главы второго тома. Издание для чтения с новыми иллюстрациями; в главах второго тома номера 2.I–2.V; названия глав придуманы для этого издания.",
   "source_note": "Текст с ru.wikisource.org («Мёртвые души», том I, главы I–XI; том II, главы I–IV и «Одна из последних глав»), как он там дан. Исправлено одиннадцать явных опечаток (список в source_fixes.json); редакторские знаки второго тома (<…> и […]) и знаки ударения сохранены. Английский перевод издания: Д. Дж. Хогарт, Project Gutenberg №1081.",
   "contents": "Содержание", "back": "О тексте", "small": "Текст поэмы находится в общественном достоянии. Названия глав и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
   "description": ("Павел Иванович Чичиков въезжает в губернский город в щегольской бричке и быстро очаровывает губернатора, полицеймейстера и хозяев всех столов. "
     "Затем он объезжает соседние имения с необычной просьбой: покупает умерших крестьян, которые ещё числятся в ревизских списках. Ему встречаются сладкий Манилов, недоверчивая Коробочка, лгун и забияка Ноздрёв, медведеподобный Собакевич и скряга Плюшкин, у которого гниют и дом и люди. "
     "Когда затея раскрывается, город кипит слухами, а первый том заканчивается птицей-тройкой, летящей по России. "
     "В издании весь первый том и уцелевшие главы второго."),
   "thumb_sub": "ПОЭМА<br>АУДИОКНИГА", "hashtags": "#Гоголь #Мёртвыедуши #русскаяклассика #общественноедостояние",
   "tags": ["Гоголь", "Николай Гоголь", "Мёртвые души", "Чичиков", "русская классика", "поэма", "сатира", "читать онлайн"]},
}
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json written:", len(PARTS), "parts,", len(FIGS), "inline figures")
