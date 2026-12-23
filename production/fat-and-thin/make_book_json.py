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

book("fat-and-thin", "Fat_and_Thin", "Fat and Thin", "Толстый и тонкий", 1883, ("A STORY", "по ПСС 1975"), 2, 13414,
     "first published in 1883",
     ("At the Station", "На вокзале"), "1_meeting",
     [fig(8, "2_family", "“My wife Luise… my son Nafanail”", "«Жена Луиза… сын мой Нафанаил»"), fig(12, "3_bow", "Two stars", "Две звезды")],
     {"1_meeting": "Two old schoolfriends, one fat and one thin, meet with open arms at a railway station; behind the thin man stand his wife, his son and their luggage",
      "2_family": "The thin man presents his family to his friend; the schoolboy holds his cap",
      "3_bow": "The thin man bows low before his friend; his son stands stiffly, his cap on the floor"},
     [["Nikolaevsky station", "a station on the Nikolaevsky railway between St Petersburg and Moscow."],
      ["Herostratus", "he burned the temple of Artemis at Ephesus to make his name remembered."],
      ["Ephialtes", "he betrayed the Spartans to the Persians at Thermopylae."],
      ["collegiate assessor", "the eighth of the fourteen classes of the Table of Ranks."],
      ["civil councillor", "the fifth class of the Table of Ranks."],
      ["privy councillor", "the third class, a very high rank; its holder was called “your Excellency”."],
      ["the Stanislav", "the Order of St Stanislaus, a common decoration for officials."],
      ["fleur d’orange", "orange-flower water or scent."],
      ["three fingers", "offering only some fingers was the manner of a superior to an inferior."]],
     "Two schoolfriends meet at a railway station and fall into each other’s arms, until the thin one learns what rank the fat one has reached.",
     "At a railway station two friends from school, a fat man and a thin man, embrace with tears of joy. Then the thin man learns that his old friend is now a privy councillor, and everything changes: his voice, his back, even his luggage. Chekhov’s very short story about rank and servility, in Constance Garnett’s translation, with the Russian text and new illustrations.",
     "На вокзале встречаются два друга детства, толстый и тонкий, и радостно обнимаются. Но тонкий узнаёт, что его приятель дослужился до тайного советника, — и меняется всё: голос, спина, даже чемоданы. Короткий рассказ Чехова о чинопочитании с новыми иллюстрациями.",
     "Рассказ 1883 года. Издание для чтения с оригинальными иллюстрациями.", ["#3a2a22", "#7a6248"], "1_meeting",
     ["Chekhov", "Anton Chekhov", "Fat and Thin", "Russian literature", "classic literature", "short story", "public domain"])
