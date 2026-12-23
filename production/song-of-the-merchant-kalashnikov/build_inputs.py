#!/usr/bin/env python3
"""From raw/source.wiki (the Russian text) and translation_lines.txt (our English, stanza for stanza and line for line) writes
source_clean.json, translation_en.json, both voice scripts, both Gemini voice files and book.json.  Run in this folder."""
import json, re
from make_art_kalashnikov import REG

PREFIX = "Song_of_the_Merchant_Kalashnikov"
# The only changes to the source: in these words the wiki page puts the stress mark one letter too early (checked against FEB-web,
# which prints the same 1989 edition with the mark on the vowel). (line number, wrong, right)
A = "́"
FIXES = [(50, f"честн{A}ая", f"честна{A}я"), (52, f"подн{A}ебесью", f"подне{A}бесью"), (71, f"парчев{A}ой", f"парчево{A}й"), (310, f"свеж{A}ей", f"свеже{A}й"),
         (314, f"подн{A}ебесье", f"подне{A}бесье"), (392, f"честн{A}ова", f"честно{A}ва"), (503, f"м{A}олодец", f"мо{A}лодец"), (504, f"д{A}евица", f"де{A}вица")]


def russian():
    """[(part, [lines] or divider)] in book order; the wiki markup is stripped, nothing else."""
    s = open("raw/source.wiki", encoding="utf-8").read()
    s = s[s.index("Ох ты гой еси, царь Иван Васильевич!\nПро"):s.index("''1837''")]
    s = re.sub(r"\[\[(Файл|File):[^\n]*\]\]\n?", "", s)
    s = re.sub(r"<small>.*?</small>\n?", "", s)
    marks = [int(x) for x in re.findall(r"\{\{№\|(\d+)\}\}", s)]
    # the edition numbers every tenth line: check them against our own count
    count = 0
    for line in s.split("\n"):
        t = line.strip()
        if not t or t.startswith("<center>"):
            continue
        count += 1
        m = re.match(r"\{\{№\|(\d+)\}\}", t)
        if m:
            assert int(m.group(1)) == count, (m.group(1), count, t)
    assert marks == list(range(10, 511, 10)) and count == 513, (count, marks)
    s = re.sub(r"\{\{№\|\d+\}\}", "", s)
    s = re.sub(r"\{\{indent\|10\|([^}]*)\}\}", r"\1", s)
    s = re.sub(r"<center>(.*?)</center>", r"\n\1\n", s)
    assert not re.search(r"\{\{|\[\[|<|''", s), "markup left"
    return [[l.strip() for l in b.strip().split("\n")] for b in re.split(r"\n\s*\n", s.strip()) if b.strip()]


# ---- stanzas, with global line numbers
stanzas, part, n = [], "I", 0         # {"part", "from", "to", "ru": [lines], "en": [lines], "rule": a divider stands before it}
EN = [b.split("\n") for b in open("translation_lines.txt", encoding="utf-8").read().strip().split("\n\n")]
rule = None
for b in russian():
    if b in (["1"], ["2"], ["3"]):
        part = {"1": "I", "2": "II", "3": "III"}[b[0]]
        if part == "I":
            rule = "* * *"             # the prologue stands before section 1
        else:                          # the new section starts a new part
            rule = None
        continue
    if b == ["____"]:
        rule = "———"
        continue
    stanzas.append({"part": part, "from": n + 1, "to": n + len(b), "ru": b, "en": EN[len(stanzas)], "rule": rule})
    assert len(b) == len(stanzas[-1]["en"]), (n + 1, b[0], len(b), len(stanzas[-1]["en"]))
    n, rule = n + len(b), None
assert len(stanzas) == len(EN) and n == 513
for no, bad, good in FIXES:
    st = next(s for s in stanzas if s["from"] <= no <= s["to"])
    i = no - st["from"]
    assert bad in st["ru"][i], (no, bad, st["ru"][i])
    st["ru"][i] = st["ru"][i].replace(bad, good)

PARTS = ["I", "II", "III"]
NAMES = {"I": "The Tsar’s Feast", "II": "The Merchant’s House", "III": "The Fight on the Moskva River"}
NAMES_RU = {"I": "Царский пир", "II": "Купеческий дом", "III": "Бой на Москве-реке"}


