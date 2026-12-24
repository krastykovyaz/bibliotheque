#!/usr/bin/env python3
"""Writes book.json. Run in this folder, then build_inputs.py."""
import json
B = {'slug': 'a-horsey-name',
 'prefix': 'A_Horsey_Name',
 'lang': 'en',
 'title': 'A Horsey Name',
 'author': 'Anton Chekhov',
 'author_ru': 'Антон Чехов',
 'year': 1885,
 'title_original': 'Лошадиная фамилия',
 'publication_note': 'first published in «Петербургская газета», 7 July 1885, signed «А. Чехонте»',
 'source_note': 'Russian text from ru.wikisource.org (there taken from ilibrary.ru, after the Complete Works and Letters in 30 volumes, vol. 4); its '
                'words were compared with the ilibrary.ru copy and agree. English translation by Marian Fell, from “Russian Silhouettes” (1915), '
                'Project Gutenberg ebook #66790. Only the typography was changed and one divided paragraph joined. Fell adapts the surnames for '
                'English ears, and the oats of the original are hay in hers.',
 'translated_from': 'the Russian original, in Marian Fell’s English translation',
 'translation_credit': {'translator': 'Marian Fell',
                        'gutenberg_id': 66790,
                        'url': 'https://www.gutenberg.org/ebooks/66790',
                        'status': 'public domain in the United States (published 1915)'},
 'parts': ['I'],
 'names': {'I': 'The Exciseman’s Name'},
 'art': {'I': '1_advice'},
 'figures': [{'part': 'I', 'after': 12, 'art': '2_telegram', 'caption': '“What is his surname?”', 'caption_ru': '«А фамилию вот и забыл!»'},
             {'part': 'I',
              'after': 33,
              'art': '3_household',
              'caption': 'The whole house hunts for the name',
              'caption_ru': 'Вся усадьба ищет фамилию'},
             {'part': 'I', 'after': 43, 'art': '4_night', 'caption': 'At the steward’s window', 'caption_ru': 'Под окном у приказчика'},
             {'part': 'I', 'after': 53, 'art': '5_oats', 'caption': 'The doctor gives him the clue', 'caption_ru': 'Доктор спрашивает про овёс'}],
 'art_alt': {'1_advice': 'The stout general sits in an armchair with his cheek tied up while the steward offers his advice',
             '2_telegram': 'The general waits at his desk with a pen; the steward shuts his eyes and sees a horse, but not the name',
             '3_household': 'On the lawn before the house everyone thinks of horses, horseshoes and nothing at all',
             '4_night': 'By moonlight the general in his nightshirt stands at the steward’s lighted window',
             '5_oats': 'On a road through the fields the doctor in his trap stops by the steward, who suddenly has an idea'},
 'glossary': [['exciseman', 'an official who collected the duty on spirits and other goods.'],
              ['conjuror', 'here, one who “charms away” pain with whispered words.'],
              ['Saratoff', 'Saratov, a town on the Volga.'],
              ['Jacob', 'in Russian, Yakov Vasilyich.'],
              ['Hayes',
               'in Russian <i>Ovsov</i>, from <i>ovyos</i>, oats: horses’ food, so a “horsey” name. The doctor asks to buy oats; the translator '
               'turns them into hay.'],
              ['dentist, doctor', 'Chekhov has a doctor throughout.'],
              ['snapping his fingers', 'in the Russian the general thrusts two “figs” at him, a rude gesture with the thumb between the fingers.']],
 'thumb_art': '3_household',
 'thumb_position': '50% 50%',
 'thumb_sub': 'A SKETCH',
 'cover_bg': ['#6e3a30', '#8a7048'],
 'summary': 'A general has a toothache, his steward knows a man who can charm it away, and nobody can remember that man’s surname. It is something '
            'to do with horses.',
 'site_description': 'General Buldeeff’s tooth aches, and his steward knows a wonder-worker who can cure it by telegram, if only he could remember '
                     'the man’s surname. It is a horsey name, and soon the whole household is hunting for it. Chekhov’s comic sketch of 1885, in '
                     'Marian Fell’s translation, with the Russian text and new illustrations.',
 'tags': ['Chekhov', 'Anton Chekhov', 'A Horsey Name', 'Russian literature', 'classic literature', 'short story', 'public domain'],
 'hashtags': '#Chekhov #classicliterature #russianliterature #publicdomain',
 'ru': {'title': 'Лошадиная фамилия',
        'author': 'Антон Чехов',
        'names': {'I': 'Фамилия акцизного'},
        'note': 'Сценка 1885 года. Издание для чтения с оригинальными иллюстрациями.',
        'source_note': 'Текст из русской Викитеки (по Полному собранию сочинений и писем в 30 томах, т. 4, с сайта ilibrary.ru); слова сверены с '
                       'копией ilibrary.ru: расхождений нет (буквы «ё» и «е» не различались). С печатным изданием не сверялся.',
        'contents': 'Содержание',
        'back': 'О тексте',
        'description': 'У генерала Булдеева разболелись зубы. Приказчик знает человека, который их заговаривает, да вот фамилию забыл: что-то '
                       'лошадиное. И вся усадьба принимается вспоминать. Сценка Чехова 1885 года с новыми иллюстрациями.',
        'publication_note': 'Впервые напечатано в «Петербургской газете» в 1885 году',
        'thumb_sub': 'СЦЕНКА<br>АУДИОКНИГА',
        'hashtags': '#Чехов #аудиокнига #русскаяклассика',
        'tags': ['Чехов', 'Антон Чехов', 'Лошадиная фамилия', 'рассказы Чехова', 'аудиокнига', 'школьная программа', 'русская литература']}}
T = json.load(open("translation_en.json", encoding="utf-8"))
assert all(0 < f["after"] <= len(T[f["part"]]) and f["art"] in B["art_alt"] for f in B["figures"]) and set(B["art"].values()) <= set(B["art_alt"])
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json", B["slug"])
