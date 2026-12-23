#!/usr/bin/env python3
"""From raw/*.wiki (the two Russian texts, ru.wikisource.org) and translation_lines.txt (our English, made from the Old East Slavic)
writes source_clean.json, translation_en.json and book.json.  Run in this folder."""
import json
from make_art import REG
from russian import zhukovsky, original

PREFIX = "The_Tale_of_Igors_Campaign"
PARTS = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX"]
NAMES = dict(zip(PARTS, ["Boyan", "The Campaign", "The Battle", "The Defeat", "The Dream and the Golden Word", "The Call to the Princes",
                         "Yaroslavna’s Lament", "The Escape", "The Return"]))
NAMES_RU = dict(zip(PARTS, ["Боян", "Поход", "Битва", "Поражение", "Сон и золотое слово", "Призыв к князьям", "Плач Ярославны", "Бегство", "Возвращение"]))
# where each part of Zhukovsky's text begins (the part may begin in the middle of one of his stanzas)
STARTS = {"II": "Ржут кони за Сулою", "III": "В пятницу на заре", "IV": "Были веки Трояновы", "V": "И Святославу смутный сон",
          "VI": "Где ж ты, великий князь Всеволод", "VII": "Голос Ярославнин слышится", "VIII": "Прыснуло море", "IX": "Пел Боян, песнотворец"}

T_RU, part, found = {p: [] for p in PARTS}, "I", []
for stanza in zhukovsky():
    cur = []
    for line in stanza:
        nxt = next((p for p, w in STARTS.items() if line.startswith(w)), None)
        if nxt:
            if cur:
                T_RU[part].append("\n".join(cur))
            cur, part = [], nxt
            found.append(nxt)
        cur.append(line)
    T_RU[part].append("\n".join(cur))
assert found == PARTS[1:], found
heading, orv = original()

T_EN, sec = {}, None
for block in open("translation_lines.txt", encoding="utf-8").read().strip().split("\n\n"):
    if block.startswith("## "):
        sec, _, block = block[3:].partition("\n")
        T_EN[sec] = []
    if block:
        T_EN[sec].append(block)
