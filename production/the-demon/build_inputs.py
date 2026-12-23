#!/usr/bin/env python3
"""From raw/source.wiki (the Russian text, read by parse.py) and tr/*.txt (our English, stanza for stanza and line for line) writes
source_clean.json, translation_en.json, both voice scripts, both Gemini voice files and book.json.  Run in this folder."""
import json, re, sys
sys.dont_write_bytecode = True
import parse
from make_art_demon import REG

PREFIX = "The_Demon"
PARTS = ["I", "II"]
NAMES = {"I": "The Exile and the Bride", "II": "The Convent Cell"}
NAMES_RU = {"I": "Изгнанник и невеста", "II": "Монастырская келья"}
WHO_EN = {"Тамара": "Tamara", "Демон": "Demon"}
DOTS = ". " * 15
EM = " "
INDENT = {15: 7, 5: 2}

blocks = parse.blocks()
en_all = "".join(open(f"tr/{i}.txt", encoding="utf-8").read() for i in (1, 2, 3))
EN = [x.strip("\n").split("\n") for x in re.split(r"^== \d+\n", en_all, flags=re.M)[1:]]

# ---- stanzas with global line numbers, and the paragraphs of both editions
stanzas, n, part = [], 0, None
T = {"ru": {p: [] for p in PARTS}, "en": {p: [] for p in PARTS}}


def mark(ru, en):
    T["ru"][part].append("§ " + ru)
    T["en"][part].append("§ " + en)


for b in blocks:
    if b[0] == "part":
        part = b[1]
    elif b[0] == "sec":
        mark(b[1], b[1])
    elif b[0] == "who":
        mark(b[1], WHO_EN[b[1]])
    elif b[0] == "dots":
        mark(DOTS.strip(), DOTS.strip())
    elif b[0] == "rule":
        if part == "II":                       # the rule before the epilogue (the one that closes Part I is the part break itself)
            mark("———", "———")
        elif part == "I":
            continue
    else:
        ru, en = [t for _, t in b[1]], list(EN[len(stanzas)])
        assert len(ru) == len(en), (len(stanzas) + 1, ru[0], len(ru), len(en))
        for lines in (ru, en):                 # a second footnote in one stanza gets two asterisks
            stars = [i for i, l in enumerate(lines) if "*" in l]
            for k, i in enumerate(stars[1:], 2):
                lines[i] = lines[i].replace("*", "*" * k)
        ind = [INDENT.get(i, 0) for i, _ in b[1]]
        stanzas.append({"part": part, "from": n + 1, "to": n + len(ru), "ru": ru, "en": en, "who": None})
        for lang, lines in (("ru", ru), ("en", en)):
            T[lang][part].append("\n".join(EM * d + l for d, l in zip(ind, lines)))
        n += len(ru)
assert len(stanzas) == len(EN) == 55 and n == 1138, (len(stanzas), len(EN), n)
RU_LINE = {s["from"] + i: l for s in stanzas for i, l in enumerate(s["ru"])}

# ---- speakers
who = {i: "NARRATOR" for i in RU_LINE}


def find(start):
    hit = [i for i, l in RU_LINE.items() if l.replace("\xa0", " ").startswith(start)]
    assert len(hit) == 1, (start, hit)
    return hit[0]


def say(a, b, speaker):
    for i in range(a, b + 1):
        who[i] = speaker


say(find("«Не плачь, дитя"), find("Сны золотые навевать"), "DEMON")
say(find("«Отец, отец"), find("Как гроб, заранее"), "TAMARA")
say(find("«Дух беспокойный"), find("Кто звал тебя?»"), "ANGEL")
say(find("«Она моя! — сказал"), find("Здесь я владею"), "DEMON")
say(find("«Исчезни"), find("И рай открылся"), "ANGEL")
say(find("Посланник неба отвечал"), find("Посланник неба отвечал"), "NARRATOR")
cur_who, k = None, 0          # the dialogue of Part II, section X, is printed with the speakers' names
for b in blocks:
    if b[0] == "who":
        cur_who = {"Тамара": "TAMARA", "Демон": "DEMON"}[b[1]]
    elif b[0] == "sec":
        cur_who = None
    elif b[0] == "st":
        if cur_who:
            say(stanzas[k]["from"], stanzas[k]["to"], cur_who)
        k += 1