def paragraphs(lang):
    out = {p: [] for p in PARTS}
    for s in stanzas:
        if s["rule"]:
            out[s["part"]].append("§ " + s["rule"])
        out[s["part"]].append("\n".join(s[lang]))
    return out


T_RU, T_EN = paragraphs("ru"), paragraphs("en")
json.dump([{"part": p, "paragraphs": T_RU[p], "other_blocks": []} for p in PARTS], open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(T_EN, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# ---- speakers (first line, last line); everything else is the singer
SPEECH = [(47, 58, "TSAR"), (61, 68, "KIRIBEYEVICH"), (70, 77, "TSAR"), (80, 130, "KIRIBEYEVICH"), (132, 140, "TSAR"),
          (179, 184, "KALASHNIKOV"), (185, 194, "YEREMEYEVNA"), (210, 222, "KALASHNIKOV"), (228, 286, "ALYONA"), (293, 296, "BROTHERS"),
          (297, 312, "KALASHNIKOV"), (314, 322, "BROTHERS"), (351, 355, "HERALD"), (367, 370, "KIRIBEYEVICH"), (385, 389, "KIRIBEYEVICH"),
          (391, 404, "KALASHNIKOV"), (422, 423, "KALASHNIKOV"), (440, 443, "TSAR"), (444, 452, "KALASHNIKOV"), (453, 468, "TSAR"), (480, 489, "KALASHNIKOV")]
who = {i: "NARRATOR" for i in range(1, 514)}
for a, b, sp in SPEECH:
    for i in range(a, b + 1):
        who[i] = sp
    for lang in ("ru", "en"):          # every speech opens with a quotation mark and closes with one, in both languages
        line = lambda k: next(s[lang][k - s["from"]] for s in stanzas if s["from"] <= k <= s["to"])
        assert line(a)[0] in "«“", (lang, a, line(a))
        assert re.search(r"[»”]\W*$", line(b)), (lang, b, line(b))

# ---- scenes: (first line, picture)
SCENES = [(1, "1_gusli"), (16, "2_feast"), (36, "3_staff"), (86, "4_ride"), (131, "5_gifts"), (152, "6_shop"), (173, "7_home"), (201, "8_return"),
          (235, "9_street"), (289, "10_brothers"), (327, "11_dawn"), (339, "12_ring"), (371, "13_faceoff"), (410, "14_fight"), (428, "15_pine"),
          (439, "16_judgment"), (469, "17_farewell"), (494, "18_grave"), (506, "1_gusli")]
starts = sorted({s["from"] for s in stanzas} | {x for x, _ in SCENES})
scene_ids = {}


def script(lang, intro):
    rows = []

    def add(part, par, speaker, text):
        rows.append({"id": len(rows) + 1, "part": part, "paragraph": par, "speaker": speaker, "text": text})
    add("I", 0, "NARRATOR", intro)
    k = {p: 0 for p in PARTS}
    for s in stanzas:
        cuts = [x for x in starts if s["from"] <= x <= s["to"]] + [s["to"] + 1]
        for a, e in zip(cuts, cuts[1:]):
            k[s["part"]] += 1
            scene_ids.setdefault(lang, {})[a] = len(rows) + 1
            i = a
            while i < e:
                j = i
                while j < e and who[j] == who[i]:
                    j += 1
                add(s["part"], k[s["part"]], who[i], "\n".join(s[lang][i - s["from"]:j - s["from"]]))
                i = j
    return rows


rows = script("en", "The Song of the Merchant Kalashnikov. By Mikhail Lermontov.")
rows_ru = script("ru", "Михаил Юрьевич Лермонтов. Песня про царя Ивана Васильевича, молодого опричника и удалого купца Калашникова.")
assert [(r["id"], r["part"], r["paragraph"], r["speaker"]) for r in rows] == [(r["id"], r["part"], r["paragraph"], r["speaker"]) for r in rows_ru]
# the scripts hold every line of the text, in order, unchanged
for lang, rr in (("ru", rows_ru), ("en", rows)):
    assert "\n".join(r["text"] for r in rr[1:]) == "\n".join(l for s in stanzas for l in s[lang])
json.dump(rows, open(f"{PREFIX}_voice_script.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(rows_ru, open(f"{PREFIX}_voice_script_ru.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
with open(f"{PREFIX}_voice_script.md", "w", encoding="utf-8") as f:
    cur = None
    for r in rows:
        if r["part"] != cur:
            cur = r["part"]
            f.write(f"\n## {cur} · {NAMES[cur]}\n\n")
        f.write(f"**{r['speaker']}**: {r['text']}\n\n")

VOICES = {"NARRATOR": "Charon", "TSAR": "Algenib", "KIRIBEYEVICH": "Fenrir", "KALASHNIKOV": "Orus", "ALYONA": "Autonoe", "YEREMEYEVNA": "Gacrux",
          "BROTHERS": "Iapetus", "HERALD": "Puck"}
assert {r["speaker"] for r in rows} == set(VOICES)
for path in ("voices_gemini_en.json", "voices_gemini.json"):
    json.dump({k: {"voice": v, "style": ""} for k, v in VOICES.items()}, open(path, "w"), indent=1)

# ---- PDF pictures: (last line of the stanza they follow, picture, caption, caption_ru)
FIGURES = [
    (15, "1_gusli", "The singers and their gusli.", "Гусляры поют свою песню."),
    (46, "3_staff", "“And only then did the good youth come to himself.”", "«И очнулся тогда добрый молодец»."),
    (95, "4_ride", "“Only one does not look, does not admire.”", "«Лишь одна не глядит, не любуется»."),
    (209, "8_return", "“There before him stands his young wife.”", "«Перед ним стоит молода жена»."),
    (322, "10_brothers", "“And we will never forsake you, our own.”", "«А уж мы тебя, родного, не выдадим»."),
    (383, "13_faceoff", "“He takes his stand there facing him.”", "«Супротив него он становится»."),
    (443, "16_judgment", "“Answer me by truth and by conscience.”", "«Отвечай мне по правде, по совести»."),
    (505, "18_grave", "“A young man passes, and he draws himself up.”", "«Пройдет мо́лодец — приосанится»."),
]
figs = []
for last, art, cap, cap_ru in FIGURES:
    s = next(s for s in stanzas if s["to"] == last)
    after = sum(1 for x in stanzas if x["part"] == s["part"] and x["to"] <= last)
    figs.append({"part": s["part"], "after": after, "art": art, "caption": cap, "caption_ru": cap_ru})

FULL_RU = "Песня про царя Ивана Васильевича, молодого опричника и удалого купца Калашникова"
SRC_RU = "Текст с ru.wikisource.org, по изданию: М. Ю. Лермонтов, Полное собрание стихотворений в 2 томах (Л.: Советский писатель, 1989), т. 2, с. 397—410."
book = {
    "slug": "song-of-the-merchant-kalashnikov", "prefix": PREFIX, "lang": "en", "title": "The Song of the Merchant Kalashnikov",
    "author": "Mikhail Lermontov", "author_ru": "Михаил Лермонтов", "year": 1837, "title_original": FULL_RU,
    "publication_note": "a poem in the manner of a folk epic, written in 1837, first published in 1838",
    "source_note": "English translation made with AI (Claude) for this edition from the Russian original, line for line. Russian text from ru.wikisource.org, after M. Yu. Lermontov, Complete Poems in 2 volumes (Leningrad: Sovetsky Pisatel, 1989), vol. 2, pp. 397-410.",
    "translated_from": "the Russian original",
    "text_note": "An unrhymed English translation made with AI (Claude) from the Russian original, line for line. It has not been revised by a human translator. The names of the parts were made for this edition.",
    "parts": PARTS, "names": NAMES, "art": {"I": "2_feast", "II": "6_shop", "III": "11_dawn"}, "figures": figs,
    "scenes": [{"id": scene_ids["en"][a], "art": art} for a, art in SCENES],
    "art_alt": {k: v[1] for k, v in REG.items()}, "focus": {k: v[2] for k, v in REG.items()}, "fx": {k: v[3] for k, v in REG.items() if v[3]},
    "glossary": [
        ["Tsar Ivan Vasilyevich", "Ivan IV, “the Terrible”, who ruled Russia from 1547 to 1584."],
        ["oprichnik", "a member of Ivan’s personal guard and instrument of terror, set apart from the rest of the realm."],
        ["gusli", "an old Russian stringed instrument held on the knees; its players sang tales."],
        ["boyar, boyarynya", "a great nobleman of old Russia, and his wife."],
        ["Skuratovs, Malyuta", "the family of Malyuta Skuratov, the most feared of Ivan’s oprichniks."],
        ["kaftan", "a long outer coat belted with a sash."],
        ["argamak", "a costly, swift horse of eastern breed."],
        ["Circassian saddle", "a saddle of the Caucasus, prized for its fine work."],
        ["Bukhara veil", "a veil of cloth brought from Bukhara, in Central Asia."],
        ["half a span", "about nine centimetres, three and a half inches."],
        ["fathom", "the Russian sazhen, a little over two metres."],
        ["fist fight", "a traditional holiday sport on the frozen river, fought in gauntlets by set rules."],
        ["requiem", "the church service sung for the dead."],
        ["high place of execution", "the Lobnoye Mesto, a round stone platform on Red Square."],
    ],
    "thumb_art": "13_faceoff", "thumb_position": "50% 50%", "thumb_sub": "A POEM OF OLD MOSCOW<br>FULL-CAST AUDIOBOOK", "cover_bg": ["#1d2a55", "#d4ddee"],
    "summary": "At the feast of Ivan the Terrible a young guardsman confesses that he loves a merchant’s wife. Her husband, Stepan Kalashnikov, answers the insult with his bare fists on the frozen Moskva River, before the Tsar himself. Lermontov’s poem in the manner of a folk epic.",
    "site_description": "Tsar Ivan the Terrible is feasting, and only one of his guardsmen will not drink: young Kiribeyevich has set his heart on Alyona Dmitrevna, who is already a merchant’s wife. When he disgraces her in the open street, her husband Stepan Kalashnikov resolves to meet him in the holiday fist fight on the frozen Moskva River, where the Tsar will be watching. Lermontov’s poem of 1837, sung as by old gusli players, in an English translation made with AI (Claude) that follows the Russian line for line.",
    "tags": ["Lermontov", "Mikhail Lermontov", "The Song of the Merchant Kalashnikov", "Merchant Kalashnikov", "Ivan the Terrible", "narrative poem", "folk epic",
             "audiobook", "full cast audiobook", "classic literature", "Russian literature", "public domain", "English audiobook"],
    "hashtags": "#Lermontov #audiobook #poetry #russianliterature #publicdomain", "playlist": "PLVuswr3XMg9E",
    "ru": {
        "title": "Песня про купца Калашникова", "author": "Михаил Лермонтов", "names": NAMES_RU,
        "note": f"«{FULL_RU}». Поэма в издании для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU, "contents": "Содержание", "back": "О тексте",
        "small": "Текст поэмы находится в общественном достоянии. Названия частей и иллюстрации сделаны для этого издания.",
        "description": "На пиру у Ивана Грозного молодой опричник Кирибеевич не пьёт вина: он полюбил красавицу Алёну Дмитревну, а она мужняя жена. Опозоренный купец Степан Парамонович Калашников выходит против царского любимца на кулачный бой на Москве-реке, при самом царе. Поэма Лермонтова 1837 года в духе народных былин и песен, о чести и правде.",
        "thumb_sub": "ПОЭМА О СТАРОЙ МОСКВЕ<br>АУДИОКНИГА", "hashtags": "#Лермонтов #аудиокнига #поэзия #русскаяклассика #КупецКалашников",
        "tags": ["Лермонтов", "Михаил Лермонтов", "Песня про купца Калашникова", "купец Калашников", "Иван Грозный", "поэма", "аудиокнига", "русская классика", "школьная программа"],
    },
}
json.dump(book, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
cyr = lambda s: len(re.findall(r"[А-Яа-яЁё́]+(?:-[А-Яа-яЁё́]+)*", s))
lat = lambda s: len(re.findall(r"[A-Za-z]+(?:[’'-][A-Za-z]+)*", s))
print(f"513 lines, {len(stanzas)} stanzas; words RU {sum(cyr(l) for s in stanzas for l in s['ru'])}, EN {sum(lat(l) for s in stanzas for l in s['en'])}; "
      f"{len(rows)} rows; {len(REG)} pictures, {len(SCENES)} scenes; lines per part", {p: sum(s['to'] - s['from'] + 1 for s in stanzas if s['part'] == p) for p in PARTS})
