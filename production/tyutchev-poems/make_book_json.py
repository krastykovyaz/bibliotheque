#!/usr/bin/env python3
"""From raw/poems_ru.json (the Russian text, ru.wikisource) and translation_lines.txt (our English, line for line) writes source_clean.json,
translation_en.json, both voice scripts, the voice tables and book.json. Each poem is a part. Run in this folder."""
import json, re
from make_art import PICTURES

P = json.load(open("raw/poems_ru.json", encoding="utf-8"))
PARTS = [str(i) for i in range(1, len(P) + 1)]

# part: (English name, Russian name, the poem has a title of its own, picture, what the picture shows)
META = [
    ("Spring Thunderstorm", "Весенняя гроза", True, "01_storm", "A May thunderstorm over green fields: lightning, slanting rain, a rainbow, the sun and young birches by a stream"),
    ("Spring Waters", "Весенние воды", True, "02_waters", "Snowy fields with a fast blue stream of meltwater, bare birches with buds and returning birds"),
    ("Not for Nothing Winter Rages", "«Зима недаром злится…»", False, "03_winter_spring", "Winter, an old woman running off, flings snow at Spring, a girl with a wreath of flowers"),
    ("Morning in the Mountains", "Утро в горах", True, "04_mountains", "Snow peaks veiled to the middle in mist above a green valley with a winding stream"),
    ("Reluctantly and Timidly", "«Неохотно и несмело…»", False, "05_road_storm", "A storm over green cornfields: blue lightning, a dusty road, the sun looking from under the clouds"),
    ("Summer Evening", "Летний вечер", True, "06_evening", "The sun sinking into the sea as the first stars come out; the poet stands on the shore"),
    ("In the Quiet of Late Summer", "«Тихой ночью, поздним летом…»", False, "07_night_fields", "A still night of late summer: reddish stars and the moon over silvery fields of ripening grain"),
    ("There Is in Early Autumn", "«Есть в осени первоначальной…»", False, "08_early_autumn", "A clear day of early autumn: stubble, sheaves, a sickle and a spider’s web over an empty field"),
    ("Autumn Evening", "Осенний вечер", True, "09_autumn_evening", "An autumn evening: crimson and yellow trees by the water, falling leaves, the poet walking"),
    ("Leaves", "Листья", True, "10_leaves", "The wind tears the leaves from a branch and carries them past dark firs"),
    ("By the Enchantress Winter", "«Чародейкою Зимою…»", False, "11_forest", "A forest under a fringe of snow, sparkling in the low winter sun"),
    ("The Fountain", "Фонтан", True, "12_fountain", "A tall fountain in a park, its spray falling back in the sunlight, with a rainbow"),
    ("Silentium!", "Silentium!", True, "13_silence", "The poet sits with closed eyes in a dim room by a window full of stars"),
    ("Nature Is Not What You Suppose", "«Не то, что мните вы, природа…»", False, "14_nature", "A great tree on a river island under sun, moon and storm clouds"),
    ("These Poor Villages", "«Эти бедные селенья…»", False, "15_villages", "A poor village with thatched huts; a humble figure carries a cross along the muddy road"),
    ("Russia Cannot Be Grasped", "«Умом Россию не понять…»", False, "16_russia", "A wide plain with birches, a river, a ripe field and a far church under a great sky"),
    ("It Is Not Given Us to Foresee", "«Нам не дано предугадать…»", False, "17_word", "The poet writes by lamplight; his pages turn into white birds and fly out of the window"),
    ("Oh, How Murderously We Love", "«О, как убийственно мы любим…»", False, "18_rose", "A woman alone by a rainy window; a fallen rose and petals lie on the floor"),
    ("Last Love", "Последняя любовь", True, "19_last_love", "An old man on a bench and a young woman beside him in the glow of the western sky"),
    ("To K. B.", "К. Б.", True, "20_meeting", "The poet meets a lady in an autumn park where a branch has broken into blossom"),
]
NAMES = {p: m[0] for p, m in zip(PARTS, META)}
NAMES_RU = {p: m[1] for p, m in zip(PARTS, META)}


