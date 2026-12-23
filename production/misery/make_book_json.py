#!/usr/bin/env python3
"""Writes book.json of the reading edition (no voices or video)."""
import json
from make_art import PICTURES

RU_T = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}


def fig(part, start, art, cap, cap_ru):
    """The picture follows the paragraph whose Russian text begins with `start` (both languages have the same paragraphs)."""
    body = [p for p in RU_T[part] if not p.startswith("§ ")]
    n = next(i for i, p in enumerate(body, 1) if p.replace("\xa0", " ").startswith(start))
    return {"part": part, "after": n, "art": art, "caption": cap, "caption_ru": cap_ru}


K, EN, RU = ["I"], ["A Sledge in the Snow"], ["Сани в снегу"]
ALT = {
    "01_dusk": "Dusk in a snowy city: an old sledge-driver sits bent on the box of his sledge, he and his little horse covered in snow",
    "02_officer": "An officer in a hooded greatcoat rides in the sledge behind the old driver",
    "03_young_men": "Two tall young men and a short hunchback come up to the sledge in the falling snow",
    "04_yard": "A dim room with a big stove; the old driver sits awake among the sleepers",
    "05_stable": "In the stable the old driver stands by his horse and talks to her",
}
B = {
 "slug": "misery", "prefix": "Misery", "lang": "en", "title": "Misery", "author": "Anton Chekhov", "author_ru": "Антон Чехов", "year": 1886,
 "title_original": "Тоска",
 "publication_note": "first published in «Петербургская газета», 27 January 1886",
 "source_note": "Russian text from ru.wikisource.org (after the Complete Works and Letters in 30 volumes, vol. 4). English translation by Constance Garnett, Project Gutenberg ebook #1732, checked against the Russian; no omission was found. Only the typography was changed, two misprints of the transcription were corrected and two paragraphs were divided as in the Russian. The part title was made for this edition.",
 "translated_from": "the Russian original, in Constance Garnett’s English translation",
 "translation_credit": {"translator": "Constance Garnett", "gutenberg_id": 1732, "url": "https://www.gutenberg.org/ebooks/1732", "status": "public domain in the United States (Project Gutenberg)"},
 "parts": K, "names": dict(zip(K, EN)), "art": {"I": "01_dusk"},
 "figures": [fig("I", "В знак согласия", "02_officer", "“To Vyborgskaya!”", "«На Выборгскую!»"),
             fig("I", "— Извозчик, к Полицейскому", "03_young_men", "“Cabby, to the Police Bridge!”", "«Извозчик, к Полицейскому мосту!»"),
             fig("I", "И лошадёнка, точно поняв", "04_yard", "Back at the yard", "Во дворе"),
             fig("I", "— Жуёшь?", "05_stable", "“Are you munching?”", "«Жуёшь?»")],
 "art_alt": ALT,
 "glossary": [["Vyborgskaya", "the Vyborg Side, a district of St Petersburg on the right bank of the Neva."],
              ["Police Bridge", "a bridge over the Moika on Nevsky Prospect, now the Green Bridge."],
              ["kopeck", "one hundredth of a rouble."],
              ["the yard", "the cabmen’s yard, where drivers lodged and stabled their horses."],
              ["Ionitch", "son of Iona; the dead man was called Kuzma Ionitch."]],
 "thumb_art": "01_dusk", "thumb_position": "50% 50%", "thumb_sub": "A STORY", "cover_bg": ["#121833", "#c8cfe0"],
 "summary": "An old sledge-driver whose son has died that week tries to tell someone about it, and finds that no one will listen.",
 "site_description": "Evening in Petersburg, wet snow. Iona Potapov, a sledge-driver, has lost his son this week, and he tries to speak of it to an officer, to three young revellers, to a porter, to another cabman. Chekhov’s short story of 1886 about grief with no one to share it, in Constance Garnett’s translation, with the Russian text and new illustrations.",
 "tags": ["Chekhov", "Anton Chekhov", "Misery", "Russian literature", "classic literature", "short story", "public domain"],
 "hashtags": "#Chekhov #classicliterature #russianliterature #publicdomain",
 "ru": {"title": "Тоска", "author": "Антон Чехов", "names": dict(zip(K, RU)), "note": "Рассказ 1886 года. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": "Текст из русской Викитеки (по Полному собранию сочинений и писем в 30 томах, т. 4), без изменений; примечания Викитеки опущены. Название части сделано для этого издания.",
        "contents": "Содержание", "back": "О тексте",
        "description": "Петербургский вечер, мокрый снег. У извозчика Ионы Потапова на этой неделе умер сын, и он пытается рассказать об этом военному, трём гулякам, дворнику, молодому извозчику. Рассказ Чехова 1886 года о горе, которым не с кем поделиться, с новыми иллюстрациями."},
}

assert set(ALT) == set(PICTURES) and {*B["art"].values(), *(f["art"] for f in B["figures"])} == set(PICTURES)
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json")
