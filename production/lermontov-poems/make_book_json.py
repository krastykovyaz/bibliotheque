#!/usr/bin/env python3
"""From raw/wikisource_text.txt (Russian, ru.wikisource.org, see parse_ru.py) and translation_lines.txt (our English, line for line) writes
source_clean.json, translation_en.json, both voice scripts, the voice tables and book.json. Each poem is a part. Run in this folder."""
import json, re
from make_art import PICTURES

PREFIX = "Lermontov_Poems"
# title EN, title RU, year, picture
POEMS = [
    ("The Beggar", "Нищий", "01_beggar"),
    ("The Angel", "Ангел", "02_angel"),
    ("The Sail", "Парус", "03_sail"),
    ("No, I’m Not Byron", "«Нет, я не Байрон…»", "04_byron"),
    ("The Death of the Poet", "Смерть поэта", "05_death_of_the_poet"),
    ("The Prisoner", "Узник", "06_prisoner"),
    ("When the Yellowing Field…", "«Когда волнуется желтеющая нива…»", "07_cornfield"),
    ("A Prayer (I, Mother of God)", "Молитва («Я, матерь божия…»)", "08_prayer"),
    ("Meditation", "Дума", "09_meditation"),
    ("The Poet", "Поэт", "10_dagger"),
    ("Cossack Lullaby", "Казачья колыбельная песня", "11_lullaby"),
    ("Three Palm Trees", "Три пальмы", "12_three_palms"),
    ("A Prayer (In a Hard Moment)", "Молитва («В минуту жизни трудную…»)", "13_prayer_rays"),
    ("Dreary and Dismal", "«И скучно и грустно…»", "14_weary"),
    ("How Often, amid a Motley Crowd", "«Как часто, пестрою толпою окружен…»", "15_masquerade"),
    ("Clouds", "Тучи", "16_clouds"),
    ("My Native Land", "Родина", "17_native_land"),
    ("A Dream", "Сон", "18_dream"),
    ("The Cliff", "Утес", "19_cliff"),
    ("In the Wild North", "«На севере диком…»", "20_pine"),
    ("Alone I Come Out on the Road", "«Выхожу один я на дорогу…»", "21_road"),
    ("The Prophet", "Пророк", "22_prophet"),
]
PARTS = [str(n) for n in range(1, len(POEMS) + 1)]
NAMES = {p: t[0] for p, t in zip(PARTS, POEMS)}
NAMES_RU = {p: t[1] for p, t in zip(PARTS, POEMS)}
ART = {p: t[2] for p, t in zip(PARTS, POEMS)}
SUB = {"12": ("Восточное сказание", "An Eastern Tale")}       # the subtitle stands in the page's own heading
EPIGRAPH_PART = "5"


def read(path):
    """{part: {"head": str or None, "date": str or None, "stanzas": [[lines]]}}"""
    out, part = {}, None
    for block in open(path, encoding="utf-8").read().split("\n\n"):
        lines = []
        for line in block.split("\n"):
            if line.startswith("## "):
                part = line[3:]; out[part] = {"head": None, "date": None, "stanzas": []}
            elif line.startswith("= "):
                out[part]["head"] = line[2:]
            elif line.startswith("@ "):
                out[part]["date"] = line[2:]
            elif line.strip():
                lines.append(line)
        if lines:
            out[part]["stanzas"].append(lines)
    return out


ru, en = read("raw/wikisource_text.txt"), read("translation_lines.txt")
assert list(ru) == list(en) == PARTS
DATES_EN = {"29 января — начало февраля 1837": "29 January – early February 1837", "Февраль 1837": "February 1837", "Январь 1840": "January 1840",
            "Начало января 1840": "Early January 1840", "Апрель 1840": "April 1840", "Начало 1841": "Early 1841"}
