#!/usr/bin/env python3
"""From raw/wikisource_pages.json (the Russian, ru.wikisource), raw/pg54991.txt (Ivan Panin, 1888) and translations_own.json (this
edition's translations) writes source_clean.json, translation_en.json, both voice scripts, the voices files and book.json.
Each poem is a part. Run in this folder:  python3 build_inputs.py"""
import json, re
from extract_ru import ru as RU

PREFIX = "Pushkin_Poems"
# key, year, English name, Russian name, English from Panin (the first line of his version in the Gutenberg file) or None, picture, alt text, effect, camera points
P = [
 ("chaadaev", "1818", "To Chaadaev", "К Чаадаеву", None, "01_chaadaev", "Two young friends stand on a Petersburg embankment at dawn and look toward a bright rising star", None),
 ("uznik", "1822", "The Prisoner", "Узник", None, "02_prisoner", "A prisoner sits in a dark stone cell; beyond the barred window a young eagle looks in, with white mountains and blue sea far away", None),
 ("ptichka", "1823", "The Little Bird", "Птичка", "In exile I sacredly observe", "03_bird", "On a spring day a young man opens his hand and lets a small bird fly from the window into a sky full of blossom", None),
 ("morju", "1824", "To the Sea", "К морю", None, "04_sea", "The poet in a dark cloak stands on a rock above blue waves, a sail far off", None),
 ("kern", "1825", "To ***: the Wondrous Moment", "К *** («Я помню чудное мгновенье…»)", "The moment wondrous I remember", "05_moment", "A young woman in a pale dress appears in a soft light on a garden path before the astonished poet", None),
 ("life", "1825", "If Life Deceives You", "«Если жизнь тебя обманет…»", "Life,--does it disappoint thee?", "06_album", "A girl writes in an album by a window where the sun comes out after rain over a green country garden", None),
 ("evening", "1825", "Winter Evening", "Зимний вечер", "The storm the sky with darkness covers,", "07_evening", "In a small log room the old nurse spins by candlelight while the poet listens and a snowstorm beats at the window", "flicker"),
 ("nyane", "1826", "To My Nurse", "Няне", None, "08_nurse", "An old woman in a kerchief sits with her knitting at a window and looks out at a long dark road through the pine forest", None),
 ("prorok", "1826", "The Prophet", "Пророк", "Tormented by the thirst for the spirit", "09_prophet", "A traveller kneels in a sombre desert before a shining six-winged seraph at a parting of the roads", None),
 ("pushchin", "1826", "To I. I. Pushchin", "И. И. Пущину", None, "10_friend", "A sleigh with a bell drives into a snowbound courtyard and the poet runs out of the house to meet his friend", "snow"),
 ("road", "1826", "The Winter Road", "Зимняя дорога", "Breaking thro' the waving fogs", "11_road", "A troika speeds along a snowy road under a misty moon, past striped mileposts", "snow"),
 ("sibir", "1827", "In the Depths of Siberian Mines", "«Во глубине сибирских руд…»", None, "12_siberia", "A dark mine gallery where a ray of light falls on prisoners who lift their heads", None),
 ("arion", "1827", "Arion", "Арион", None, "13_arion", "After a storm a singer sits on the shore beneath a cliff, drying his robe in the sun, a lyre beside him and a broken boat in the surf", None),
 ("anchar", "1828", "The Upas Tree", "Анчар", None, "14_anchar", "A lone dark tree with drooping leaves stands in a scorched yellow desert under a red sun", None),
 ("loved", "1829", "I Loved You", "«Я вас любил…»", "Thee I loved; not yet love perhaps is", "15_loved", "An autumn evening in a park: a man stands alone on a bridge while a lady walks away among yellow trees", "leaves"),
 ("georgia", "1829", "On the Hills of Georgia", "«На холмах Грузии…»", None, "16_georgia", "Night mist over the hills of Georgia, a river rushing in the valley and a traveller looking over it", None),
 ("morning", "1829", "Winter Morning", "Зимнее утро", "Frost and sun--the day is wondrous!", "17_morning", "A bright frosty morning seen through a window: blue sky, sparkling snow, a green fir and a brown mare harnessed to a sleigh", None),
 ("besy", "1830", "Demons", "Бесы", None, "18_demons", "A sleigh stands lost in a blizzard at night while pale swirling spirits circle in the clouds", "snow"),
 ("elegy", "1830", "Elegy", "Элегия", "The extinguished joy of crazy years", "19_elegy", "At sunset the poet sits at his desk by an open window, and the sea of the future rolls in the distance", "flicker"),
 ("cloud", "1835", "The Cloud", "Туча", "O last cloud of the scattered storm,", "20_cloud", "A single dark cloud sails away across a clear blue sky above fresh green fields after a storm", None),
 ("monument", "1836", "The Monument", "«Я памятник себе воздвиг…»", "A monument not hand-made I have for me erected;", "21_monument", "The poet's monument of light rises above old Petersburg, higher than a tall column, as people of many lands look up", None),
]
PARTS = [str(i + 1) for i in range(len(P))]
YEAR_LINE = re.compile(r"(_\w+_, )?18\d\d\.")


