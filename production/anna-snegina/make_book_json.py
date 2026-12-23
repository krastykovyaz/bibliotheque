#!/usr/bin/env python3
"""From raw/wikisource_text.txt (the Russian text, ru.wikisource) and translation_lines.txt (the English, line for line) writes source_clean.json,
translation_en.json and book.json of the reading edition (no voices or video). Run in this folder."""
import json, re
from make_art import PICTURES

PARTS = ["1", "2", "3", "4", "5"]
NAMES = dict(zip(PARTS, ["Radovo and the Mill", "Kriushi", "The Lady from the House", "Pron’s Autumn", "Six Years Later"]))
NAMES_RU = dict(zip(PARTS, ["Радово и мельница", "Криуша", "Анна", "Осень Прона", "Шесть лет спустя"]))


def read(path):
    """{part: [stanzas]}; a stanza is a list of lines, ["*"] a divider."""
    out, part, cur = {}, None, []
    for line in open(path, encoding="utf-8").read().split("\n") + [""]:
        if line.startswith("## ") or not line.strip() or line == "*":
            if cur:
                out[part].append(cur)
                cur = []
            if line.startswith("## "):
                part = line[3:]
                out[part] = []
            elif line == "*":
                out[part].append(["*"])
        else:
            cur.append(line)
    return out


ru, en = read("raw/wikisource_text.txt"), read("translation_lines.txt")
assert list(ru) == list(en) == PARTS
for p in PARTS:
    a, b = [len(s) for s in ru[p]], [len(s) for s in en[p]]
    assert a == b, (p, [(i, x, y, ru[p][i][0]) for i, (x, y) in enumerate(zip(a, b)) if x != y][:3], len(a), len(b))
N = sum(len(s) for p in PARTS for s in ru[p] if s != ["*"])

EXTRA = {"ru": {"ded": "§ А. Воронскому", "note": "§ * «Липа» — подложный документ.\n(Прим. Сергея Есенина.)", "date": "§ Январь 1925\nБатум"},
         "en": {"ded": "§ To A. Voronsky", "note": "§ * A “linden”: Russian slang for a forged document.\n(Yesenin’s note.)", "date": "§ January 1925\nBatum"}}


def paragraphs(src, lang):
    out, x = {}, EXTRA[lang]
    for p in PARTS:
        ps = [x["ded"]] if p == "1" else []
        for st in src[p]:
            if st == ["*"]:
                ps.append("§ *")
                continue
            t = "\n".join("\u2003" * 4 * l.startswith(">>>>") + l.lstrip(">") for l in st)
            ps.append(t)
            if "*" in t:          # Yesenin's footnote stands under its stanza
                ps.append(x["note"])
        if p == PARTS[-1]:
            ps.append(x["date"])
        out[p] = ps
    return out