for p in PARTS:
    a, b = [len(s) for s in ru[p]["stanzas"]], [len(s) for s in en[p]["stanzas"]]
    assert a == b, (p, a, b)
    assert bool(ru[p]["head"]) == bool(en[p]["head"]), p
    en[p]["date"] = DATES_EN.get(ru[p]["date"], ru[p]["date"])
    ind = lambda l: len(l) - len(l.lstrip(">"))
    # the English takes the indents of the Russian lines
    en[p]["stanzas"] = [[">" * ind(x) + y for x, y in zip(sr, se)] for sr, se in zip(ru[p]["stanzas"], en[p]["stanzas"])]

show = lambda l: "\u2003" * 2 * (len(l) - len(l.lstrip(">"))) + l.lstrip(">")
T = {}
for lang, src, k in (("ru", ru, 0), ("en", en, 1)):
    T[lang] = {}
    for p in PARTS:
        ps = []
        if p in SUB:
            ps.append("§ " + SUB[p][k])
        if src[p]["head"]:
            ps.append("§ " + src[p]["head"])
        ps += ["\n".join(show(l) for l in st) for st in src[p]["stanzas"]]
        ps.append("§ @" + src[p]["date"])
        T[lang][p] = ps
json.dump([{"part": p, "paragraphs": T["ru"][p], "other_blocks": []} for p in PARTS], open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(T["en"], open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def script(lang, src, names, k):
    rows, first_of_part = [], {}
    def add(part, par, text, speaker="NARRATOR"):
        rows.append({"id": len(rows) + 1, "part": part, "paragraph": par, "speaker": speaker, "text": text})
        first_of_part.setdefault(part, len(rows))
    for p in PARTS:
        if p == "1":
            add(p, 0, "Михаил Юрьевич Лермонтов. Избранные стихи." if lang == "ru" else "Mikhail Lermontov. Selected Poems.")
        title = names[p].strip("«»")
        title = title + ("" if title[-1] in "…?!." else ".")
        if p in SUB:
            title += " " + SUB[p][k] + "."
        add(p, 0, title)
        if src[p]["head"]:
            add(p, 0, src[p]["head"] + ".")
        for n, st in enumerate(src[p]["stanzas"], 1):
            add(p, n, "\n".join(l.lstrip(">") for l in st), "MOTHER" if p == "11" else "NARRATOR")
    return rows, first_of_part


ROWS_EN, FIRST = script("en", en, NAMES, 1)
ROWS_RU, _ = script("ru", ru, NAMES_RU, 0)
assert [(r["part"], r["paragraph"], r["speaker"]) for r in ROWS_EN] == [(r["part"], r["paragraph"], r["speaker"]) for r in ROWS_RU]
dump = lambda o, f: json.dump(o, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
dump(ROWS_EN, f"{PREFIX}_voice_script.json")
dump(ROWS_RU, f"{PREFIX}_voice_script_ru.json")
with open(f"{PREFIX}_voice_script.md", "w", encoding="utf-8") as f:
    cur = None
    for r in ROWS_EN:
        if r["part"] != cur:
            cur = r["part"]; f.write(f"\n## {cur} · {NAMES[cur]}\n\n")
        f.write(f"**{r['speaker']}**: {r['text']}\n\n")
for f in ("voices_gemini.json", "voices_gemini_en.json"):
    dump({"NARRATOR": {"voice": "Charon", "style": ""}, "MOTHER": {"voice": "Leda", "style": ""}}, f)
dump({"NARRATOR": {"voice": "bm_george", "speed": 0.95, "lang": "en-gb"}, "MOTHER": {"voice": "bf_emma", "speed": 0.92, "lang": "en-gb"}}, "voices_kokoro.json")

ALT = {
    "01_beggar": "A thin old beggar holds out his hand at the gate of a church; a stone lies in his palm, and a young man stands apart",
    "02_angel": "An angel with wide white wings flies across the night sky above a village, carrying a small glowing soul",
    "03_sail": "A lone white sail on a blue sea under a golden sun",
    "04_byron": "A young man in a cloak stands alone on a dark cliff above a stormy sea",
    "05_death_of_the_poet": "A laurel wreath and a fallen quill pen on the snow, footprints leading away",
    "06_prisoner": "A prisoner sits with his back to us in a stone cell; beyond the barred window a black horse grazes in the steppe",
    "07_cornfield": "A yellow field of grain before a forest, lilies of the valley and ripe crimson plums",
    "08_prayer": "An icon of the Mother of God with candles and a hanging lamp",
    "09_meditation": "A line of people walks away along a road at dusk past a bare tree with unripe fruit fallen beneath it",
    "10_dagger": "A dagger with a golden hilt hanging on a patterned carpet",
    "11_lullaby": "A Cossack mother sits by a cradle in a log house by lamplight; a sabre hangs on the wall and the moon is at the window",
    "12_three_palms": "Three tall palms over a spring in the desert, a caravan of camels approaching",
    "13_prayer_rays": "A kneeling figure in the dusk as rays of light break through the clouds",
    "14_weary": "A man sits alone on a bench among falling autumn leaves and bare trees",
    "15_masquerade": "Masked ladies at a ball around a solitary man; above him, as in a dream, a manor house and a pond",
    "16_clouds": "White clouds sail over the steppe while a traveller raises his hand to them",
    "17_native_land": "Two birches on a hill, a village with lit windows, a river and a cart on the road at evening",
    "18_dream": "A wounded man lies on the sand of a rocky valley under a burning sun",
    "19_cliff": "A great lonely cliff and a golden cloud floating away from it",
    "20_pine": "A snow-covered pine on a northern crag dreams of a palm tree in the south",
    "21_road": "A man walks alone along a stony road gleaming under the stars",
    "22_prophet": "An old prophet with a staff in the wilderness, with birds and a hare beside him",
}
assert set(PICTURES) == set(ALT) == set(ART.values())
FOCUS = {
    "01_beggar": [[.3, .6], [.7, .45], [.86, .7]], "02_angel": [[.5, .4], [.75, .25], [.25, .82]], "03_sail": [[.45, .6], [.8, .2], [.3, .8]],
    "04_byron": [[.26, .4], [.7, .45], [.5, .7]], "05_death_of_the_poet": [[.52, .76], [.15, .5], [.75, .35]], "06_prisoner": [[.5, .35], [.25, .65], [.75, .7]],
    "07_cornfield": [[.84, .25], [.14, .75], [.5, .6]], "08_prayer": [[.5, .4], [.8, .6], [.3, .75]], "09_meditation": [[.2, .5], [.65, .75], [.8, .55]],
    "10_dagger": [[.4, .55], [.68, .4], [.5, .5]], "11_lullaby": [[.38, .62], [.62, .75], [.73, .27]], "12_three_palms": [[.3, .4], [.72, .6], [.3, .82]],
    "13_prayer_rays": [[.5, .72], [.5, .18], [.25, .7]], "14_weary": [[.45, .65], [.82, .35], [.2, .75]], "15_masquerade": [[.5, .3], [.2, .7], [.8, .7]],
    "16_clouds": [[.3, .28], [.75, .3], [.22, .75]], "17_native_land": [[.18, .4], [.68, .75], [.82, .85]], "18_dream": [[.5, .8], [.5, .2], [.75, .55]],
    "19_cliff": [[.5, .45], [.78, .16], [.5, .75]], "20_pine": [[.3, .45], [.75, .25], [.5, .75]], "21_road": [[.5, .72], [.7, .2], [.15, .5]],
    "22_prophet": [[.42, .65], [.65, .82], [.72, .18]],
}
GLOSSARY = [
    ["the Poet", "in “The Death of the Poet”: Alexander Pushkin, fatally wounded in a duel with Georges d’Anthès in January 1837."],
    ["that bard", "Lensky, the young poet of Pushkin’s “Eugene Onegin”, killed in a duel."],
    ["Byron", "the English poet (1788–1824), much read and imitated in Russia."],
    ["Terek", "a river of the North Caucasus."],
    ["Cossack", "one of the free frontier soldiers of the Russian Empire, who lived in their own settlements."],
    ["Chechen", "the lullaby speaks of the Caucasian war, in which the Cossacks fought the mountain peoples."],
    ["icon-lamp", "a small oil lamp that burns before a holy image."],
    ["assembly tower", "in old Novgorod and Pskov a bell called the townspeople to their assembly, the veche."],
    ["Dagestan", "a mountain country on the Caspian Sea; Lermontov served in the Caucasus."],
]
SRC_EN = ("The English translation, line for line, is our own, made for this edition with AI (Claude) from the Russian original; it keeps the lines "
          "and stanzas of the poems and seldom rhymes.")
SRC_RU = "Тексты по русской Викитеке (по изданию: М. Ю. Лермонтов, Полное собрание стихотворений в 2 томах. Л.: Советский писатель, 1989)."
NOTE = "Twenty-two lyric poems of Mikhail Lermontov, 1830–1841, many of them learnt by heart at school in Russia."
NOTE_RU = "Двадцать два стихотворения 1830–1841 годов, многие из которых читают в школе. Издание с оригинальными иллюстрациями."
B = {
    "slug": "lermontov-poems", "prefix": PREFIX, "lang": "en", "title": "Selected Poems", "author": "Mikhail Lermontov", "author_ru": "Михаил Лермонтов",
    "year": 1841, "title_original": "Избранные стихи", "publication_note": "lyric poems written between 1830 and 1841",
    "source_note": SRC_EN, "translated_from": "the Russian original, with AI (Claude) for this edition", "note": NOTE,
    "text_note": "Our own English translation made with AI (Claude), line for line.",
    "parts": PARTS, "names": NAMES, "art": ART, "art_alt": ALT, "focus": FOCUS,
    "scenes": [{"id": FIRST[p], "art": ART[p]} for p in PARTS],
    "fx": {"05_death_of_the_poet": "snow", "08_prayer": "flicker", "11_lullaby": "flicker", "14_weary": "leaves", "15_masquerade": "flicker", "20_pine": "snow"},
    "toc_num_mm": 9, "glossary": GLOSSARY, "thumb_art": "03_sail", "thumb_position": "50% 60%", "thumb_sub": "22 POEMS<br>AUDIOBOOK",
    "cover_bg": ["#122048", "#10305c"],
    "summary": "Twenty-two of Lermontov’s best-known lyric poems: The Sail, The Angel, The Death of the Poet, The Prisoner, Meditation, Three Palm Trees, My Native Land, Alone I Come Out on the Road, The Prophet and more.",
    "site_description": "Twenty-two lyric poems of Mikhail Lermontov (1814–1841), from The Sail and The Angel, written when he was still very young, to Alone I Come Out on the Road and The Prophet, written in the last year of his life. Among them is The Death of the Poet, his cry over Pushkin, which sent him into exile. The English translation was made for this edition with AI (Claude), line for line.",
    "tags": ["Lermontov", "Mikhail Lermontov", "Lermontov poems", "The Sail", "The Death of the Poet", "Russian poetry", "lyric poetry", "classic literature", "Russian literature", "public domain"],
    "hashtags": "#Lermontov #poetry #russianliterature #publicdomain",
    "ru": {
        "title": "Избранные стихи", "author": "Михаил Лермонтов", "names": NAMES_RU, "note": NOTE_RU, "source_note": SRC_RU, "contents": "Содержание", "back": "О тексте",
        "small": "Тексты стихотворений находятся в общественном достоянии. Иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Двадцать два стихотворения Михаила Лермонтова: «Парус», «Ангел», «Смерть поэта», «Узник», «Дума», «Три пальмы», «Родина», «Выхожу один я на дорогу…», «Пророк» и другие.",
        "hashtags": "#Лермонтов #стихи #поэзия #русскаяклассика",
        "tags": ["Лермонтов", "Михаил Лермонтов", "стихи Лермонтова", "Парус", "Смерть поэта", "русская поэзия", "русская классика", "школьная программа"],
    },
}
dump(B, "book.json")
words = lambda rows: sum(len(r["text"].split()) for r in rows)
print(sum(len(s) for p in PARTS for s in ru[p]["stanzas"]), "lines; words EN", words(ROWS_EN), "RU", words(ROWS_RU), "; rows", len(ROWS_EN))