def panin(first):
    """Stanzas of one poem in the Gutenberg file, from its first line to the year or the two empty lines after it."""
    L = [l.strip() for l in open("raw/pg54991.txt", encoding="utf-8").read().split("\n")]
    hits = [i for i, l in enumerate(L) if l == first]
    hits = [i for i in hits if any(re.fullmatch(r"\(?[IVX]+\. \d+\.?\)?", x) for x in L[max(0, i - 4):i])]     # under its page reference
    assert len(hits) == 1, (first, hits)
    i, out, cur, empty = hits[0], [], [], 0
    while True:
        l = L[i]; i += 1
        if YEAR_LINE.fullmatch(l) or empty >= 2:
            break
        if l:
            cur.append(l); empty = 0
        else:
            empty += 1
            if cur:
                out.append("\n".join(cur)); cur = []
    if cur:
        out.append("\n".join(cur))
    # the typography of the book: curly apostrophes, dashes and dots; no word is changed
    return [s.replace("...", "…").replace("--", "—").replace("'", "’") for s in out]


def indent(stanza):
    return "\n".join("\u2003" * 3 * l.startswith(" ") + l.lstrip() for l in stanza.split("\n"))


OWN = json.load(open("translations_own.json", encoding="utf-8"))
T_EN, T_RU, STANZAS = {}, {}, {}
for n, (key, year, en_name, ru_name, first, *_) in zip(PARTS, P):
    ru = list(RU[key])
    head_ru, head_en = [], []
    if key == "monument":
        ep, ru[0] = ru[0].split("\n", 1)
        head_ru, head_en = [ep], ["§ Exegi monumentum"]
    if first:
        en = panin(first)
        # the stanzas are set as in the Russian (Panin prints "The Little Bird" as one and halves one stanza of "Winter Evening")
        lines = [l for x in en for l in x.split("\n")]
        sizes = [len(x.split("\n")) for x in ru]
        assert len(lines) == sum(sizes), (key, len(lines), sum(sizes), lines)
        en = ["\n".join(lines[sum(sizes[:i]):sum(sizes[:i + 1])]) for i in range(len(sizes))]
    else:
        en = [indent(s) for s in OWN[key]]
    a, b = [len(s.split("\n")) for s in ru], [len(s.split("\n")) for s in en]
    assert a == b, (key, a, b)
    STANZAS[n] = (en, ru)
    who = "Translated by Ivan Panin, 1888" if first else "Translated for this edition with AI (Claude)"
    note_ru, note_en = ([], [])
    if key == "anchar":
        note_ru, note_en = ["§ Древо яда. (Прим. Пушкина.)"], ["§ The anchar: a tree of poison. (Pushkin’s note.)"]
    T_EN[n] = head_en + en + note_en + [f"§ {year} · {who}"]
    T_RU[n] = head_ru + ru + note_ru + [f"§ {year}"]