# ---- scenes: (start of the first Russian line, picture)
SCENES = [("Печальный Демон", "1_exile"), ("И над вершинами", "2_caucasus"), ("И перед ним иной", "3_georgia"), ("Высокий дом", "4_house"),
          ("Всегда безмолвно", "5_dance"), ("И Демон видел", "6_gaze"), ("Измучив доброго", "7_caravan"), ("И вот часовня", "8_chapel"),
          ("Затихло всё", "9_night"), ("Несётся конь", "10_horse"), ("На беззаботную", "11_weeping"), ("На воздушном", "12_stars"),
          ("Слова умолкли", "13_dream"), ("«Отец, отец", "14_father"), ("И в монастырь", "15_convent"), ("Но, полно думою", "16_icon"),
          ("Вечерней мглы", "17_song"), ("И входит он", "18_angel"), ("О! кто ты", "19_cell"), ("Лишь только божие", "20_exiled"),
          ("И скрылся я", "21_storm"), ("Зачем мне знать", "19_cell"), ("Клянусь я первым", "22_oath"), ("Тебя я, вольный", "23_realm"),
          ("И он слегка", "24_kiss"), ("В то время сторож", "25_watchman"), ("Как пери спящая", "26_peri"), ("Толпой соседи", "27_procession"),
          ("И скоро меж", "28_church"), ("В пространстве синего", "29_ascent"), ("И Ангел строгими", "30_alone"), ("На склоне каменной", "31_ruins"),
          ("Но церковь на крутой", "28_church")]
SCENE_AT = [(find(s), art) for s, art in SCENES]
assert [a for a, _ in SCENE_AT] == sorted(a for a, _ in SCENE_AT)

# ---- cuts of the voice script: every stanza start, every scene start, and a sentence end inside any very long speech
starts = {s["from"] for s in stanzas} | {a for a, _ in SCENE_AT}
size = 0
for i in sorted(RU_LINE):
    if i in starts or who[i] != who[i - 1]:
        size = 0
    elif size > 900 and re.search(r"[.!?…][»]?$", RU_LINE[i - 1]):
        starts.add(i)
        size = 0
    size += len(RU_LINE[i]) + 1
scene_ids = {}


def clean(line):
    return line.replace("*", "")


def script(lang, intro):
    rows = []

    def add(p, par, speaker, text):
        rows.append({"id": len(rows) + 1, "part": p, "paragraph": par, "speaker": speaker, "text": text})
    add("I", 0, "NARRATOR", intro)
    par = {p: 0 for p in PARTS}
    for s in stanzas:
        cuts = sorted(x for x in starts if s["from"] <= x <= s["to"]) + [s["to"] + 1]
        for a, e in zip(cuts, cuts[1:]):
            par[s["part"]] += 1
            scene_ids.setdefault(lang, {})[a] = len(rows) + 1
            i = a
            while i < e:
                j = i
                while j < e and who[j] == who[i]:
                    j += 1
                add(s["part"], par[s["part"]], who[i], "\n".join(clean(l) for l in s[lang][i - s["from"]:j - s["from"]]))
                i = j
    return rows


rows = script("en", "The Demon. An Eastern Tale. By Mikhail Lermontov.")
rows_ru = script("ru", "Михаил Юрьевич Лермонтов. Демон. Восточная повесть.")
assert [(r["id"], r["part"], r["paragraph"], r["speaker"]) for r in rows] == [(r["id"], r["part"], r["paragraph"], r["speaker"]) for r in rows_ru]
for lang, rr in (("ru", rows_ru), ("en", rows)):      # the scripts hold every line of the text, in order, unchanged
    assert "\n".join(r["text"] for r in rr[1:]) == "\n".join(clean(l) for s in stanzas for l in s[lang])

# ---- Lermontov's footnotes, keyed by the asterisked word of the printed line
FOOT = {"ru": ["Покрывало.", "Вроде волынки.", "Верхняя одежда с откидными рукавами.", "Стремена у грузин вроде башмаков из звонкого металла.", "Шапка вроде ериванки.", "Род гитары."],
        "en": ["A veil.", "A kind of bagpipe.", "An outer garment with hanging sleeves.", "Georgian stirrups are a kind of slipper of ringing metal.", "A cap like the Yerevan cap.", "A kind of guitar."]}
for lang in ("ru", "en"):
    marked = [l for s in stanzas for l in s[lang] if "*" in l]
    assert len(marked) == 6, (lang, marked)
footnotes = {lang: {l: ("**" if "**" in l else "*") + " " + note + (" (Примечание Лермонтова.)" if lang == "ru" else " (Lermontov’s note.)")
                    for l, note in zip([l for s in stanzas for l in s[lang] if "*" in l], FOOT[lang])} for lang in ("ru", "en")}

