#!/usr/bin/env python3
import json, os
D = os.path.dirname(os.path.abspath(__file__))
parts = ["✦", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "❧"]
names = ["Prologue",
         "In which an account is given of a certain worthy personage, his cerebral play and the ephemerality of being",
         "In which an account is given of a certain rendezvous fraught with consequences",
         "In which it is described how Nikolai Apollonovich Ableukhov comes to grief with his scheme",
         "In which the line of the narrative is broken",
         "In which the tale is told of a little gentleman with a wart by his nose and of a sardine tin of dreadful contents",
         "In which are related the events of a greyish little day",
         "Or: the events of a greyish little day still continue",
         "And the last",
         "Epilogue"]
ru_names = ["Пролог",
            "В которой повествуется об одной достойной особе, ее умственных играх и эфемерности бытия",
            "В которой повествуется о некой свидании, чреватом последствиями",
            "В которой описано, как Николай Аполлонович Аблеухов попадает с своей затеей впросак",
            "В которой ломается линия повествованья",
            "В которой повествуется о господинчике с бородавкой у носа и о сардиннице ужасного содержания",
            "В которой рассказаны происшествия серенького денька",
            "Или: происшествия серенького денька все еще продолжаются",
            "И последняя",
            "Эпилог"]
pics = ["p_point", "1_carriage", "2_domino", "3_meeting", "4_garden", "5_tin", "6_horseman", "7_cranes", "8_window", "9_egypt"]
alt = ["Two circles with a black point in the middle of a map, papers flying out from it",
       "A lacquered carriage on a foggy prospect, and a stranger with a little bundle",
       "A figure in a red domino and black mask on a little bridge at night",
       "A speaker above a crowded meeting under red flags",
       "The Summer Garden in late autumn: boarded statues, rooks and a red domino",
       "A sardine tin on a table beside a ticking watch",
       "The Bronze Horseman rearing over the roofs under a greenish moon",
       "Cranes flying over the city and a great dial widening in the evening sky",
       "A dark house at night with one window bursting into light",
       "Pyramids and the Sphinx, and a man in a cork helmet sitting on the sand"]
book = {
    "slug": "petersburg", "prefix": "Petersburg", "lang": "en", "title": "Petersburg", "author": "Andrei Bely", "author_ru": "Андрей Белый",
    "year": 1916, "title_original": "Петербург",
    "publication_note": "first published in the Sirin miscellanies, 1913–1914; as a book, 1916",
    "source_note": "The first (1913–1916) redaction. Russian text from ru.wikisource.org, after the edition of the Literary Monuments series (1981). Translated into English for this edition with AI (Claude); not taken from any published translation.",
    "parts": parts, "names": dict(zip(parts, names)), "art": dict(zip(parts, pics)), "art_alt": dict(zip(pics, alt)),
    "focus": {p: [[0.5, 0.5], [0.3, 0.6], [0.7, 0.4]] for p in pics},
    "toc_num_mm": 12, "cover_bg": ["#141829", "#0d0f13"],
    "glossary": [
        ["prospect", "a long, straight avenue; Nevsky Prospect is the chief one in Petersburg."],
        ["the Islands", "the districts across the Neva, then home to factories, workers and students."],
        ["raznochinets", "an educated man of no noble rank, the usual type of the radical intellectual."],
        ["the Bronze Horseman", "the equestrian statue of Peter the Great, which comes to life in Pushkin’s poem."],
        ["domino", "a hooded masquerade cloak worn with a half mask."],
        ["1905", "the year of strikes, mass meetings and terrorist bombs in which the novel is set."],
        ["vint", "a Russian card game related to whist."],
        ["verst, arshin", "old measures: about 1.07 km and 71 cm."]],
    "thumb_art": "2_domino", "thumb_position": "45% 50%",
    "summary": "Petersburg, October 1905. A student who has rashly promised himself to the revolutionaries is handed a bomb in a sardine tin; the man it is meant for is his own father, a senator. Andrei Bely's great Symbolist novel, translated complete.",
    "site_description": "Petersburg in the autumn of 1905: strikes, fog, meetings and masquerades. The senator Apollon Apollonovich Ableukhov rules his Institution by circular; his son Nikolai, a student of Kant who has once given a rash promise to a revolutionary party, is handed a little bundle with a sardine tin inside. The tin is a bomb, and it is meant for his father. Andrei Bely's novel of 1913–1916, one of the great works of modern European prose, in the Russian original and in a complete new English translation made with AI (Claude).",
    "tags": ["Andrei Bely", "Petersburg", "Russian literature", "Symbolism", "modernism", "classic literature", "public domain"],
    "hashtags": "#AndreiBely #Petersburg #classicliterature #Russianliterature #publicdomain",
    "translated_from": "the Russian original (translation made with AI, Claude)",
    "ru": {
        "title": "Петербург", "author": "Андрей Белый", "names": dict(zip(parts, ru_names)),
        "note": "Роман в восьми главах с прологом и эпилогом. Первая редакция (1913–1916). Издание для чтения с иллюстрациями.",
        "source_note": "Текст с ru.wikisource.org, по изданию: Андрей Белый, Петербург, Л.: Наука, 1981 (серия «Литературные памятники»). Явные ошибки сканирования исправлены.",
        "contents": "Содержание", "back": "О тексте",
        "small": "Текст романа находится в общественном достоянии. Иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Петербург, осень 1905 года. Студенту Николаю Аполлоновичу Аблеухову, давшему когда-то опрометчивое обещание революционной партии, передают узелок с сардинницей. В сардиннице бомба, и предназначена она его отцу, сенатору. Роман Андрея Белого в первой редакции.",
        "thumb_sub": "РОМАН", "hashtags": "#АндрейБелый #Петербург #русскаяклассика #роман #общественноедостояние",
        "tags": ["Андрей Белый", "Петербург", "символизм", "роман", "русская классика"]}}
json.dump(book, open(D + "/book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