def dump(obj, name):
    json.dump(obj, open(name, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


dump([{"part": p, "paragraphs": T_RU[p], "other_blocks": []} for p in PARTS], "source_clean.json")
dump(T_EN, "translation_en.json")

NAMES = {n: x[2] for n, x in zip(PARTS, P)}
NAMES_RU = {n: x[3] for n, x in zip(PARTS, P)}


def voice(lang):
    rows, start = [], {}
    for n in PARTS:
        texts = []
        if n == "1":
            texts.append("Selected Poems. By Alexander Pushkin." if lang == 0 else "Александр Сергеевич Пушкин. Избранные стихи.")
        name = (NAMES, NAMES_RU)[lang][n].replace("***", "").replace("«", "").replace("»", "").replace("…", "").strip(" (:)")
        if P[int(n) - 1][0] == "kern":
            name = ("To a Lady. The Wondrous Moment", "К Анне Керн. Я помню чудное мгновенье")[lang]
        texts.append(name.rstrip(".") + ".")
        texts += [s.replace("\u2003", "").replace(" . . . . . . . . . .", "…") for s in STANZAS[n][lang]]
        for par, t in enumerate(texts, 1):
            rows.append({"id": len(rows) + 1, "part": n, "paragraph": par, "speaker": "NARRATOR", "text": t})
            start.setdefault(n, len(rows))
    return rows, start


en_rows, en_start = voice(0)
ru_rows, _ = voice(1)
assert [(r["part"], r["paragraph"]) for r in en_rows] == [(r["part"], r["paragraph"]) for r in ru_rows]
dump(en_rows, f"{PREFIX}_voice_script.json")
dump(ru_rows, f"{PREFIX}_voice_script_ru.json")
dump({"NARRATOR": {"voice": "Charon", "style": ""}}, "voices_gemini.json")
dump({"NARRATOR": {"voice": "bm_george", "speed": 0.95, "lang": "en-gb"}}, "voices_kokoro.json")

PANIN = [NAMES[n] for n, x in zip(PARTS, P) if x[4]]
MINE = [NAMES[n] for n, x in zip(PARTS, P) if not x[4]]
SRC_EN = ("Russian text from ru.wikisource.org, the words as there. English: eleven poems in the line-for-line translation by Ivan Panin "
          "(“Poems by Alexander Pushkin”, Boston, 1888; Project Gutenberg ebook #54991): " + ", ".join(PANIN) + ". The other ten were translated "
          "for this edition with AI (Claude): " + ", ".join(MINE) + ". The English titles were made for this edition.")
SRC_RU = "Тексты по русской Викитеке, без изменений слов. Названия некоторых стихотворений в содержании сокращены."
B = {
 "slug": "pushkin-poems", "prefix": PREFIX, "lang": "en", "title": "Selected Poems", "author": "Alexander Pushkin", "author_ru": "Александр Пушкин",
 "year": 1836, "title_original": "Избранные стихи",
 "publication_note": "twenty-one lyric poems written between 1818 and 1836, in the order of writing",
 "source_note": SRC_EN,
 "translated_from": "the Russian original, partly in Ivan Panin’s translation of 1888, partly translated with AI (Claude) for this edition",
 "translation_credit": {"translator": "Ivan Panin", "gutenberg_id": 54991, "url": "https://www.gutenberg.org/ebooks/54991", "status": "public domain"},
 "note": "Twenty-one of Pushkin’s best-known lyric poems, the ones Russian children learn at school.",
 "text_note": "Ivan Panin’s translation of 1888 and new line-for-line translations made with AI (Claude).",
 "parts": PARTS, "names": NAMES,
 "art": {n: x[5] for n, x in zip(PARTS, P)},
 "art_alt": {x[5]: x[6] for x in P},
 "glossary": [
  ["Chaadaev", "Pyotr Chaadaev (1794–1856), a philosopher and Pushkin’s friend."],
  ["Pushchin", "Ivan Pushchin, Pushkin’s school friend, who visited him in exile and was later sent to Siberia as a Decembrist."],
  ["Lyceum", "the school at Tsarskoe Selo where Pushkin and Pushchin studied."],
  ["Siberian mines", "where the Decembrists, the rebels of December 1825, served hard labour."],
  ["Arion", "a Greek singer of legend who was saved from the sea."],
  ["anchar", "the upas, a tree of Java once believed to poison everything near it."],
  ["Aragva", "a river in Georgia."],
  ["house-spirit", "the domovoy of Russian folk belief."],
  ["monument of Alexander", "the Alexandrian column, the tall column to Alexander I in front of the Winter Palace."],
  ["Panin’s wording", "his “wife old mine” in “Winter Evening” is “my old woman” in the Russian: the poet’s nurse. His “diamond splendor” in “Winter Morning” is an amber light, and “guide” in “The Prophet” is “see”."],
 ],
 "thumb_art": "07_evening", "thumb_position": "50% 50%", "thumb_sub": "POEMS",
 "cover_bg": ["#111a3a", "#2a1e28"],
 "summary": "Twenty-one of Pushkin’s best-loved lyric poems: the sea, the winter road, the nurse’s evening, the prophet and the monument.",
 "site_description": "The poems every Russian reader knows by heart, from “To Chaadaev” of 1818 to “The Monument” of 1836: love and friendship, exile and freedom, winter roads and snowstorms. The Russian text, with English translations by Ivan Panin (1888) and new ones made for this edition, and a new illustration for every poem.",
 "tags": ["Pushkin", "Alexander Pushkin", "Russian poetry", "poems", "classic literature", "public domain"],
 "hashtags": "#Pushkin #poetry #russianliterature #publicdomain",
 "ru": {"title": "Избранные стихи", "author": "Александр Пушкин", "names": NAMES_RU,
  "note": "Двадцать одно стихотворение из школьной программы, 1818–1836. Издание для чтения с оригинальными иллюстрациями.",
  "source_note": SRC_RU, "contents": "Содержание", "back": "О тексте",
  "description": "Стихотворения Пушкина, которые учат в школе: «К Чаадаеву», «Узник», «К морю», «Зимний вечер», «Пророк», «Зимнее утро», «Бесы», «Памятник» и другие. С новыми иллюстрациями.",
  "publication_note": "Стихотворения 1818–1836 годов",
  "thumb_sub": "СТИХИ<br>АУДИОКНИГА", "hashtags": "#Пушкин #стихи #русскаяклассика",
  "tags": ["Пушкин", "стихи Пушкина", "стихи", "школьная программа", "аудиокнига", "русская литература"]},
 "scenes": [{"id": en_start[n], "art": x[5]} for n, x in zip(PARTS, P)],
 "focus": {x[5]: [[0.5, 0.6], [0.3, 0.55], [0.7, 0.55]] for x in P},
 "fx": {x[5]: x[7] for x in P if x[7]},
 "music": "calm",
}
dump(B, "book.json")
words = lambda rows: sum(len(r["text"].split()) for r in rows)
print(len(PARTS), "poems;", len(PANIN), "Panin,", len(MINE), "own; words en", words(en_rows), "ru", words(ru_rows), "rows", len(en_rows))
for n, x in zip(PARTS, P):
    if x[4]:
        print("\n##", x[2])
        for e, r in zip(*STANZAS[n]):
            for a, b in zip(r.split("\n"), e.split("\n")):
                print(a.strip(), "|", b)
