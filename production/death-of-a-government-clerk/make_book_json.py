#!/usr/bin/env python3
"""Writes book.json (site-only package: no voice scripts, no video). Run in this folder."""
import json
B = {"slug": "death-of-a-government-clerk", "prefix": "The_Death_of_a_Government_Clerk", "lang": "en", "title": "The Death of a Government Clerk",
     "author": "Anton Chekhov", "author_ru": "Антон Чехов", "year": 1883, "title_original": "Смерть чиновника",
     "publication_note": "first published in the humour magazine «Осколки», 1883, No. 27, with the subtitle «Случай», signed «А. Чехонте»",
     "source_note": "Russian text from ru.wikisource.org, which follows the Complete Works and Letters in 30 volumes, vol. 2, as published by FEB (feb-web.ru); its words were compared with the FEB copy and agree. "
                    "The Wikisource editors’ footnotes were left out. English translation by Constance Garnett, Project Gutenberg ebook #13414; no omission was found against the Russian, so nothing was translated anew. "
                    "Only the typography of the English was changed, and one misprinted comma of the Gutenberg file was made a question mark.",
     "translated_from": "the Russian original, in Constance Garnett’s English translation",
     "translation_credit": {"translator": "Constance Garnett", "gutenberg_id": 13414, "url": "https://www.gutenberg.org/ebooks/13414", "status": "public domain in the United States (Project Gutenberg)"},
     "parts": ["I"], "names": {"I": "In the Stalls"}, "art": {"I": "1_sneeze"},
     "figures": [{"part": "I", "after": 16, "art": "2_reception", "caption": "In the general’s reception room", "caption_ru": "В приёмной генерала"},
                 {"part": "I", "after": 27, "art": "3_be_off", "caption": "“Be off!”", "caption_ru": "«Пошел вон!!»"},
                 {"part": "I", "after": 30, "art": "4_sofa", "caption": "On the sofa", "caption_ru": "На диване"}],
     "art_alt": {"1_sneeze": "In a theatre a small clerk, opera glass in hand, sneezes over the bald head of an old general sitting in front of him",
                 "2_reception": "The clerk bows before the general in the reception room while other petitioners wait",
                 "3_be_off": "The general, purple with rage, shouts at the clerk, who shrinks back towards the door",
                 "4_sofa": "The clerk lies on the sofa in his uniform, by a lamp, the moon in the window"},
     "glossary": [["government clerk", "in Russian <i>ekzekutor</i>, an official who looked after the housekeeping and order of a government office."],
                  ["Cloches de Corneville", "<i>The Bells of Corneville</i> (1877), a popular French operetta by Robert Planquette."],
                  ["civilian general", "a civil official of the rank equal to a general’s."],
                  ["your Excellency", "the form of address owed to a general; the clerk slurs it in Russian."],
                  ["the Arcadia", "a summer garden with a theatre in St Petersburg."],
                  ["uniform", "the <i>vitsmundir</i>, the dress coat of a civil official."],
                  ["fanfaron", "a braggart, a swaggerer."]],
     "thumb_art": "1_sneeze", "thumb_position": "50% 50%", "thumb_sub": "A STORY", "cover_bg": ["#2a1c24", "#3a2024"],
     "summary": "A minor official sneezes in the theatre on the bald head of a general from another department, and cannot stop apologising.",
     "site_description": "At the theatre a minor official, Tchervyakov, sneezes, and sees that he has spattered the bald head of a general sitting in front of him. He apologises, then apologises again, and again the next day, and the day after. Chekhov’s famous very short story about fear of rank, in Constance Garnett’s translation, with the Russian text and new illustrations.",
     "tags": ["Chekhov", "Anton Chekhov", "The Death of a Government Clerk", "Russian literature", "classic literature", "short story", "public domain"],
     "hashtags": "#Chekhov #classicliterature #russianliterature #publicdomain",
     "ru": {"title": "Смерть чиновника", "author": "Антон Чехов", "names": {"I": "В театре"}, "note": "Рассказ 1883 года. Издание для чтения с оригинальными иллюстрациями.",
            "source_note": "Текст из русской Викитеки по Полному собранию сочинений и писем в 30 томах (т. 2); сверен с копией ФЭБ (feb-web.ru): расхождений в словах нет (буквы «ё» и «е» не различались). Примечания редакторов Викитеки опущены. С печатным изданием не сверялся.",
            "contents": "Содержание", "back": "О тексте",
            "description": "В театре мелкий чиновник Червяков чихнул и увидел, что обрызгал лысину сидящего впереди генерала. Он извиняется раз, другой, приходит извиняться на следующий день и ещё раз. Знаменитый короткий рассказ Чехова о страхе перед чином, с новыми иллюстрациями."}}
T = json.load(open("translation_en.json"))["I"]
assert all(0 < f["after"] <= len(T) and f["art"] in B["art_alt"] for f in B["figures"])
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
