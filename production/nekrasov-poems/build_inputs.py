#!/usr/bin/env python3
"""From raw/ru_text.txt (ru.wikisource, made by raw/parse.py) and raw/en1-4.txt (our English, line for line) writes source_clean.json,
translation_en.json, both voice scripts, both Gemini voice files and book.json.  Run in this folder."""
import json, re

PREFIX = "Selected_Poems"
ROMAN = "I II III IV V VI VII VIII IX X XI XII XIII XIV XV".split()


def read(path):
    """{poem number: [blocks]}; a block is a heading string ("§ ...") or a list of verse lines (a stanza)."""
    out, n, cur = {}, None, []
    for line in open(path, encoding="utf-8").read().split("\n") + [""]:
        if line.startswith("## ") or line.startswith("§") or not line.strip(" \t"):
            if cur:
                out[n].append(cur)
                cur = []
            if line.startswith("## "):
                n = int(line[3:])
                out[n] = []
            elif line.startswith("§"):
                out[n].append(line)
        else:
            cur.append(line)
    return out


ru = read("raw/ru_text.txt")
en = {}
for k in (1, 2, 3, 4):
    en.update(read(f"raw/en{k}.txt"))
ru[15].insert(0, "§ А. Н. Е<рако>ву")
en[15].insert(0, "§ To A. N. Yerakov")
assert list(ru) == list(en) == list(range(1, 16))


def para(block):
    if isinstance(block, str):
        return "§ " + block.lstrip("§ ").replace(" // ", "\n")
    return "\n".join(block)


T = {"ru": {}, "en": {}}
for i, p in enumerate(ROMAN, 1):
    a, b = ru[i], en[i]
    assert len(a) == len(b), p
    for j, (x, y) in enumerate(zip(a, b)):
        assert isinstance(x, str) == isinstance(y, str), (p, j)
        if not isinstance(x, str):
            assert len(x) == len(y), (p, j, len(x), len(y))
            lead = [re.match("\u2003*", l)[0] for l in x]        # the indents of the Russian lines, copied to the English ones
            b[j] = [w + l.lstrip() for w, l in zip(lead, y)]
    T["ru"][p] = [para(x) for x in a]
    T["en"][p] = [para(x) for x in b]
