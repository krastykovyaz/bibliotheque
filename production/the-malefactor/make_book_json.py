#!/usr/bin/env python3
"""Writes book.json. Run in this folder, then build_inputs.py."""
import json
B = {'slug': 'the-malefactor',
 'prefix': 'The_Malefactor',
 'lang': 'en',
 'title': 'The Malefactor',
 'author': 'Anton Chekhov',
 'author_ru': 'Антон Чехов',
 'year': 1885,
 'title_original': 'Злоумышленник',
 'publication_note': 'first published in «Петербургская газета», 24 July 1885, signed «А. Чехонте»',
 'source_note': 'Russian text from ru.wikisource.org (there taken from ilibrary.ru, after the Complete Works and Letters in 30 volumes, vol. 4); its '
                'words were compared with the ilibrary.ru copy and agree. English translation by Constance Garnett (“A Malefactor”), from “The Witch '
                'and Other Stories”, Project Gutenberg ebook #1944. Only the typography was changed.',
 'translated_from': 'the Russian original, in Constance Garnett’s English translation',
 'translation_credit': {'translator': 'Constance Garnett',
                        'gutenberg_id': 1944,
                        'url': 'https://www.gutenberg.org/ebooks/1944',
                        'status': 'public domain in the United States (Project Gutenberg)'},
 'parts': ['I'],
 'names': {'I': 'The Nut'},
 'art': {'I': '1_office'},
 'figures': [{'part': 'I', 'after': 2, 'art': '2_rails', 'caption': 'Found on the line by the watchman', 'caption_ru': 'Сторож застал его на линии'},
             {'part': 'I',
              'after': 17,
              'art': '3_fishing',
              'caption': 'A nut makes a fine weight for a line',
              'caption_ru': 'Лучше гайки грузила и не найти'},
             {'part': 'I',
              'after': 56,
              'art': '4_away',
              'caption': '“A brother is not responsible for a brother”',
              'caption_ru': '«Брат за брата не ответчик»'}],
 'art_alt': {'1_office': 'A thin barefoot peasant with a mop of hair stands before the investigating magistrate at a green-covered table, on which '
                         'lies an iron nut',
             '2_rails': 'The peasant sits over the rail with a spanner and a nut while the railway watchman comes along the line with a red flag',
             '3_fishing': 'The peasant fishes in the river, an iron nut hanging on his line as a weight',
             '4_away': 'Two soldiers lead the peasant out of the magistrate’s room'},
 'glossary': [['investigating magistrate', 'the official who examined a suspect and prepared the case for the court.'],
              ['mile', 'the Russian says the 141st <i>versta</i>; a versta is about two thirds of a mile.'],
              ['shillisper', 'a freshwater fish of the carp family (asp), which feeds near the surface.'],
              ['Queen of Heaven', 'a title of the Mother of God.'],
              ['Article 1081', 'of the Code of Punishments of the Russian Empire, on damage to railways.'],
              ['elder', 'the village elder, who answered for the collection of taxes and arrears.']],
 'thumb_art': '1_office',
 'thumb_position': '50% 50%',
 'thumb_sub': 'A SKETCH',
 'cover_bg': ['#3a4a36', '#9a8458'],
 'summary': 'A peasant has been caught unscrewing a nut from a railway line. He needed a weight for his fishing line, and he cannot see what the '
            'fuss is about.',
 'site_description': 'A barefoot peasant stands before an investigating magistrate. He has been caught unscrewing a nut from the railway line, and '
                     'he readily explains that nuts make excellent weights for fishing. The two cannot understand each other at all. Chekhov’s '
                     'sketch of 1885, in Constance Garnett’s translation, with the Russian text and new illustrations.',
 'tags': ['Chekhov', 'Anton Chekhov', 'The Malefactor', 'Russian literature', 'classic literature', 'short story', 'public domain'],
 'hashtags': '#Chekhov #classicliterature #russianliterature #publicdomain',
 'ru': {'title': 'Злоумышленник',
        'author': 'Антон Чехов',
        'names': {'I': 'Гайка'},
        'note': 'Сценка 1885 года. Издание для чтения с оригинальными иллюстрациями.',
        'source_note': 'Текст из русской Викитеки (по Полному собранию сочинений и писем в 30 томах, т. 4, с сайта ilibrary.ru); слова сверены с '
                       'копией ilibrary.ru: расхождений нет (буквы «ё» и «е» не различались). С печатным изданием не сверялся.',
        'contents': 'Содержание',
        'back': 'О тексте',
        'description': 'Мужика Дениса Григорьева застали за отвинчиванием гайки на железной дороге. Он охотно объясняет: из гаек получаются отличные '
                       'грузила. Следователь и мужик никак не могут понять друг друга. Сценка Чехова 1885 года с новыми иллюстрациями.',
        'publication_note': 'Впервые напечатано в «Петербургской газете» в 1885 году',
        'thumb_sub': 'СЦЕНКА<br>АУДИОКНИГА',
        'hashtags': '#Чехов #аудиокнига #русскаяклассика',
        'tags': ['Чехов', 'Антон Чехов', 'Злоумышленник', 'рассказы Чехова', 'аудиокнига', 'школьная программа', 'русская литература']}}
T = json.load(open("translation_en.json", encoding="utf-8"))
assert all(0 < f["after"] <= len(T[f["part"]]) and f["art"] in B["art_alt"] for f in B["figures"]) and set(B["art"].values()) <= set(B["art_alt"])
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json", B["slug"])