json.dump([{"part": p, "paragraphs": T["ru"][p], "other_blocks": []} for p in PARTS], open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(T["en"], open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(rows, open(f"{PREFIX}_voice_script.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(rows_ru, open(f"{PREFIX}_voice_script_ru.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
with open(f"{PREFIX}_voice_script.md", "w", encoding="utf-8") as f:
    cur = None
    for r in rows:
        if r["part"] != cur:
            cur = r["part"]
            f.write(f"\n## {cur} · {NAMES[cur]}\n\n")
        f.write(f"**{r['speaker']}**: {r['text']}\n\n")

VOICES = {"NARRATOR": "Charon", "DEMON": "Algieba", "TAMARA": "Leda", "ANGEL": "Iapetus"}
assert {r["speaker"] for r in rows} == set(VOICES)
for path in ("voices_gemini_en.json", "voices_gemini.json"):
    json.dump({k: {"voice": v, "style": ""} for k, v in VOICES.items()}, open(path, "w"), indent=1)

# ---- PDF pictures: (start of a Russian line in the stanza they follow, picture, caption, caption_ru)
FIGURES = [
    ("Княжна Тамара", "4_house", "“The young princess Tamara goes to fetch her water.”", "«Княжна Тамара молодая к Арагве ходит за водой»."),
    ("Берёт невеста", "5_dance", "“Takes up her tambourine in turn.”", "«И бубен свой берёт невеста молодая»."),
    ("Измучив доброго", "7_caravan", "“He leads his richly laden caravan.”", "«Ведёт богатый караван»."),
    ("Упала на постель", "11_weeping", "“A voice of magic there above her.”", "«Волшебный голос над собой»."),
    ("«Отец, отец", "14_father", "“Oh father, father, cease your threats.”", "«Отец, отец, оставь угрозы»."),
    ("Вечерней мглы", "17_song", "“A heavy tear comes rolling down.”", "«Слеза тяжелая катится»."),
    ("«Дух беспокойный", "18_angel", "“Protector of the lovely sinner.”", "«Хранитель грешницы прекрасной»."),
    ("Оставь меня, о дух", "19_cell", "“Leave me alone, O cunning spirit!”", "«Оставь меня, о дух лукавый!»"),
    ("Зачем, красавица", "20_exiled", "“Space spread its blue in front of me.”", "«Синело предо мной пространство»."),
    ("Кто б ни был ты", "22_oath", "“No! give to me a fateful oath.”", "«Нет! дай мне клятву роковую»."),
    ("Клянусь я первым", "23_realm", "“And you shall be queen of the world.”", "«И будешь ты царицей мира»."),
    ("Как пери спящая", "26_peri", "“Fair as a peri lost in slumber.”", "«Как пери спящая мила»."),
    ("В пространстве синего", "29_ascent", "“And from the world a sinful soul he carried.”", "«И душу грешную от мира он нёс»."),
    ("На склоне каменной", "31_ruins", "“The jagged walls of an old ruin.”", "«Зубцы развалины старинной»."),
]
figs = []
for start, art, cap, cap_ru in FIGURES:
    line = find(start)
    s = next(s for s in stanzas if s["from"] <= line <= s["to"])
    after = sum(1 for x in stanzas if x["part"] == s["part"] and x["to"] <= s["to"])
    figs.append({"part": s["part"], "after": after, "art": art, "caption": cap, "caption_ru": cap_ru})

SRC = ("Text from ru.wikisource.org, the final redaction of 1839, after M. Yu. Lermontov, Complete Poems in 2 volumes (Leningrad: Sovetsky Pisatel, 1989), vol. 2, "
       "pp. 436-468; checked against the FEB-web copy of that edition.")
SRC_RU = ("Последняя редакция (1839). Текст с ru.wikisource.org, по изданию: М. Ю. Лермонтов, Полное собрание стихотворений в 2 томах (Л.: Советский писатель, 1989), "
          "т. 2, с. 436—468; сверен с копией этого издания в ФЭБ.")
book = {
    "slug": "the-demon", "prefix": PREFIX, "lang": "en", "title": "The Demon", "author": "Mikhail Lermontov", "author_ru": "Михаил Лермонтов",
    "year": 1839, "title_original": "Демон. Восточная повесть",
    "publication_note": "an Eastern tale in verse, its final redaction finished in 1839; banned in Russia in Lermontov’s lifetime and first printed in full in 1856",
    "source_note": SRC, "translated_from": "the Russian original",
    "text_note": "An unrhymed English translation from the Russian original, line for line. The names of the two parts were made for this edition.",
    "parts": PARTS, "names": NAMES, "art": {"I": "2_caucasus", "II": "15_convent"}, "figures": figs,
    "scenes": [{"id": scene_ids["en"][a], "art": art} for a, art in SCENE_AT],
    "art_alt": {k: v[1] for k, v in REG.items()}, "focus": {k: v[2] for k, v in REG.items()}, "fx": {k: v[3] for k, v in REG.items() if v[3]},
    "footnotes": footnotes,
    "glossary": [
        ["Kazbek", "a great snow-covered volcano of the central Caucasus, 5,000 metres high."],
        ["Daryal, Terek", "the gorge through the main range, and the river that rushes through it."],
        ["Aragva", "a river of Georgia flowing south from the mountains."],
        ["chadra", "a long veil that covers a woman from head to foot."],
        ["zurna", "a shrill reed pipe of the Caucasus."],
        ["Sinodal", "the domain of Tamara’s bridegroom."],
        ["chukha", "a man’s long outer coat with hanging sleeves."],
        ["Karabakh", "a mountain land famous for its golden horses."],
        ["papakh", "a tall cap of sheepskin."],
        ["Ossetian", "of a mountain people of the central Caucasus."],
        ["chingur", "a plucked stringed instrument of Georgia."],
        ["canon", "here, a set of hymns and prayers read to ward off evil."],
        ["peri", "in Persian tales, a beautiful winged spirit."],
        ["Koishaur valley", "the valley of the Aragva below the mountain pass."],
    ],
    "thumb_art": "19_cell", "thumb_position": "50% 50%", "thumb_sub": "AN EASTERN TALE IN VERSE<br>FULL-CAST AUDIOBOOK", "cover_bg": ["#0b0c2c", "#161a42"],
    "summary": "An exiled spirit, weary of doing evil, sees the Georgian princess Tamara dancing on the eve of her wedding and for the first time in ages longs to love. "
               "Lermontov’s great poem of the Caucasus, of rebellion, temptation and mercy.",
    "site_description": "Cast out of paradise, the Demon flies over the Caucasus and finds nothing in the world worth loving, until he sees Tamara, daughter of the old prince Gudal, "
                        "dancing on the eve of her wedding. Her bridegroom never arrives alive, and even the walls of a mountain convent cannot shut out the voice that comes to her at night. "
                        "Lermontov’s poem, banned in Russia in his lifetime, in the final redaction of 1839 and an English translation that follows the Russian line for line.",
    "tags": ["Lermontov", "Mikhail Lermontov", "The Demon", "Demon Lermontov", "Tamara", "Caucasus", "narrative poem", "Romanticism", "audiobook",
             "full cast audiobook", "classic literature", "Russian literature", "public domain", "English audiobook"],
    "hashtags": "#Lermontov #audiobook #poetry #russianliterature #publicdomain", "playlist": "PLVuswr3XMg9E",
    "ru": {
        "title": "Демон", "author": "Михаил Лермонтов", "names": NAMES_RU,
        "note": "Восточная повесть. Поэма в издании для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU, "contents": "Содержание", "back": "О тексте",
        "small": "Текст поэмы находится в общественном достоянии. Названия частей и иллюстрации сделаны для этого издания.",
        "description": "Изгнанный из рая Демон летает над Кавказом и не находит в мире ничего достойного любви, пока не видит княжну Тамару, танцующую накануне свадьбы. "
                       "Жених не доезжает до неё живым, и даже стены горного монастыря не защищают от голоса, что приходит к ней по ночам. Поэма Лермонтова о гордости, "
                       "искушении и милосердии, в последней редакции 1839 года.",
        "thumb_sub": "ВОСТОЧНАЯ ПОВЕСТЬ<br>АУДИОКНИГА", "hashtags": "#Лермонтов #Демон #аудиокнига #поэзия #русскаяклассика",
        "tags": ["Лермонтов", "Михаил Лермонтов", "Демон", "Демон Лермонтова", "восточная повесть", "Тамара", "поэма", "аудиокнига", "русская классика"],
    },
}
json.dump(book, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
cyr = lambda s: len(re.findall(r"[А-Яа-яЁё́]+(?:-[А-Яа-яЁё́]+)*", s))
lat = lambda s: len(re.findall(r"[A-Za-z]+(?:[’'-][A-Za-z]+)*", s))
en_words = sum(lat(l) for s in stanzas for l in s["en"])
print(f"{n} text lines (1132 verse lines), {len(stanzas)} stanzas; words RU {sum(cyr(l) for s in stanzas for l in s['ru'])}, EN {en_words} (~{en_words/150:.0f} min); "
      f"{len(rows)} rows, longest {max(len(r['text']) for r in rows_ru)} chars RU; {len(REG)} pictures, {len(SCENE_AT)} scenes, {len(figs)} PDF figures")
w = [lat(r["text"]) for r in rows]
ids = [scene_ids["en"][a] for a, _ in SCENE_AT] + [len(rows) + 1]
print("scene minutes:", [round(sum(w[a - 1:b - 1]) / 150, 1) for a, b in zip(ids, ids[1:])])