def read(path):
    """{part: [stanzas]}; a stanza is a list of lines."""
    out, part, cur = {}, None, []
    for line in open(path, encoding="utf-8").read().split("\n") + [""]:
        if line.startswith("## ") or not line.strip():
            if cur:
                out[part].append(cur)
                cur = []
            if line.startswith("## "):
                part = line[3:]
                out[part] = []
        else:
            cur.append(line)
    return out


MONTHS = {"января": "January", "февраля": "February", "июня": "June", "июля": "July", "августа": "August", "ноября": "November", "декабря": "December"}


def date_en(d):
    if not d:
        return ""
    d = d.replace("Карлсбад,", "Carlsbad,").replace(" г.", "")
    for ru_, en_ in MONTHS.items():
        d = d.replace(ru_, en_)
    assert not re.search("[А-Яа-я]", d), d
    return d


ru = {p: x["stanzas"] for p, x in zip(PARTS, P)}
en = read("translation_lines.txt")
assert list(en) == PARTS
for p in PARTS:
    a, b = [len(s) for s in ru[p]], [len(s) for s in en[p]]
    assert a == b, (p, a, b)

T_RU = {p: ["\n".join(s) for s in ru[p]] + (["§ " + x["date"]] if x["date"] else []) for p, x in zip(PARTS, P)}
T_EN = {p: ["\n".join(s) for s in en[p]] + (["§ " + date_en(x["date"])] if x["date"] else []) for p, x in zip(PARTS, P)}
dump = lambda o, f: json.dump(o, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
dump([{"part": p, "paragraphs": T_RU[p], "other_blocks": []} for p in PARTS], "source_clean.json")
dump(T_EN, "translation_en.json")

# voice scripts: paragraph 1 = the title (only for a poem that has one), paragraphs 2.. = the stanzas; the same numbering in both languages; dates are not read
PREFIX = "Tyutchev_Poems"
INTRO = {"en": "Fyodor Tyutchev. Selected Poems.", "ru": "Фёдор Тютчев. Избранные стихи."}
first_row = {}
for lang, T, names, fn in (("en", en, NAMES, f"{PREFIX}_voice_script.json"), ("ru", ru, NAMES_RU, f"{PREFIX}_voice_script_ru.json")):
    rows = []
    for p, m in zip(PARTS, META):
        head = ([INTRO[lang]] if p == "1" else []) + ([names[p] if names[p][-1] in ".!?" else names[p] + "."] if m[2] else [])
        texts = ([(1, " ".join(head))] if head else []) + [(n + 2, "\n".join(s)) for n, s in enumerate(T[p]) if any(c.isalpha() for c in "".join(s))]
        for n, t in texts:
            if lang == "en" and p not in first_row:
                first_row[p] = len(rows) + 1
            rows.append({"id": len(rows) + 1, "part": p, "paragraph": n, "speaker": "NARRATOR", "text": t})
    dump(rows, fn)
for fn in ("voices_gemini.json", "voices_gemini_en.json"):
    json.dump({"NARRATOR": {"voice": "Charon", "style": ""}}, open(fn, "w"), indent=1)
json.dump({"NARRATOR": {"voice": "bm_george", "speed": 0.95, "lang": "en-gb"}}, open("voices_kokoro.json", "w"), indent=1)   # run_book.py's check wants the file

SRC_EN = ("The English translation, line for line, was made for this edition with AI (Claude) from the Russian originals; it keeps the lines and "
          "stanzas of each poem and seldom rhymes. The choice of the poems and their order were made for this edition.")
SRC_RU = ("Тексты по русской Викитеке: по Полному собранию сочинений и писем Ф. И. Тютчева (2002—2005); «Весенняя гроза», «Тихой ночью, поздним "
          "летом…» и «Есть в осени первоначальной…» — по изданию «Лирика» (1966). Подбор и порядок стихотворений сделаны для этого издания.")
NOTE = "Twenty lyric poems by Fyodor Tyutchev, among them the ones every Russian schoolchild reads: the seasons, nature, silence, Russia and love."
NOTE_RU = "Двадцать стихотворений, среди них любимые со школы: о временах года, о природе, молчании, России и любви."
ALT = {m[3]: m[4] for m in META}
assert set(PICTURES) == set(ALT)
B = {
    "slug": "tyutchev-poems", "prefix": PREFIX, "lang": "en", "title": "Selected Poems", "author": "Fyodor Tyutchev", "author_ru": "Фёдор Тютчев",
    "year": "1828–1870", "title_original": "Избранные стихи", "publication_note": "written between 1828 and 1870",
    "source_note": SRC_EN, "translated_from": "the Russian originals, with AI (Claude) for this edition",
    "note": NOTE, "text_note": "A new English translation made with AI (Claude), line for line.",
    "parts": PARTS, "names": NAMES, "art": {p: m[3] for p, m in zip(PARTS, META)}, "art_alt": ALT,
    "scenes": [{"id": first_row[p], "art": m[3]} for p, m in zip(PARTS, META)],
    "focus": {},
    "fx": {"01_storm": "rain", "05_road_storm": "rain", "10_leaves": "leaves", "11_forest": "snow", "13_silence": "flicker"},
    "shot_seconds": 15,
    "glossary": [
        ["Hebe", "in Greek myth the goddess of youth, cup-bearer of the gods."],
        ["Zeus’s eagle", "the bird of the king of the gods, which Hebe is feeding."],
        ["zephyrs", "soft, warm west winds."],
        ["Silentium!", "Latin for “Silence!”."],
        ["the lines of dots", "in “Nature Is Not What You Suppose” they stand for two stanzas that the censor removed from the first printing (1836); they have not survived."],
        ["a servant’s form", "Christ, who in the Christian phrase took upon himself the form of a servant."],
        ["K. B.", "the initials over the poem; they are usually read as Baroness Krüdener, whom Tyutchev had known since his youth."],
        ["Carlsbad", "a spa town in Bohemia, now Karlovy Vary."],
    ],
    "thumb_art": "01_storm", "cover_bg": ["#161e40", "#4b6f3a"],
    "summary": "Twenty of Tyutchev’s best-known lyrics: spring thunder, autumn leaves, the winter forest, silence, Russia and late love.",
    "site_description": "Twenty lyric poems by Fyodor Tyutchev (1803–1873), from “Spring Thunderstorm” and “Silentium!” to “Russia Cannot Be Grasped” and “I met you”, in an English translation made for this edition with AI (Claude), line for line.",
    "tags": ["Tyutchev", "Fyodor Tyutchev", "Russian poetry", "lyric poems", "Silentium", "classic literature", "Russian literature", "public domain"],
    "hashtags": "#Tyutchev #poetry #russianliterature #publicdomain",
    "ru": {
        "title": "Избранные стихи", "author": "Фёдор Тютчев", "names": NAMES_RU, "note": NOTE_RU, "source_note": SRC_RU, "contents": "Содержание", "back": "О тексте",
        "small": "Стихотворения находятся в общественном достоянии. Подбор и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Двадцать стихотворений Фёдора Тютчева (1803—1873): «Весенняя гроза», «Весенние воды», «Чародейкою Зимою…», «Есть в осени первоначальной…», «Silentium!», «Умом Россию не понять…», «Я встретил вас…» и другие.",
        "hashtags": "#Тютчев #стихи #поэзия #русскаяклассика",
        "tags": ["Тютчев", "Фёдор Тютчев", "стихи Тютчева", "Весенняя гроза", "русская поэзия", "русская классика", "школьная программа"],
    },
}
dump(B, "book.json")
cyr = sum(len(re.findall(r"[А-Яа-яЁё\u0301]+", t)) for p in PARTS for t in T_RU[p])
lat = sum(len(re.findall(r"[A-Za-z]+(?:[’'-][A-Za-z]+)*", t)) for p in PARTS for t in T_EN[p])
print(f"{sum(len(s) for p in PARTS for s in ru[p])} lines; words RU {cyr}, EN {lat}; {len(PICTURES)} pictures")
