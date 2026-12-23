#!/usr/bin/env python3
"""Writes book.json (site-only package: no voice scripts, no video). Run in this folder."""
import json
SRC_RU = ("Текст из русской Викитеки ({ed}), взятый с ilibrary.ru по Полному собранию сочинений и писем в 30 томах (т. {vol}); сверен с копией ilibrary.ru: расхождений в словах нет (буквы «ё» и «е» не различались). С печатным изданием не сверялся.")
SRC_EN = ("Russian text from ru.wikisource.org, taken from ilibrary.ru (after the Complete Works and Letters in 30 volumes, vol. {vol}); its words were compared with the ilibrary.ru copy and agree. "
          "English translation by Constance Garnett, Project Gutenberg ebook #{gid}; no omission was found against the Russian, so nothing was translated anew. Only the typography of the English was changed.")
def book(slug, prefix, title, title_ru, year, sub, vol, gid, pub, names, art, figures, alt, glossary, summary, desc, desc_ru, note_ru, bg, thumb, tags, extra_en=""):
    en = SRC_EN.format(vol=vol, gid=gid) + extra_en
    B = {"slug": slug, "prefix": prefix, "lang": "en", "title": title, "author": "Anton Chekhov", "author_ru": "Антон Чехов", "year": year,
         "title_original": title_ru, "publication_note": pub, "source_note": en, "translated_from": "the Russian original, in Constance Garnett’s English translation",
         "translation_credit": {"translator": "Constance Garnett", "gutenberg_id": gid, "url": f"https://www.gutenberg.org/ebooks/{gid}", "status": "public domain in the United States (Project Gutenberg)"},
         "parts": ["I"], "names": {"I": names[0]}, "art": {"I": art}, "figures": figures, "art_alt": alt, "glossary": glossary,
         "thumb_art": thumb, "thumb_position": "50% 50%", "thumb_sub": sub[0], "cover_bg": bg, "summary": summary, "site_description": desc,
         "tags": tags, "hashtags": "#Chekhov #classicliterature #russianliterature #publicdomain",
         "ru": {"title": title_ru, "author": "Антон Чехов", "names": {"I": names[1]}, "note": note_ru, "source_note": SRC_RU.format(vol=vol, ed=sub[1]),
                "contents": "Содержание", "back": "О тексте", "description": desc_ru}}
    T = json.load(open("translation_en.json"))["I"]
    assert all(0 < f["after"] <= len(T) and f["art"] in alt for f in figures) and art in alt
    json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
def fig(after, art, en, ru): return {"part": "I", "after": after, "art": art, "caption": en, "caption_ru": ru}

book("the-chameleon", "A_Chameleon", "A Chameleon", "Хамелеон", 1884, ("A SKETCH", "по ПСС 1974–1982"), 3, 13417,
     "first published in the humour magazine «Осколки», 1884, No. 36, signed «А. Чехонте»",
     ("The Market Square", "Базарная площадь"), "1_square",
     [fig(7, "2_finger", "The bitten finger", "Укушенный палец"), fig(17, "3_coat", "“Help me off with my coat”", "«Сними-ка с меня пальто»"), fig(26, "4_cook", "The General’s cook", "Повар генеральский")],
     {"1_square": "The police superintendent in a new grey overcoat crosses the empty market square, a red-haired policeman behind him with a sieve of gooseberries",
      "2_finger": "A half-drunk goldsmith shows the crowd his bleeding finger; a white borzoi puppy sits trembling before the police superintendent",
      "3_coat": "Under a hot sun the policeman takes the superintendent’s overcoat, while the puppy waits",
      "4_cook": "The General’s cook leads the puppy away; the superintendent turns on the goldsmith"},
     [["police superintendent", "in Russian <i>politseysky nadziratel</i>, a police officer in charge of a district of a town."],
      ["borzoi", "the Russian wolfhound, a dog for coursing, kept by the gentry."],
      ["General", "a high rank, military or civil; its holder was addressed with great deference."],
      ["let the court decide", "the Russian says the justice of the peace, a local judge introduced by the reform of 1864."],
      ["We are all equal nowadays", "a reference to the reforms of the 1860s: the end of serfdom and the new courts."],
      ["gendarmes", "the political police of the Russian Empire."]],
     "A dog has bitten a goldsmith’s finger in a market square. What the police superintendent thinks of the dog depends entirely on whose it is.",
     "A hot, empty market square. A police superintendent in a new overcoat comes upon a crowd: a white puppy has bitten a goldsmith’s finger. Is it a stray to be destroyed, or the General’s dog? The officer’s opinion changes with every new voice from the crowd. Chekhov’s short comic sketch of 1884, in Constance Garnett’s translation, with the Russian text and new illustrations.",
     "Жаркая пустая базарная площадь. Полицейский надзиратель Очумелов разбирает происшествие: щенок укусил за палец золотых дел мастера Хрюкина. Бродячая это собака, которую надо истребить, или генеральская? Мнение надзирателя меняется с каждым голосом из толпы. Сценка Чехова 1884 года с новыми иллюстрациями.",
     "Сценка 1884 года. Издание для чтения с оригинальными иллюстрациями.", ["#2c4a68", "#b99c66"], "2_finger",
     ["Chekhov", "Anton Chekhov", "A Chameleon", "The Chameleon", "Russian literature", "classic literature", "short story", "public domain"],
     " One stray quotation mark of the Gutenberg file was removed and one missing mark added.")

