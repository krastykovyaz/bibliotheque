#!/usr/bin/env python3
"""Writes book.json of Fet, Selected Poems. Run build_inputs.py first."""
import json
from build_inputs import NAMES, NAMES_RU, FIRST, ROMAN

# one picture for every poem: (name, description, points of interest, weather or light animation)
PICS = [
    ("01_birch", "A frosty birch with hanging branches seen through a window at a pink winter dawn", [(.5, .3), (.35, .65), (.75, .55)], "snow"),
    ("02_cat", "A cat singing with narrowed eyes beside a boy who dozes on a rug, a snowstorm behind the window", [(.35, .65), (.68, .7), (.55, .3)], "flicker"),
    ("03_plain", "A white snowy plain under a full moon with one far-off sleigh", [(.72, .25), (.4, .7), (.6, .65)], None),
    ("04_sleep", "A young woman asleep on a white pillow, her braids lying on her shoulders, in the first light of morning", [(.4, .55), (.8, .3), (.6, .7)], None),
    ("05_rider", "A rider on a galloping horse in a cloud of dust on a far road across the fields", [(.6, .6), (.3, .65), (.5, .25)], None),
    ("06_sunrise", "A young man with wild flowers stands under an open window as the sun rises over a waking spring forest", [(.3, .7), (.72, .35), (.5, .5)], "leaves"),
    ("07_stream", "A nightingale sings on a branch over a sleepy silver brook as the night turns to a rose dawn", [(.25, .35), (.6, .75), (.75, .3)], None),
    ("08_cranes", "Cranes fly south over a dark autumn field where a tumbleweed bounces before a hill", [(.55, .25), (.3, .75), (.75, .6)], "leaves"),
    ("09_evening", "A river winds away to the sunset between meadow and grove, with summer lightning in the sky", [(.6, .45), (.3, .6), (.8, .25)], None),
    ("10_rain", "A sunlit curtain of spring rain before a window, a sparrow bathing in the sand and the edge of a forest behind", [(.35, .75), (.6, .35), (.75, .6)], "rain"),
    ("11_maynight", "Young birches under a starry May sky, a nightingale singing", [(.3, .4), (.6, .25), (.7, .65)], None),
    ("12_rye", "A field of ripe rye in golden waves between a setting sun and a rising crescent moon", [(.25, .45), (.75, .25), (.55, .75)], None),
    ("13_piano", "A woman sings by an open grand piano in a dark drawing room, moonlight falling from the garden door", [(.35, .5), (.55, .65), (.8, .35)], None),
    ("14_spring", "A bright spring morning: flocks in a blue sky, willows and birches over flowing water, bees and butterflies", [(.5, .25), (.2, .6), (.75, .7)], "leaves"),
    ("15_oak", "An old oak and a birch stand in a winter blizzard with a strip of clear sky far off", [(.35, .5), (.7, .55), (.85, .3)], "snow"),
    ("16_nightflowers", "White night flowers open in the dusk after the sun has gone down behind a grove", [(.4, .7), (.7, .45), (.3, .35)], None),
    ("17_rose", "A single pink rose stands in bloom among dahlias blackened by frost in a bare autumn garden", [(.5, .45), (.25, .7), (.75, .6)], "leaves"),
    ("18_boat", "A boat is pushed off from a smooth sandy shore toward a far shore in blossom", [(.35, .7), (.7, .4), (.55, .55)], None),
    ("19_mama", "A child and his mother look out of the window at a yard white with fresh hoarfrost, a cat on the sill", [(.28, .6), (.65, .5), (.8, .3)], None),
    ("20_fir", "A fir branch hangs across a forest path where leaves whirl in the wind", [(.3, .3), (.65, .65), (.75, .4)], "leaves"),
]
assert len(PICS) == len(ROMAN)
ART = {p: PICS[i][0] for i, p in enumerate(ROMAN)}
SRC_EN = ("The English translation, line for line, was made for this edition with AI (Claude) from the Russian original; it keeps the lines and "
          "stanzas of each poem and does not rhyme.")
SRC_RU = "Тексты по русской Викитеке (страницы вида «Название (Фет)», 20 страниц), без изменений."
NOTE = "Twenty lyric poems of Afanasy Fet, 1842–1891, among them the best known from the school reading lists, in the order of their writing."
NOTE_RU = "Двадцать стихотворений Афанасия Фета 1842—1891 годов, среди них самые известные из школьной программы, в порядке их написания."
B = {
    "slug": "fet-poems", "prefix": "Fet_Poems", "lang": "en", "title": "Selected Poems", "author": "Afanasy Fet", "author_ru": "Афанасий Фет",
    "year": 1842, "title_original": "Избранные стихи", "publication_note": "twenty lyric poems written from 1842 to 1891",
    "source_note": SRC_EN, "translated_from": "the Russian original, with AI (Claude) for this edition", "note": NOTE,
    "text_note": "A new English translation made with AI (Claude), line for line.",
    "parts": ROMAN, "names": NAMES, "art": ART, "art_alt": {n: a for n, a, f, x in PICS}, "focus": {n: f for n, a, f, x in PICS},
    "fx": {n: x for n, a, f, x in PICS if x}, "scenes": [{"id": FIRST[p], "art": ART[p]} for p in ROMAN], "figures": [], "toc_num_mm": 14,
    "glossary": [
        ["Fet", "Afanasy Afanasyevich Fet (also Shenshin), 1820–1892, one of the great Russian lyric poets."],
        ["nightingale", "a small brown bird that sings at night in spring; in Russian poetry, the bird of love."],
        ["lime", "the linden tree, whose flowers smell of honey."],
        ["rye", "a grain grown for dark bread."],
        ["rook", "a black bird of the crow family that leaves Russia in autumn and returns in spring."],
        ["tumbleweed", "a dry, round plant that the wind rolls across the fields."],
        ["summer lightning", "distant flashes in the evening sky with no thunder heard."],
        ["sled", "a child’s small sledge for sliding down hills."],
    ],
    "thumb_art": "03_plain", "cover_bg": ["#121a40", "#22301f"],
    "summary": "Twenty of Afanasy Fet’s best-loved lyric poems, about spring and winter, night, music and love, in a new line-for-line English translation.",
    "site_description": "Afanasy Fet (1820–1892) wrote of the things a moment is made of: a whisper and a nightingale, frost on a birch, rain at the window, a voice singing until dawn. Twenty of his best-known poems, with a picture for each, in an English translation made for this edition with AI (Claude), line for line.",
    "tags": ["Fet", "Afanasy Fet", "Russian poetry", "lyric poetry", "Whisper timid breathing", "classic literature", "Russian literature", "public domain"],
    "hashtags": "#Fet #poetry #russianliterature #publicdomain",
    "ru": {
        "title": "Избранные стихи", "author": "Афанасий Фет", "names": NAMES_RU, "note": NOTE_RU, "source_note": SRC_RU, "contents": "Содержание", "back": "О тексте",
        "small": "Тексты стихотворений находятся в общественном достоянии. Иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Двадцать лучших лирических стихотворений Афанасия Фета: «Шёпот, робкое дыханье», «Я пришёл к тебе с приветом», «Это утро, радость эта», «Сияла ночь» и другие — о весне и зиме, о ночи, музыке и любви.",
        "hashtags": "#Фет #стихи #поэзия #русскаяклассика",
        "tags": ["Фет", "Афанасий Фет", "стихи Фета", "русская поэзия", "Шёпот робкое дыханье", "школьная программа", "русская классика"],
    },
}
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(PICS), "pictures; scenes at", [s["id"] for s in B["scenes"]])
