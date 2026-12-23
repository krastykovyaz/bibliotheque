#!/usr/bin/env python3
"""Writes book.json of the reading edition (no voices or video)."""
import json
from make_art import PICTURES

K = [str(i) for i in range(1, 13)]
EN = ["The Wind", "Twelve Men", "The Red Guard", "The Sleigh", "Katya", "The Shots", "The Killer", "Dreariness", "The Old World", "The Blizzard", "Forward", "Ahead"]
RU = ["Ветер", "Двенадцать человек", "Красная гвардия", "Лихач", "Катя", "Выстрелы", "Убийца", "Скука", "Старый мир", "Вьюга", "Вперед", "Впереди"]
ART = ["01_wind", "02_twelve", "03_guard", "04_sleigh", "05_katya", "06_shots", "07_killer", "08_dreary", "09_old_world", "10_blizzard", "11_forward", "12_ahead"]
ALT = dict(zip(ART, [
    "A snowy night street in Petrograd: a banner for the Constituent Assembly on a rope, two passers-by struggling through the wind",
    "Twelve armed men march through the snow past bonfires",
    "Three Red Guards walk under a red flag",
    "A sleigh with a lantern and passengers races behind a dark horse",
    "Katya, a round-faced young woman in a red dress and beads, by a lamp and a window",
    "Three men with rifles fire after a sleigh that is speeding away in the snow",
    "One soldier walks with his head bowed and a scarf round his neck, behind him the others",
    "A soldier sits alone at a table by a candle, cracking seeds",
    "A man in a fur hat at a crossroads, and behind him a mongrel dog with its head low",
    "Figures of the marching men almost lost in a blizzard",
    "The men march along a wide white street behind a red flag",
    "In the blizzard a pale figure in a small crown of white roses walks ahead with a red flag; behind come the armed men and a dog",
]))
assert set(PICTURES) == set(ART)

SRC_EN = ("This English translation was made for this edition with AI (Claude) from the Russian original, line for line, keeping its rhythm and street speech; "
          "it mostly does not rhyme. The twelve sections are the author’s; their titles were made for this edition.")
SRC_RU = ("Текст из русской Викитеки (версия 2, по az.lib.ru). Слова и знаки не изменены; дефисы на месте тире заменены на тире, апострофы на месте ударений на знак ударения. "
          "Двенадцать глав принадлежат автору, их названия сделаны для этого издания.")

B = {
    "slug": "the-twelve",
    "prefix": "The_Twelve",
    "lang": "en",
    "title": "The Twelve",
    "author": "Alexander Blok",
    "author_ru": "Александр Блок",
    "year": 1918,
    "title_original": "Двенадцать",
    "publication_note": "a poem, written in January 1918 and first published the same year",
    "source_note": SRC_EN,
    "translated_from": "the Russian original, with AI (Claude)",
    "note": "A poem of Petrograd in the first winter of the revolution, written in January 1918.",
    "text_note": "A new English translation from the Russian original, made with AI (Claude), line for line, keeping the rhythm and the voice of the street. The titles of the sections were made for this edition.",
    "parts": K,
    "names": dict(zip(K, EN)),
    "art": dict(zip(K, ART)),
    "figures": [],
    "art_alt": ALT,
    "glossary": [
        ["Constituent Assembly", "the elected assembly that was to give Russia its new order; the Bolsheviks dissolved it in January 1918."],
        ["foot-cloths", "strips of cloth wound round the feet inside boots, instead of socks."],
        ["karakul", "a fur of tightly curled lambskin."],
        ["convict’s diamond", "a diamond-shaped patch sewn on the backs of convicts."],
        ["without a cross", "without the little cross worn on the neck; also, without God or conscience."],
        ["kerenkas", "small banknotes of 1917, named after Kerensky, head of the Provisional Government."],
        ["cabman", "in Russian likhach, a driver of a smart, fast cab for hire."],
        ["Mignon chocolate", "an expensive chocolate of the time."],
        ["cadets", "students of the officers’ schools."],
        ["seeds", "sunflower seeds, cracked in the teeth as a street pastime."],
        ["Give rest, O Lord", "words of the Orthodox prayer for the dead."],
        ["No city noise is to be heard", "the opening of section 9 echoes a well-known old song about a prisoner."],
        ["long-skirts", "a mocking name for a priest, after his long cassock."],
    ],
    "thumb_art": "12_ahead",
    "cover_bg": ["#0d0f16", "#eef0f4"],
    "summary": "Twelve Red Guards patrol Petrograd through a winter blizzard; one of them kills the girl he loved, and ahead of them, unseen, goes Christ.",
    "site_description": "A blizzard in Petrograd, the first winter of the revolution. Twelve armed men march through the dark, past a banner, a bourgeois, a priest and a mongrel dog; a jealous shot kills Katya, and the march goes on. Alexander Blok’s poem of 1918 in a new line-for-line English translation made with AI (Claude).",
    "tags": ["Blok", "Alexander Blok", "The Twelve", "Russian poetry", "Russian literature", "classic literature", "poem", "public domain"],
    "hashtags": "#Blok #russianpoetry #classicliterature #publicdomain",
    "ru": {
        "title": "Двенадцать",
        "author": "Александр Блок",
        "names": dict(zip(K, RU)),
        "note": "Поэма о Петрограде первой революционной зимы, написанная в январе 1918 года.",
        "source_note": SRC_RU,
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия глав и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Вьюга в Петрограде, первая зима революции. Двенадцать вооружённых людей идут сквозь темноту мимо плаката, буржуя, попа и паршивого пса; ревнивый выстрел убивает Катьку, а шаг не сбивается. Поэма Александра Блока 1918 года.",
        "hashtags": "#Блок #русскаяпоэзия #Двенадцать #общественноедостояние",
        "tags": ["Блок", "Александр Блок", "Двенадцать", "русская поэзия", "поэма"],
    },
}
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(PICTURES), "pictures")
