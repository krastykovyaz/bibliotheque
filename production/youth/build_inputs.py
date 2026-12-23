#!/usr/bin/env python3
"""Youth: translation_en.json, source_clean.json and book.json from tr/chNN.json, raw/clean.json and art_src/meta_*.json.
Reading edition only: no voice script, no scenes."""
import json, glob, re
raw = json.load(open("raw/clean.json", encoding="utf-8"))
def roman(n):
    s = ""
    for v, r in ((40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")):
        while n >= v: s += r; n -= v
    return s
RO = [roman(i) for i in range(1, 46)]
EN_NAMES = ["What I Consider the Beginning of Youth", "Spring", "Dreams", "Our Family Circle", "Rules", "Confession", "The Drive to the Monastery",
            "The Second Confession", "How I Prepared for the Examination", "The History Examination", "The Mathematics Examination", "The Latin Examination",
            "I Am Grown Up", "How Volodya and Dubkov Occupied Themselves", "I Am Congratulated", "The Quarrel", "I Get Ready to Pay Calls", "The Valakhins",
            "The Kornakovs", "The Ivins", "Prince Ivan Ivanovich", "An Intimate Talk with My Friend", "The Nekhlyudovs", "Love", "I Become Acquainted",
            "I Show Myself to the Best Advantage", "Dmitri", "In the Country", "Relations between the Girls and Ourselves", "My Occupations", "Comme il faut",
            "Youth", "The Neighbours", "Father’s Marriage", "How We Took the News", "The University", "Affairs of the Heart", "Society", "The Carouse",
            "Friendship with the Nekhlyudovs", "Friendship with Nekhlyudov", "Our Stepmother", "New Comrades", "Zukhin and Semyonov", "I Fail"]
# XL and XLI carry the same title in the Russian («Дружба с Нехлюдовым»)
EN_NAMES[39] = EN_NAMES[40] = "Friendship with Nekhlyudov"
T, S = {}, []
for p, c in zip(RO, raw):
    en = json.load(open(f"tr/ch{c['num']:02d}.json", encoding="utf-8"))
    assert len(en) == len(c["paras"]), (c["num"], len(en), len(c["paras"]))
    T[p] = [re.sub(r"\s+", " ", t).strip() for t in en]; assert all(T[p])
    S.append({"part": p, "paragraphs": c["paras"], "other_blocks": []})
json.dump(T, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(S, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
art, alt = {}, {}
for f in sorted(glob.glob("art_src/meta_*.json")):
    for m in json.load(open(f, encoding="utf-8")):
        art[RO[m["ch"] - 1]] = m["art"]; alt[m["art"]] = m["alt"]
assert len(art) == 45
art = {p: art[p] for p in RO}
B = {"slug": "youth", "prefix": "Youth", "lang": "en", "title": "Youth", "author": "Leo Tolstoy", "author_ru": "Лев Толстой", "year": 1857,
 "title_original": "Юность", "publication_note": "first published in the magazine «Современник» (The Contemporary), St Petersburg, 1857",
 "source_note": "Text from ru.wikisource.org. English translation by C. J. Hogarth (Project Gutenberg #2637), checked against the Russian, with omitted passages translated and errors corrected by AI (Claude).",
 "translator": "C. J. Hogarth",
 "translated_from": "the Russian original, in C. J. Hogarth’s English translation, revised and completed against the Russian by AI (Claude)",
 "translation_credit": {"translator": "C. J. Hogarth", "gutenberg_id": 2637, "url": "https://www.gutenberg.org/ebooks/2637",
                        "status": "Project Gutenberg lists it as public domain in the United States",
                        "changes": "paragraphs re-divided as in the Russian; omissions translated (most of chapter XLIV among them), errors corrected and spellings of names updated by AI (Claude)"},
 "parts": RO, "names": dict(zip(RO, EN_NAMES)), "art": art, "art_alt": alt, "toc_num_mm": 16,
 "glossary": [["comme il faut", "“as it should be”: the young man’s code of good form, good French and clean nails."],
  ["Nicolas, Nikolenka", "Nikolai Petrovich Irtenev, who tells the story."],
  ["St.-Jérôme", "the boys’ French tutor."],
  ["drozhki", "a light open carriage, much used as a cab."],
  ["chibouk", "a long Turkish tobacco pipe."],
  ["verst", "a Russian measure of distance, about 1.07 kilometres."],
  ["Sparrow Hills", "the heights above the Moscow River, with a view over the city."],
  ["poissarde", "French for a fishwife: a coarse, common woman."]],
 "thumb_art": art["XXXII"], "thumb_position": "50% 50%", "cover_bg": ["#1d2a3a", "#e8dcc0"],
 "summary": "Nikolai Irtenev is nearly sixteen. He makes rules for a new life, passes into the university, pays calls in a student’s coat, falls in love, judges people by their French, and fails his first examinations.",
 "site_description": "The third part of Tolstoy’s autobiographical trilogy (1857), after Childhood and Boyhood. Nikolenka Irtenev, nearly sixteen, resolves to become a better man: confession and a drive to a monastery, the university entrance examinations, his first calls as a grown-up, the friendship with Dmitri Nekhlyudov, a summer in the country, his father’s second marriage, student revels, and a failure that sends him back to his Rules of Life.",
 "text_note": "C. J. Hogarth’s translation, revised and completed against the Russian by AI (Claude). French and German phrases are mostly left as Tolstoy wrote them.",
 "ru": {"title": "Юность", "author": "Лев Толстой", "names": dict(zip(RO, [c["title"] for c in raw])),
        "note": "Повесть в издании для чтения с оригинальными иллюстрациями.",
        "source_note": "Текст с ru.wikisource.org; впервые напечатано в журнале «Современник», 1857.",
        "contents": "Содержание", "back": "О тексте",
        "small": "Текст повести находится в общественном достоянии. Иностранные фразы даны как в оригинале. Иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Третья часть автобиографической трилогии Толстого (1857), после «Детства» и «Отрочества». Николеньке Иртеньеву шестнадцатый год: правила новой жизни, исповедь, университетские экзамены, первые визиты, дружба с Нехлюдовым, лето в деревне, женитьба отца, студенческие кутежи и провал, после которого он снова берётся за «Правила жизни»."}}
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(sum(len(p.split()) for x in S for p in x["paragraphs"]), "RU words,", sum(len(p.split()) for v in T.values() for p in v), "EN words")
