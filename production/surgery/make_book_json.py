#!/usr/bin/env python3
"""Writes book.json. Run in this folder, then build_inputs.py."""
import json
B = {'slug': 'surgery',
 'prefix': 'Surgery',
 'lang': 'en',
 'title': 'Surgery',
 'author': 'Anton Chekhov',
 'author_ru': 'Антон Чехов',
 'year': 1884,
 'title_original': 'Хирургия',
 'publication_note': 'first published in the humour magazine «Осколки», 1884, No. 32, signed «А. Чехонте»',
 'source_note': 'Russian text from ru.wikisource.org (there taken from feb-web.ru, after the Complete Works and Letters in 30 volumes, vol. 3); its '
                'words were compared with the feb-web.ru copy and agree. The English translation was made for this edition and checked against the '
                'Russian; no complete public-domain translation was found.',
 'translated_from': 'the Russian original',
 'parts': ['I'],
 'names': {'I': 'The Goat’s Foot'},
 'art': {'I': '1_room'},
 'figures': [{'part': 'I', 'after': 7, 'art': '2_mouth', 'caption': '“Open your mouth!”', 'caption_ru': '«Раскройте рот!»'},
             {'part': 'I', 'after': 21, 'art': '3_pull', 'caption': '“Pull, can’t you, pull!”', 'caption_ru': '«Да дергай же, дергай!»'},
             {'part': 'I',
              'after': 33,
              'art': '4_leaving',
              'caption': 'The sexton goes off the way he came',
              'caption_ru': 'Дьячок уходит восвояси'}],
 'art_alt': {'1_room': 'A stout medical assistant in a tussore jacket, cigar in hand, receives the big old sexton, who holds a loaf of communion '
                       'bread in a red cloth',
             '2_mouth': 'The sexton sits in a chair with his mouth open while the medical assistant comes at him with the forceps',
             '3_pull': 'The medical assistant tugs with the forceps and the sexton flings up his hand and screws up his eyes',
             '4_leaving': 'The sexton, his jaw tied up, goes to the door; the medical assistant still holds the forceps'},
 'glossary': [['medical assistant',
               'in Russian <i>feldsher</i>: a person with some medical training, short of a doctor’s; in country hospitals he often did a doctor’s '
               'work.'],
              ['sexton', 'in Russian <i>dyachok</i>: a lesser church servant who read and chanted at services.'],
              ['communion bread', '<i>prosfora</i>, a small round loaf used in the Orthodox service; here brought as a present.'],
              ['“I have mingled my drink with weeping”', 'Psalm 101 (102). The sexton mixes church phrases into his talk, some in Church Slavonic.'],
              ['goat’s foot, key', 'old dentist’s instruments for levering and twisting out teeth.'],
              ['Mount Athos', 'the monastic mountain in Greece; things brought from there were thought to have a holy power.'],
              ['church school', 'the Russian says <i>bursa</i>, a boarding school for the clergy’s sons, notorious for flogging.']],
 'thumb_art': '2_mouth',
 'thumb_position': '50% 50%',
 'thumb_sub': 'A SKETCH',
 'cover_bg': ['#2f4a44', '#9a7a50'],
 'summary': 'The doctor is away getting married, and the sexton with a raging toothache has to trust the medical assistant, who says that surgery is '
            'a trifle.',
 'site_description': 'A country hospital without its doctor. The sexton Vonmiglasov comes in with a raging toothache, and the medical assistant '
                     'Kuryatin assures him that pulling a tooth is as easy as spitting. Chekhov’s comic sketch of 1884, in a new English '
                     'translation, with the Russian text and new illustrations.',
 'tags': ['Chekhov', 'Anton Chekhov', 'Surgery', 'Russian literature', 'classic literature', 'short story', 'public domain'],
 'hashtags': '#Chekhov #classicliterature #russianliterature #publicdomain',
 'ru': {'title': 'Хирургия',
        'author': 'Антон Чехов',
        'names': {'I': 'Козья ножка'},
        'note': 'Сценка 1884 года. Издание для чтения с оригинальными иллюстрациями.',
        'source_note': 'Текст из русской Викитеки (по Полному собранию сочинений и писем в 30 томах, т. 3, с сайта feb-web.ru); слова сверены с '
                       'копией feb-web.ru: расхождений нет (буквы «ё» и «е» не различались). С печатным изданием не сверялся.',
        'contents': 'Содержание',
        'back': 'О тексте',
        'description': 'Земская больница без доктора. Дьячок Вонмигласов приходит с больным зубом, а фельдшер Курятин уверяет, что хирургия — '
                       'пустяки. Сценка Чехова 1884 года с новыми иллюстрациями.',
        'publication_note': 'Впервые напечатано в журнале «Осколки» в 1884 году',
        'thumb_sub': 'СЦЕНКА<br>АУДИОКНИГА',
        'hashtags': '#Чехов #аудиокнига #русскаяклассика',
        'tags': ['Чехов', 'Антон Чехов', 'Хирургия', 'рассказы Чехова', 'аудиокнига', 'школьная программа', 'русская литература']}}
T = json.load(open("translation_en.json", encoding="utf-8"))
assert all(0 < f["after"] <= len(T[f["part"]]) and f["art"] in B["art_alt"] for f in B["figures"]) and set(B["art"].values()) <= set(B["art_alt"])
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json", B["slug"])