json.dump([{"part": p, "paragraphs": T["ru"][p], "other_blocks": []} for p in ROMAN], open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(T["en"], open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

NAMES = dict(zip(ROMAN, ["On the Road", "The Troika", "“Yesterday, some time past five”", "“I do not love your irony”", "The Unreaped Strip",
    "“Hearkening to the horrors of war”", "The Schoolboy", "Reflections at the Front Entrance", "Peasant Children", "“The harvest toil is at its height”",
    "The Green Noise", "The Railway", "General Toptygin", "Grandfather Mazai and the Hares", "Elegy"]))
NAMES_RU = dict(zip(ROMAN, ["В дороге", "Тройка", "«Вчерашний день, часу в шестом…»", "«Я не люблю иронии твоей…»", "Несжатая полоса",
    "«Внимая ужасам войны…»", "Школьник", "Размышления у парадного подъезда", "Крестьянские дети", "«В полном разгаре страда деревенская…»",
    "Зелёный Шум", "Железная дорога", "Генерал Топтыгин", "Дедушка Мазай и зайцы", "Элегия"]))
dates_ru = json.load(open("raw/dates.json", encoding="utf-8"))
DATES_RU = {p: d.strip("<>") for p, d in zip(ROMAN, dates_ru)}
DATES = dict(DATES_RU, **{"XI": "early 1863"})
DATES = {p: d.replace("—", "–") for p, d in DATES.items()}


def block_of(p, ru_words):
    """index in T[p] of the block that holds these Russian words."""
    hits = [j for j, t in enumerate(T["ru"][p]) if ru_words in t]
    assert len(hits) == 1, (p, ru_words, hits)
    return hits[0]


def line_of(p, ru_words):
    j = block_of(p, ru_words)
    k = [i for i, l in enumerate(T["ru"][p][j].split("\n")) if ru_words in l]
    assert len(k) == 1, (p, ru_words, k)
    return j, k[0]


# pictures: the first one of each poem is its part picture; the others change the picture inside a long poem
ART = dict(zip(ROMAN, ["01_road", "02_troika", "03_haymarket", "04_river_autumn", "05_strip", "06_mother", "07_schoolboy", "08_entrance", "09_barn",
                       "10_harvest", "11_green", "12_autumn", "13_toptygin", "14_mazai", "15_elegy"]))
EXTRA = [  # (part, first Russian words of the line where the scene starts, picture, caption line in Russian, the same line in English)
    ("VIII", "Назови мне такую обитель", "08b_volga", "Выдь на Волгу", "Go out to the Volga"),
    ("IX", "Ух, жарко!", "09b_river", "Река луговая: спрыгну́ли гурьбой", "The meadow river: they leapt in all in a bunch"),
    ("IX", "Однажды, в студеную зимнюю пору", "09c_vlas", "Лошадку ведет под уздцы мужичок", "A little peasant leads the horse by the bridle"),
    ("XII", "«Добрый папаша!", "12b_ghosts", "Что там? Толпа мертвецов!", "What is there? A crowd of the dead!"),
    ("XII", "Праздный народ расступается чинно", "12c_barrel", "Бочку рабочим вина выставляю", "I’m setting out a barrel of wine for the workmen"),
    ("XIV", "Мы за деревней в реке очутились", "14b_shore", "Берег завидели плуты косые", "The squint-eyed rogues had sighted the shore"),
]

# speakers
BOY = {}
n = 0
for j, t in enumerate(T["ru"]["IX"]):
    if t.startswith("§ ") and t[2:].split(" ")[0] in ("Первый", "Второй", "Третий", "Четвертый", "Пятый", "Шестой", "Седьмой", "Восьмой", "Девятый"):
        BOY[j + 1] = "BOY_1" if t[2:].split(" ")[0] in ("Первый", "Третий", "Пятый", "Седьмой", "Девятый") else "BOY_2"
c0, c1 = block_of("I", "Самому мне невесело"), block_of("I", "Разве только под пьяную руку")
g0 = block_of("XII", "Был я недавно"), block_of("XII", "Светлую сторону")
m0 = block_of("XIV", "Старый Мазай разболтался"), line_of("XIV", "«В нашем болотистом")


def speaker(p, j, k):
    if p == "I" and c0 <= j <= c1:
        return "COACHMAN"
    if p == "IX" and j in BOY:
        return BOY[j]
    if p == "XII" and g0[0] <= j <= g0[1] and "Я говорю не для вас" not in T["ru"][p][j].split("\n")[k]:
        return "GENERAL"
    if p == "XIV" and (j, k) >= m0[1]:
        return "MAZAI"
    return "NARRATOR"


SCENE_AT = {(p, *line_of(p, w)): art for p, w, art, _, _ in EXTRA}


def script(lang):
    rows, scenes, figs = [], [], []

    def add(part, par, who, text):
        rows.append({"id": len(rows) + 1, "part": part, "paragraph": par, "speaker": who, "text": text})
        return len(rows)

    for p in ROMAN:
        name = (NAMES if lang == "en" else NAMES_RU)[p].strip("“”«»…")
        title = name + ("" if name[-1] in ".!?" else ".")
        if p == "I":
            title = ("Nikolai Nekrasov. Selected Poems. " if lang == "en" else "Николай Алексеевич Некрасов. Избранные стихи. ") + title
        scenes.append({"id": add(p, 0, "NARRATOR", title), "art": ART[p]})
        par = 0
        for j, t in enumerate(T[lang][p]):
            if t.startswith("§ "):
                if "\n" in t:                      # the epigraph of The Railway is read; other headings are not
                    par += 1
                    add(p, par, "NARRATOR", t[2:])
                continue
            lines = t.split("\n")
            base = T["ru"][p][j].split("\n")   # both scripts are cut at the same lines, chosen from the Russian
            a = 0
            while a < len(lines):                  # a new row at a scene, at a change of speaker, and after about 700 characters
                b, size = a + 1, len(base[a])
                while b < len(lines) and (p, j, b) not in SCENE_AT and speaker(p, j, b) == speaker(p, j, a):
                    if size > 700 and base[b - 1].rstrip("”’»)")[-1:] in ".!?…":
                        break
                    size += len(base[b])
                    b += 1
                par += 1
                rid = add(p, par, speaker(p, j, a), "\n".join(l.strip() for l in lines[a:b]))
                if (p, j, a) in SCENE_AT:
                    scenes.append({"id": rid, "art": SCENE_AT[(p, j, a)]})
                a = b
    return rows, scenes


rows, scenes = script("en")
rows_ru, scenes_ru = script("ru")
assert [(r["id"], r["part"], r["paragraph"], r["speaker"]) for r in rows] == [(r["id"], r["part"], r["paragraph"], r["speaker"]) for r in rows_ru]
assert scenes == scenes_ru and len(scenes) == 15 + len(EXTRA)
for lang, rr in (("ru", rows_ru), ("en", rows)):       # the scripts hold every verse line, in order, unchanged
    have = " ".join(" ".join(r["text"] for r in rr if r["paragraph"]).split())
    want = " ".join(" ".join(t[2:] if t.startswith("§ ") else t for p in ROMAN for t in T[lang][p] if not t.startswith("§ ") or "\n" in t).split())
    assert have == want, lang
json.dump(rows, open(f"{PREFIX}_voice_script.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(rows_ru, open(f"{PREFIX}_voice_script_ru.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
VOICES = {"NARRATOR": "Charon", "COACHMAN": "Enceladus", "BOY_1": "Puck", "BOY_2": "Leda", "GENERAL": "Orus", "MAZAI": "Algieba"}
assert {r["speaker"] for r in rows} == set(VOICES)
for path in ("voices_gemini_en.json", "voices_gemini.json"):
    json.dump({k: {"voice": v, "style": ""} for k, v in VOICES.items()}, open(path, "w"), indent=1)

figures = []
for p, w, art, cap_ru, cap in EXTRA:
    j, _ = line_of(p, w)
    jc = block_of(p, cap_ru)                                  # the picture follows the stanza that holds the caption line
    assert cap_ru in T["ru"][p][jc] and cap in T["en"][p][jc], (art, cap)
    after = sum(1 for t in T["ru"][p][:jc + 1] if not t.startswith("§ "))
    figures.append({"part": p, "after": after, "art": art, "caption": f"“{cap}”", "caption_ru": f"«{cap_ru}»"})

ALT = {
    "01_road": "A cart drawn by three horses on a country road at evening, a coachman and his passenger",
    "02_troika": "A dark-haired girl with a red ribbon stands by the road while a troika races past",
    "03_haymarket": "A poet on the Haymarket square meets his Muse, a pale figure in white",
    "04_river_autumn": "A man and a woman walk apart by a rough autumn river",
    "05_strip": "A single strip of unreaped wheat in an empty field, rooks flying away",
    "06_mother": "A mother in black sits under a weeping willow by the water at dusk",
    "07_schoolboy": "A barefoot boy with a knapsack and a book walks a road through fir woods beside a cart",
    "08_entrance": "A doorman on the steps of a grand house; three peasants with knapsacks walk away",
    "08b_volga": "Barge haulers pull a boat along the Volga on a towline",
    "09_barn": "A hunter lies in the hay with his dog while children’s eyes peep through the chinks of the barn",
    "09b_river": "Village children splash in a meadow river",
    "09c_vlas": "A little boy in big boots leads a horse with a load of brushwood through the snow",
    "10_harvest": "A woman reaps with a sickle under a burning sun, her baby in a hanging cradle",
    "11_green": "Cherry orchards in blossom, new birch leaves and a village couple by their hut",
    "12_autumn": "A train runs through bright autumn woods",
    "12b_ghosts": "By moonlight the pale figures of the builders walk beside the train",
    "12c_barrel": "A contractor in a blue caftan sets out a barrel of wine for the workmen",
    "13_toptygin": "A bear rides alone in a sleigh drawn by three horses up to a posting station",
    "14_mazai": "Old Mazai in his boat takes hares off a log and a stump in the spring flood",
    "14b_shore": "Hares leap from Mazai’s boat onto the green shore",
    "15_elegy": "A poet walks among haycocks at sunset",
}
GLOSSARY = [
    ["sarafan", "a long sleeveless dress worn by peasant women."],
    ["Piter", "the familiar name of St Petersburg."],
    ["quitrent", "a fixed payment owed by a serf to the master, instead of work in his fields."],
    ["Haymarket", "Sennaya, a market square in St Petersburg where punishments were once carried out."],
    ["knout", "a heavy whip."],
    ["peasant from Archangel", "Mikhail Lomonosov (1711–1765), a fisherman’s son who became a great scholar and poet."],
    ["Vavilo, Volochok", "a peasant’s name; Vyshny Volochok, a town between Moscow and Petersburg."],
    ["Mordvin, Cheremis", "peoples of the Volga (the Cheremis are the Mari)."],
    ["Green Noise", "the people’s name for the waking of nature in spring (Nekrasov’s note)."],
    ["Kleinmichel", "Count P. A. Kleinmichel, the minister in charge of building the Petersburg–Moscow railway."],
    ["Apollo Belvedere", "a famous ancient statue in the Vatican."],
    ["Toptygin", "the bear’s nickname in Russian tales, the “stamper”."],
    ["verst, arshin, sazhen", "old measures: about 1.07 km, 71 cm and 2.13 m."],
    ["kvass", "a mild drink made from rye bread."],
]
SRC = ("The Russian text is that of ru.wikisource.org (which follows the Complete Works, 1981–2000), unchanged. "
       "The English translation, line for line, was made for this edition with AI (Claude); it seldom rhymes.")
book = {
    "slug": "nekrasov-poems", "prefix": PREFIX, "lang": "en", "title": "Selected Poems", "author": "Nikolai Nekrasov", "author_ru": "Николай Некрасов", "year": 1845,
    "title_original": "Избранные стихи", "publication_note": "fifteen poems written between 1845 and 1874",
    "source_note": SRC, "translated_from": "the Russian original, with AI (Claude) for this edition",
    "note": "Fifteen poems by Nikolai Nekrasov, the favourites of Russian schoolchildren among them, written between 1845 and 1874.",
    "text_note": "A new English translation made with AI (Claude), line for line.",
    "parts": ROMAN, "names": NAMES, "art": ART, "figures": figures, "scenes": scenes, "art_alt": ALT, "dates": DATES, "toc_num_mm": 13,
    "glossary": GLOSSARY, "thumb_art": "14_mazai", "cover_bg": ["#141c42", "#43597c"],
    "summary": "Fifteen of Nekrasov’s shorter poems, from “On the Road” to “Grandfather Mazai and the Hares” and “The Railway”.",
    "site_description": "A coachman tells of his unhappy wife, peasant children peep into a barn, a bear rides to a posting station, old Mazai saves hares from the spring flood: fifteen poems by Nikolai Nekrasov, written between 1845 and 1874, in an English translation made for this edition with AI (Claude), line for line.",
    "tags": ["Nekrasov", "Nikolai Nekrasov", "Selected Poems", "Grandfather Mazai and the Hares", "The Railway", "Peasant Children", "Russian poetry", "Russian literature", "public domain"],
    "hashtags": "#Nekrasov #poetry #russianliterature #publicdomain",
    "ru": {"title": "Избранные стихи", "author": "Николай Некрасов", "names": NAMES_RU, "dates": DATES_RU,
           "note": "Пятнадцать стихотворений, написанных с 1845 по 1874 год, среди них — любимые школьные. Издание для чтения с оригинальными иллюстрациями.",
           "source_note": "Тексты по русской Викитеке (по Полному собранию сочинений и писем Н. А. Некрасова в 15 томах, 1981—2000), без изменений.",
           "contents": "Содержание", "back": "О тексте",
           "small": "Тексты находятся в общественном достоянии. Иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
           "description": "Пятнадцать стихотворений Николая Алексеевича Некрасова: «В дороге», «Тройка», «Крестьянские дети», «Железная дорога», «Дедушка Мазай и зайцы» и другие.",
           "hashtags": "#Некрасов #стихи #поэзия #русскаяклассика",
           "tags": ["Некрасов", "Николай Некрасов", "стихи Некрасова", "Дедушка Мазай и зайцы", "Железная дорога", "Крестьянские дети", "русская поэзия", "школьная программа"]},
}
json.dump(book, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
words = {l: sum(len(r["text"].split()) for r in rr) for l, rr in (("en", rows), ("ru", rows_ru))}
print("rows", len(rows), "words", words, "longest row", max(len(r["text"]) for r in rows + rows_ru), "scenes", len(scenes), "figures", [(f["part"], f["after"]) for f in figures])