assert list(T_EN) == PARTS
source = [{"part": p, "paragraphs": T_RU[p], "other_blocks": []} for p in PARTS]
source.append({"part": "X", "paragraphs": ["§ " + heading] + orv, "other_blocks": []})     # printed by build_pdf_verse.py in the Russian edition
json.dump(source, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(T_EN, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def after(p, words):
    """The number (from 1) of the stanza of part p of the Russian (or English) text that holds these words."""
    hits = [n for n, x in enumerate(p, 1) if words in x]
    assert len(hits) == 1, (words, hits)
    return hits[0]


# (part, words of the Russian line, words of the English line, picture, caption, caption_ru)
FIGURES = [
    ("II", "Ржут кони за Сулою", "“Horses neigh beyond the Sula", "2_eclipse", "“The sun barred his way with darkness.”", "«Солнце дорогу ему тьмой заступило»."),
    ("III", "Ярый тур Всеволод!", "Fierce Wild Bull Vsevolod!", "4_battle", "“With their crimson shields.”", "«Щитами червлеными»."),
    ("V", "И бояре князю", "And the boyars said", "6_dream", "“And Svyatoslav saw a troubled dream.”", "«И Святославу смутный сон привиделся»."),
    ("VI", None, "You, fierce Ryurik", "7_word", "“Set foot, my lords, in the golden stirrup.”", "«Вступите, вступите в стремя златое»."),
]
figs = []
for p, w_ru, w_en, art, cap, cap_ru in FIGURES:
    for t, c in ((T_RU, cap_ru), (T_EN, cap)):
        flat = " ".join(" ".join(x for q in PARTS for x in t[q]).split()).lower()
        assert c.strip("«»“”.").rstrip(".").lower() in flat, c
    en_after = after(T_EN[p], w_en)
    ru_after = after(T_RU[p], w_ru) if w_ru else max(1, len(T_RU[p]) // 2)
    figs.append({"part": p, "after": en_after, "after_ru": ru_after, "art": art, "caption": cap, "caption_ru": cap_ru})

ART = {"I": "1_boyan", "II": "3_march", "IV": "5_kayala", "VII": "8_yaroslavna", "VIII": "9_escape", "IX": "10_return"}
book = {
    "slug": "the-tale-of-igors-campaign", "prefix": PREFIX, "lang": "en", "title": "The Tale of Igor’s Campaign", "author": "Anonymous",
    "author_ru": "Неизвестный автор", "year": 1185, "title_original": "Слово о пълку Игоревѣ",
    "publication_note": "composed in the late twelfth century, after the campaign of 1185; first printed in 1800",
    "source_note": "English translation made with AI (Claude) for this edition from the Old East Slavic original, as printed in the first "
                   "edition of 1800 (ru.wikisource.org), following accepted modern readings where that printing is faulty.",
    "translated_from": "the Old East Slavic original",
    "text_note": "A new English translation made with AI (Claude) from the Old East Slavic original. It has not been revised by a human "
                 "translator; many passages of the original are obscure and are read differently by scholars. The division into nine parts "
                 "was made for this edition.",
    "parts": PARTS, "names": NAMES, "art": ART, "figures": figs,
    "art_alt": {k: v[1] for k, v in REG.items()}, "focus": {k: v[2] for k, v in REG.items()}, "fx": {k: v[3] for k, v in REG.items() if v[3]},
    "glossary": [
        ["Rus", "the old lands of the eastern Slavs, ruled by many princes under Kiev."],
        ["Polovtsians", "the Cumans, nomads of the southern steppe."],
        ["Boyan", "a court poet of an earlier age, known chiefly from this work."],
        ["Veles, Stribog, Dazhbog, Khors", "gods of the old Slavs: of cattle and song, of the winds, and of the sun."],
        ["Div", "a creature of ill omen."],
        ["Troyan", "a figure of the ancient past whose meaning is disputed."],
        ["Karna and Zhlya", "personified lament and grief."],
        ["Kayala", "the river of the defeat; which river it was is not known."],
        ["nogata, rezana", "small coins: at such a price captives would be cheap."],
        ["eight minds", "Yaroslav of Galich is called Osmomysl, a man of great wisdom."],
        ["Huns", "a bookish name for the peoples of the steppe."],
        ["Bus, Sharokan", "a ruler of the ancient past, and a Polovtsian khan beaten by the Rus."],
        ["Pirogoshcha", "a church of the Mother of God in Kiev."],
        ["Ovlur", "the Polovtsian who helped Igor to escape."],
    ],
    "thumb_art": "3_march", "cover_bg": ["#1a1c40", "#4a3a26"],
    "summary": "In 1185 Prince Igor leads his regiments into the steppe against the Polovtsians, in spite of an eclipse of the sun. He is "
               "beaten and taken captive, and escapes. The great poem of old Rus.",
    "site_description": "Prince Igor rides out against the Polovtsians although the sun has darkened over his army. The poem follows him "
                        "through battle, defeat and captivity: the dream and the golden word of the great prince of Kiev, the lament of "
                        "Yaroslavna on the wall of Putivl, and the flight home across the steppe. The great poem of old Rus, composed in "
                        "the late twelfth century, in a new English translation made with AI (Claude) from the Old East Slavic.",
    "tags": ["The Tale of Igor’s Campaign", "Slovo", "Old Russian literature", "Prince Igor", "epic poem", "classic literature", "Russian literature", "public domain"],
    "hashtags": "#PrinceIgor #epic #poetry #russianliterature",
    "ru": {
        "title": "Слово о полку Игореве", "author": "Неизвестный автор", "names": NAMES_RU,
        "note": "Переложение В. А. Жуковского (1817—1819) и древнерусский подлинник по первому изданию 1800 года. Деление на части сделано для этого издания.",
        "source_note": "Переложение Жуковского и древнерусский текст (по изданию 1800 года) с ru.wikisource.org.", "contents": "Содержание", "back": "О тексте",
        "small": "Тексты находятся в общественном достоянии. Названия частей и иллюстрации сделаны для этого издания.",
        "description": "Князь Игорь ведёт полки в степь на половцев, хотя солнце померкло над войском. Битва, поражение и плен, сон и золотое слово великого князя киевского, плач Ярославны на стене Путивля и бегство домой. Великая поэма Древней Руси в переложении Жуковского и в подлиннике.",
        "tags": ["Слово о полку Игореве", "Жуковский", "князь Игорь", "древнерусская литература", "русская классика", "школьная программа"],
    },
}
json.dump(book, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print({p: len(T_RU[p]) for p in PARTS}, len(figs), "figures")
