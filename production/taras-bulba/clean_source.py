#!/usr/bin/env python3
"""raw/ch1.wiki ... ch12.wiki (ru.wikisource.org, «Тарас Бульба (Гоголь)/Глава I..XII»: the 1842 edition, copied from az.lib.ru text_0040) -> source_clean.json.
Compared with raw/az.html (az.lib.ru, «Редакция 1842 г.») by compare_source.py. Wikisource markup, categories and interlanguage links are removed; the hard line
breaks of the wiki text are joined; a paragraph is a block separated by a blank line (verse/epigraphs: none in the 1842 text). The chapters are numbered I-XII as published.
FIXES holds the only text corrections (obvious scan errors), each listed with the chapter."""
import json, re

ROM = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII"]
FIXES = [   # (chapter, wrong, right): the only corrections; compare_source.py shows the rest of the (spelling-only) differences from az.lib.ru
    ("I", "мать ваш у…", "мать вашу…"),                                  # 1 stray space inside a word (scan error)
    ("I", "попробует!- сказал", "попробует! — сказал"),                  # 2 dash glued to the word before it
    ("IV", "це- хинов", "цехинов"),                                     # 3 line-break hyphen left inside a word
    ("VI", "Не лютый ли ты изо всего шляхетства", "Не лютый ли ты палач мой, моя свирепая судьба? Всех ты привела к ногам моим: лучших дворян изо всего шляхетства"),  # 4 a dropped line of the wiki copy, restored from az.lib.ru (words ADDED, none removed)
    ("IV", "на свете !..", "на свете!.."),                               # 6 stray space before the punctuation
    ("VIII", "кошевой!- сказал", "кошевой! — сказал"),                    # 5 dash glued to the word before it
    ("IV", "наша мать! -. сказали", "наша мать! — сказали"),               # 15 stray «-.» for the dash
    ("III", "-Не можно ни в Турещину", "— Не можно ни в Турещину"),         # 7 hyphen for the dash at the start of a speech
    ("IV", "почти всь пропили", "почти все пропили"),                      # 8 scan error всь -> все (also 9, 10, 11)
    ("IV", "волновались всь характеры", "волновались все характеры"),     # 9
    ("V", "сом не зная", "сам не зная"),                                   # 12 scan error сом -> сам
    ("V", "как дети:коли", "как дети: коли"),                              # 13 missing space
    ("X", "Там всь лакомки", "Там все лакомки"),                            # 10
    ("XI", "Вы всь на свете", "Вы все на свете"),                           # 11
    ("XI", "-Эге-ге! — сказал гайдук", "— Эге-ге! — сказал гайдук"),       # 14 hyphen for the dash
]


def clean(raw, ch):
    raw = re.sub(r"\{\{Отексте.*?\n\}\}", "", raw, flags=re.S)
    raw = re.sub(r"\[\[(?:Категория|en|fr|uk|de|[a-z]{2,3}):[^\]]*\]\]", "", raw)
    raw = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", raw)
    raw = re.sub(r"<ref>.*?</ref>", "", raw, flags=re.S)
    raw = re.sub(r"__[A-Z]+__", "", raw)
    raw = re.sub(r"(?m)^=+ .* =+\s*$", "", raw)
    raw = raw.replace("&nbsp;", " ").replace("́", "")
    m = re.search(r".{0,30}(?:\{\{|\[\[|<|''|\|\}|&[a-z]+;).{0,30}", raw)
    assert not m, (ch, m and m.group(0))
    out = [re.sub(r"\s+", " ", p).strip() for p in re.split(r"\n\s*\n", raw)]
    out = [p for p in out if p]
    for c, a, b in FIXES:
        if c == ch:
            n = sum(p.count(a) for p in out)
            assert n == 1, (c, a, n)
            out = [p.replace(a, b) for p in out]
    return out


parts = [{"part": r, "paragraphs": clean(open(f"raw/ch{i}.wiki", encoding="utf-8").read(), r)} for i, r in enumerate(ROM, 1)]
json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print([len(x["paragraphs"]) for x in parts], sum(len(p.split()) for x in parts for p in x["paragraphs"]), "words")
