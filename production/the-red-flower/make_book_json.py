#!/usr/bin/env python3
"""Writes book.json of the reading edition (no voices or video)."""
import json
from make_art import PICTURES

K = ["I", "II", "III", "IV", "V", "VI"]
EN = ["The Arrival", "The Night", "The Doctor’s Round", "The Garden", "The Struggle", "The Last Flower"]
RU = ["Приезд", "Ночь", "Обход", "Сад", "Борьба", "Последний цветок"]
ALT = {
    "01_hospital": "Evening: two young men walk a third up the path to a long old hospital with barred, lighted windows and great trees",
    "02_window": "A moonlit barred window with lilac, a wall and dark trees beyond; a man asleep in a bed",
    "03_round": "A doctor with a golden beard and spectacles sits on a chair and listens to the patient in a striped dressing gown; two assistants stand by the wall",
    "04_door": "The patient, seen from behind, looks through a glass door at the rainy garden and two red flowers",
    "05_garden": "The hospital garden on a fine day: a yellow dahlia on a flower mound, patients in white caps with red crosses at work, an old attendant",
    "06_poppies": "Two bright scarlet poppies among tall weeds near the porch",
    "07_supper": "Supper by lamplight: patients on a bench at a long table with painted wooden bowls",
    "08_struggle": "Night: a man lies on his bed with a closed red flower on his breast, red threads rising from it in the dark",
    "09_stove": "The patient stands before a large copper stove and watches a little white ball of ash",
    "10_stars": "A starry night: a man stands by the high stone wall under an elm and looks up at the sky",
    "11_dawn": "The garden at sunrise, with flower beds, the dahlia, elms and birds",
}


def fig(part, after, art, en, ru):
    return {"part": part, "after": after, "art": art, "caption": en, "caption_ru": ru}


SRC_EN = ("This English translation was made for this edition with AI (Claude) from the Russian original, paragraph for paragraph. "
          "The six parts are the author’s; their titles were made for this edition.")
SRC_RU = ("Текст из русской Викитеки (по Библиотеке Максима Мошкова), без изменений; примечания редакторов Викитеки опущены. "
          "Шесть частей принадлежат автору, их названия сделаны для этого издания.")

B = {
    "slug": "the-red-flower",
    "prefix": "The_Red_Flower",
    "lang": "en",
    "title": "The Red Flower",
    "author": "Vsevolod Garshin",
    "author_ru": "Всеволод Гаршин",
    "year": 1883,
    "title_original": "Красный цветок",
    "publication_note": "first published in «Отечественные записки», 1883, No. 10",
    "source_note": SRC_EN,
    "translated_from": "the Russian original, with AI (Claude)",
    "parts": K,
    "names": dict(zip(K, EN)),
    "art": dict(zip(K, ["01_hospital", "02_window", "03_round", "05_garden", "08_struggle", "10_stars"])),
    "figures": [
        fig("III", 18, "04_door", "At the glass door", "У стеклянной двери"),
        fig("IV", 3, "06_poppies", "The two flowers by the porch", "Два цветка у крыльца"),
        fig("IV", 13, "07_supper", "Supper", "Ужин"),
        fig("V", 4, "09_stove", "A little snow-white ball of ash", "Нежный снежно-белый комочек золы"),
        fig("VI", 14, "11_dawn", "Morning", "Утро"),
    ],
    "art_alt": ALT,
    "glossary": [
        ["Peter the First", "Peter the Great (1672–1725); the patient speaks in the style of an official proclamation."],
        ["blistering plaster", "a plaster that raised blisters on the skin, a common treatment of the time."],
        ["St. George", "the martyr who is shown killing a dragon, the symbol of the victory over evil."],
        ["medical assistant", "in Russian feldsher, a trained assistant who does much of a doctor’s work."],
        ["palladium", "a sacred object on which the safety of a place depends, after the image of Pallas that guarded Troy."],
        ["the red cross caps", "caps left over from war hospitals."],
        ["the old attendant’s speech", "he speaks Ukrainian."],
        ["Ahriman", "the spirit of evil in the ancient religion of Persia."],
    ],
    "thumb_art": "06_poppies",
    "cover_bg": ["#0d1230", "#2a1c22"],
    "summary": "A man brought to an asylum comes to believe that all the evil of the world is gathered in a scarlet poppy in the hospital garden, and that he alone must destroy it.",
    "site_description": "A man is brought to a crowded provincial asylum. From the glass door of the corridor he sees an unusually bright poppy in the garden, and he becomes certain that all the evil of the world is gathered in it and that he alone can overcome it. Vsevolod Garshin’s story of 1883, dedicated to the memory of Turgenev, in an English translation made with AI (Claude).",
    "tags": ["Garshin", "Vsevolod Garshin", "The Red Flower", "Russian literature", "classic literature", "short story", "public domain"],
    "hashtags": "#Garshin #classicliterature #russianliterature #publicdomain",
    "ru": {
        "title": "Красный цветок",
        "author": "Всеволод Гаршин",
        "names": dict(zip(K, RU)),
        "note": "Рассказ 1883 года. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU,
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия частей и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Больного привозят в переполненную губернскую больницу для душевнобольных. Сквозь стеклянную дверь он видит в саду необыкновенно яркий алый мак и приходит к убеждению, что в этом цветке собралось всё зло мира и что победить его может только он один. Рассказ Всеволода Гаршина 1883 года, посвящённый памяти Тургенева.",
        "hashtags": "#Гаршин #русскаяклассика #КрасныйЦветок #общественноедостояние",
        "tags": ["Гаршин", "Всеволод Гаршин", "Красный цветок", "русская классика", "рассказ"],
    },
}
assert set(PICTURES) == set(ALT) == set(B["art"].values()) | {f["art"] for f in B["figures"]}
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(PICTURES), "pictures")