T_RU, T_EN = paragraphs(ru, "ru"), paragraphs(en, "en")
assert [len(T_RU[p]) for p in PARTS] == [len(T_EN[p]) for p in PARTS]
json.dump([{"part": p, "paragraphs": T_RU[p], "other_blocks": []} for p in PARTS], open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(T_EN, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def fig(part, first, art, cap, cap_ru):
    """The picture follows the stanza that holds the Russian words `first`; both captions are words of the text."""
    plain = [t for t in T_RU[part] if not t.startswith("§ ")]
    hits = [i for i, t in enumerate(plain) if first in t]
    assert len(hits) == 1, (part, first, hits)
    for T, c in ((T_RU, cap_ru), (T_EN, cap)):
        flat = " ".join(" ".join(T[part]).split()).lower()
        assert c.strip("«»“”.…!").lower() in flat, (part, c)
    return {"part": part, "after": hits[0] + 1, "art": art, "caption": cap, "caption_ru": cap_ru}


FIGURES = [
    fig("1", "Луна золотою порошею", "02_road", "“The moon with a golden powder”", "«Луна золотою порошею»"),
    fig("1", "Осыпан свечьми светляков", "03_mill", "“And here I am at the mill...”", "«И вот я на мельнице...»"),
    fig("1", "девушка в белой накидке", "04_cape", "“A girl in a little white cape”", "«И девушка в белой накидке»"),
    fig("2", "Гляжу, на крыльце у Прона", "06_porch", "“There’s a loud-throated muzhik din.”", "«Горластый мужицкий галдеж»."),
    fig("3", "Расстались мы с ней на рассвете", "08_dawn", "“We parted, she and I, at daybreak”", "«Расстались мы с ней на рассвете»"),
    fig("3", "Дом с мезонином", "09_house", "“The house with its attic storey”", "«Дом с мезонином»"),
    fig("5", "На красный советский флаг", "12_harbour", "“For the red of the Soviet flag.”", "«На красный советский флаг»."),
    fig("5", "Погорбившийся плетень", "13_lilac", "“The lilac brushes my face.”", "«Лицо задевает сирень»."),
]

ALT = {
    "01_radovo": "The village of Radovo in summer: houses with red iron roofs and painted shutters, gardens, poplars and ripe fields",
    "02_road": "A cart with a driver and a fair-haired passenger on a moonlit country road",
    "03_mill": "A water mill at night among firs and glowworms; an old white-bearded miller greets the poet",
    "04_cape": "At a wicket gate among lilacs a girl in a little white cape stands before a fair-haired youth",
    "05_orchard": "A morning among blossoming apple trees: an old woman brings breakfast to the poet",
    "06_porch": "Peasants argue on the porch of a log house in Kriushi while the poet stands among them",
    "07_sickbed": "The poet lies feverish on a couch by a lamp; Anna in a white dress brings a tray, the miller beside her",
    "08_dawn": "At daybreak Anna in white and the poet stand by the wicket gate among lilacs, the mill beyond",
    "09_house": "A manor house with an attic storey; Pron in a red shirt and the poet have driven up in a cart behind a bony horse",
    "10_marsh": "The poet with a gun and a dog on an autumn marsh among yellow birches, birds overhead",
    "11_gramophone": "A peasant with a pipe sits listening to a gramophone with a great brass horn, sacks of grain beside him",
    "12_harbour": "Anna on a London quay looks at a ship flying a red flag",
    "13_lilac": "A summer night: the poet, a sheepskin coat on his arm, walks by the lilacs and the gate, where the faint figure of a girl in a cape appears",
}
SRC_EN = ("The English translation, line for line, was made for this edition with AI (Claude) from the Russian original; it keeps the lines and "
          "stanzas of the poem and seldom rhymes. The names of the five parts were made for this edition.")
SRC_RU = "Текст по русской Викитеке (по Полному собранию сочинений С. А. Есенина, 1995—2002, т. 3). Названия пяти частей сделаны для этого издания."
NOTE = "A poem by Sergei Yesenin, written in January 1925: the Ryazan countryside in the years of war and revolution."
NOTE_RU = "Поэма, написанная в январе 1925 года. Издание для чтения с оригинальными иллюстрациями."

B = {
    "slug": "anna-snegina", "prefix": "Anna_Snegina", "lang": "en", "title": "Anna Snegina", "author": "Sergei Yesenin", "author_ru": "Сергей Есенин",
    "year": 1925, "title_original": "Анна Снегина", "publication_note": "written in January 1925 and first published in full the same year",
    "source_note": SRC_EN, "translated_from": "the Russian original, with AI (Claude) for this edition",
    "note": NOTE, "text_note": "A new English translation made with AI (Claude), line for line.",
    "parts": PARTS, "names": NAMES, "art": {"1": "01_radovo", "2": "05_orchard", "3": "07_sickbed", "4": "10_marsh", "5": "11_gramophone"},
    "figures": FIGURES, "art_alt": ALT,
    "glossary": [
        ["muzhik", "a Russian peasant man."],
        ["kvass", "a mild drink made from rye bread."],
        ["quitrent", "a fixed payment owed by peasants, in money or in kind."],
        ["elder", "the starshina, the headman of a rural district."],
        ["Kerensky", "head of the Provisional Government in 1917; the white horse is a mocking image of his pose as a leader."],
        ["Piter", "the familiar name of Petrograd, St Petersburg."],
        ["kulak", "literally a fist: a well-off peasant."],
        ["Liaoyang, Port Arthur", "a battle and a fortress of the war with Japan, 1904–1905."],
        ["Nerchinsk, Turukhan", "places of hard labour and exile in Siberia."],
        ["“kerenkas”, “Katies”", "paper money: the notes of Kerensky’s government and the old hundred-rouble note with Catherine the Great."],
        ["“khodyas”", "slang of the time for some of the paper money."],
        ["Denikin", "a general of the White armies in the Civil War."],
        ["flighting", "shooting woodcock or wildfowl as they fly at dusk."],
    ],
    "thumb_art": "04_cape", "cover_bg": ["#141c42", "#27331f"],
    "summary": "A poet, a deserter from the war, comes back to the Ryazan countryside in 1917 and meets the landowner’s daughter he loved at sixteen, while the village turns to revolution.",
    "site_description": "In 1917 a poet who has walked away from the war goes to rest at an old miller’s, near the village of his youth. There he meets Anna Snegina, the girl in the white cape who once told him “No”, now married, and the peasant Pron Ogloblin, who means to take the squires’ land. Yesenin’s poem of 1925, in an English translation made for this edition with AI (Claude), line for line.",
    "tags": ["Yesenin", "Sergei Yesenin", "Esenin", "Anna Snegina", "narrative poem", "Russian poetry", "classic literature", "Russian literature", "public domain"],
    "hashtags": "#Yesenin #poetry #russianliterature #publicdomain",
    "ru": {
        "title": "Анна Снегина", "author": "Сергей Есенин", "names": NAMES_RU, "note": NOTE_RU, "source_note": SRC_RU, "contents": "Содержание", "back": "О тексте",
        "small": "Текст поэмы находится в общественном достоянии. Названия частей и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "1917 год. Поэт, дезертировавший с войны, приезжает отдохнуть к старому мельнику в рязанские края. Здесь он встречает Анну Снегину — девушку в белой накидке, которая когда-то сказала ему «нет», — и крестьянина Прона Оглоблина, решившего отобрать помещичью землю. Поэма Есенина 1925 года о первой любви и о деревне в годы революции.",
        "hashtags": "#Есенин #АннаСнегина #поэзия #русскаяклассика",
        "tags": ["Есенин", "Сергей Есенин", "Анна Снегина", "поэма", "русская поэзия", "русская классика", "школьная программа"],
    },
}
assert set(PICTURES) == set(ALT) == set(B["art"].values()) | {f["art"] for f in FIGURES}
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
cyr = sum(len(re.findall(r"[А-Яа-яЁё\u0301]+", t)) for p in PARTS for t in T_RU[p])
lat = sum(len(re.findall(r"[A-Za-z]+(?:[’'-][A-Za-z]+)*", t)) for p in PARTS for t in T_EN[p])
print(f"{N} printed lines; words RU {cyr}, EN {lat}; {len(PICTURES)} pictures")
