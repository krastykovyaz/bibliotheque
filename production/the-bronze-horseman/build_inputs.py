#!/usr/bin/env python3
"""From raw/source.wiki (the Russian text) and translation_lines.txt (our English, line for line) writes source_clean.json,
translation_en.json, both voice scripts, both Gemini voice files, layout.json (for the PDF) and book.json.  Run in this folder."""
import json, re
from make_art_bronze import REG

PREFIX = "The_Bronze_Horseman"
# The only changes to the source (obvious scanning errors): (what the page has, what it should be)
FIXES = [("Cонны очи", "Сонны очи"),                      # a Latin "C" in a Russian word
         ("На сквозь простреленных", "Насквозь простреленных")]
PARTS = ["I", "II", "III", "IV"]
NAMES = {"I": "The City of Peter", "II": "The Flood", "III": "The Horseman", "IV": "The Author’s Notes"}
NAMES_RU = {"I": "Город Петра", "II": "Наводнение", "III": "Всадник", "IV": "Примечания автора"}
HEAD = {"en": {"I": "Preface", "II": "Part One", "III": "Part Two", "IV": "Author’s Notes"},
        "ru": {"I": "Предисловие", "II": "Часть первая", "III": "Часть вторая", "IV": "Примечания автора"}}
INTRO_HEAD = {"en": "Introduction", "ru": "Вступление"}

PREFACE_EN = ("The occurrence described in this tale is founded on truth. The details of the flood have been taken from the journals of the time. "
              "The curious may consult the account compiled by V. N. Berkh.")
NOTES_EN = [
    "Algarotti has said somewhere: “Pétersbourg est la fenêtre par laquelle la Russie regarde en Europe.”",
    "See Prince Vyazemsky’s verses to Countess Z***.",
    "Mickiewicz has described in splendid verses the day that preceded the Petersburg flood, in one of his best poems, “Oleszkiewicz”. It is only a pity "
    "that his description is not exact. There was no snow; the Neva was not covered with ice. Our description is truer, though it has none of the "
    "bright colours of the Polish poet.",
    "Count Miloradovich and Adjutant General Benkendorf.",
    "See the description of the monument in Mickiewicz. It is borrowed from Ruban, as Mickiewicz himself remarks.",
]


def strip_markup(t):
    return re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", t).replace("''", "").replace("&nbsp;", " ").replace("{{lang|fr|", "").replace("}}", "")


# ---------------------------------------------------------------- the Russian source
wiki = open("raw/source.wiki", encoding="utf-8").read()
preface_ru = strip_markup(re.search(r"<p>(.*?)</p>", wiki, re.S).group(1))
body = wiki[wiki.index("{{poem-section|{{Sc|Вступление}}}}"):wiki.index("|1833}}")]
# the author's notes stand in the page as references; the editor's footnotes are left out
NOTES_RU, NOTE_AT = [], []


def take_ref(m):
    t = m.group(1)
    if "прим. автора" not in t:
        return ""
    t = t[:t.index("(''прим. автора'')")].rstrip()
    NOTES_RU.append(strip_markup(t) + ("" if t.endswith(".") else "."))
    return "\x01%d\x01" % len(NOTES_RU)


body = re.sub(r"<ref>(.*?)</ref>", take_ref, body, flags=re.S)
assert len(NOTES_RU) == 5 == len(NOTES_EN), NOTES_RU
body = re.sub(r"\{\{№\|\d+\}\}", "", body).replace("''", "")
for bad, good in FIXES:
    assert body.count(bad) == 1, bad
    body = body.replace(bad, good)

EN = [b.split("\n") for b in open("translation_lines.txt", encoding="utf-8").read().strip().split("\n\n")]
# where the author's note numbers stand in the English: note -> the words they follow
NOTE_EN = {1: "To cut a window into Europe", 2: "with half an hour for night", 3: "And the pale day already breaks", 4: "His generals set out in haste", 5: "You made Russia rear up on end?"}

stanzas, part = [], "I"
for block in re.split(r"\n\s*\n", body.strip()):
    if "poem-section" in block:
        part = "II" if "Часть первая" in block else "III" if "Часть вторая" in block else "I"
        continue
    en = EN[len(stanzas)]
    st = {"part": part, "indent": block.startswith("{{indent|2}}"), "ru": [], "en": [], "stepped": [], "note_ru": {}, "note_en": {}}
    for i, line in enumerate(block.split("\n")):
        stepped = bool(re.match(r"\{\{indent\|(?!2\})", line))
        line = re.sub(r"\{\{indent\|[^}]*\}\}", "", line)
        m = re.search(r"\x01(\d)\x01", line)
        if m:
            st["note_ru"][i] = [int(m.group(1)), m.start()]
            line = line.replace(m.group(0), "")
        line = line.strip()
        assert not re.search(r"\{\{|\[\[|<|''|[A-Za-z\x01]", line), line
        st["ru"].append(line)
        st["stepped"].append(stepped)
    assert len(en) == len(st["ru"]), (len(stanzas) + 1, len(st["ru"]), len(en), st["ru"][0], en[0])
    st["en"] = en
    stanzas.append(st)
assert len(stanzas) == len(EN)
for n, words in NOTE_EN.items():
    hits = [(s, i) for s in stanzas for i, l in enumerate(s["en"]) if words in l]
    assert len(hits) == 1, (n, words)
    s, i = hits[0]
    s["note_en"][i] = [n, s["en"][i].index(words) + len(words)]
flat = [(s, i) for s in stanzas for i in range(len(s["ru"]))]
n_stepped = sum(sum(s["stepped"]) for s in stanzas)
assert len(flat) - n_stepped == 481, (len(flat), n_stepped)        # the poem has 481 verse lines
assert sum(len(s["note_ru"]) for s in stanzas) == 5

# ---------------------------------------------------------------- paragraphs for the PDF, with layout
LAYOUT = {}
for lang in ("ru", "en"):
    preface = preface_ru if lang == "ru" else PREFACE_EN
    notes = NOTES_RU if lang == "ru" else NOTES_EN
    T = {p: [] for p in PARTS}
    L = {p: [] for p in PARTS}
    T["I"].append(preface)
    L["I"].append({"prose": True, "italic": "В. Н. Берхом" if lang == "ru" else "V. N. Berkh"})
    T["I"].append("§ " + INTRO_HEAD[lang])
    prev = None
    for s in stanzas:
        lines = []
        for i, t in enumerate(s[lang]):
            note = s["note_" + lang].get(i)
            lines.append({"t": t, "pre": prev if s["stepped"][i] else None, "note": note,
                          "italic": ("он" if lang == "ru" else "He") if t.startswith("Стоял он" if lang == "ru" else "He stood") else None})
            prev = t
        T[s["part"]].append("\n".join(s[lang]))
        L[s["part"]].append({"indent": s["indent"], "lines": lines})
    for i, t in enumerate(notes):
        T["IV"].append(f"{i + 1}. {t}")
        L["IV"].append({"prose": True, "italic": "Oleszkiewicz" if i == 2 else None})
    LAYOUT[lang] = {"head": HEAD[lang], "parts": L}
    if lang == "ru":
        json.dump([{"part": p, "paragraphs": T[p], "other_blocks": []} for p in PARTS], open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    else:
        json.dump(T, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(LAYOUT, open("layout.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)


# ---------------------------------------------------------------- scenes: (first line of the Russian, picture)
def line_no(start):
    hits = [k for k, (s, i) in enumerate(flat) if s["ru"][i].startswith(start)]
    assert len(hits) == 1, (start, hits)
    return hits[0]


SCENES = [("На берегу пустынных", "1_shore"), ("Отсель грозить", "2_window"), ("Прошло сто лет", "3_city"), ("Люблю тебя, Петра", "4_white_night"),
          ("Люблю зимы твоей", "5_parade"), ("Красуйся, град", "3_city"), ("Над омрачённым", "6_garret"), ("«Жениться?", "7_dream"), ("Так он мечтал", "6_garret"),
          ("Поутру над её", "8_surge"), ("Осада! приступ", "9_flood"), ("Увы! всё гибнет", "10_balcony"), ("Тогда, на площади", "11_lion"),
          ("Но вот, насытясь", "8_surge"), ("Евгений смотрит", "12_ferry"), ("Несчастный", "13_ruins"), ("Но бедный, бедный", "14_wanderer"),
          ("Евгений вздрогнул", "15_idol"), ("И он по площади пустой", "16_chase"), ("И с той поры", "14_wanderer"), ("Остров малый", "17_island")]
cut_at = {line_no(a): art for a, art in SCENES}
SPEAKERS = {}      # global line index -> speaker (everything else is the narrator)
for a, b, who in (("Отсель грозить", "И запируем", "PETER"), ("«Жениться?", "И внуки нас", "EVGENY")):
    for k in range(line_no(a), line_no(b) + 1):
        SPEAKERS[k] = who
scene_rows = []


def script(lang):
    rows, par = [], {p: 0 for p in PARTS}

    def add(p, speaker, text, new_par=True):
        if new_par:
            par[p] += 1
        rows.append({"id": len(rows) + 1, "part": p, "paragraph": par[p], "speaker": speaker, "text": text})
        return len(rows)
    ru = lang == "ru"
    add("I", "NARRATOR", "Александр Сергеевич Пушкин. Медный всадник. Петербургская повесть." if ru else "The Bronze Horseman. A Petersburg Tale. By Alexander Pushkin.")
    first = add("I", "NARRATOR", HEAD[lang]["I"] + ".")
    add("I", "NARRATOR", preface_ru if ru else PREFACE_EN)
    add("I", "NARRATOR", INTRO_HEAD[lang] + ".")
    scenes = [{"id": first, "art": "1_shore"}]
    current, k = "I", 0
    for s in stanzas:
        if s["part"] != current:
            current = s["part"]
            add(current, "NARRATOR", HEAD[lang][current] + ".")
        i = 0
        while i < len(s[lang]):
            who = SPEAKERS.get(k + i, "NARRATOR")
            j = i + 1
            while j < len(s[lang]) and SPEAKERS.get(k + j, "NARRATOR") == who and k + j not in cut_at:
                j += 1
            rid = add(current, who, "\n".join(s[lang][i:j]))
            if k + i in cut_at and cut_at[k + i] != "1_shore":
                head_before = rows[-2]["text"] == HEAD[lang][current] + "."      # a scene that opens a part starts at its heading
                scenes.append({"id": rid - 1 if head_before else rid, "art": cut_at[k + i]})
            i = j
        k += len(s[lang])
    add("IV", "NARRATOR", "Примечания автора." if ru else "The author’s notes.")
    scenes.append({"id": len(rows), "art": "3_city"})
    for t in (NOTES_RU if ru else NOTES_EN):
        add("IV", "NARRATOR", t)
    assert "\n".join(r["text"] for r in rows if "\n".join(l for s in stanzas for l in s[lang]).find(r["text"]) >= 0 and r["paragraph"]) != ""
    return rows, scenes


rows, scenes = script("en")
rows_ru, scenes_ru = script("ru")
assert [(r["id"], r["part"], r["paragraph"], r["speaker"]) for r in rows] == [(r["id"], r["part"], r["paragraph"], r["speaker"]) for r in rows_ru]
assert scenes == scenes_ru and len(scenes) == len(SCENES) + 1
# the scripts hold every line of the text, in order, unchanged
for lang, rr in (("ru", rows_ru), ("en", rows)):
    poem = "\n".join(l for s in stanzas for l in s[lang])
    heads = {h + "." for h in HEAD[lang].values()} | {INTRO_HEAD[lang] + "."}
    got = "\n".join(r["text"] for r in rr[1:] if r["part"] != "IV" and r["text"] not in heads and r["text"] not in (preface_ru, PREFACE_EN))
    assert got == poem, lang
json.dump(rows, open(f"{PREFIX}_voice_script.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(rows_ru, open(f"{PREFIX}_voice_script_ru.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
with open(f"{PREFIX}_voice_script.md", "w", encoding="utf-8") as f:
    cur = None
    for r in rows:
        if r["part"] != cur:
            cur = r["part"]
            f.write(f"\n## {cur} · {NAMES[cur]}\n\n")
        f.write(f"**{r['speaker']}**: {r['text']}\n\n")
VOICES = {"NARRATOR": "Charon", "PETER": "Algenib", "EVGENY": "Iapetus"}
assert {r["speaker"] for r in rows} == set(VOICES)
for path in ("voices_gemini_en.json", "voices_gemini.json"):
    json.dump({k: {"voice": v, "style": ""} for k, v in VOICES.items()}, open(path, "w"), indent=1)

# ---------------------------------------------------------------- PDF pictures: (last line of the stanza they follow, picture, captions)
FIGURES = [
    ("И запируем", "2_window", "“All flags will come to be our guests.”", "«Все флаги в гости будут к нам»."),
    ("Порфироносная вдова", "3_city", "“The Neva has put on her granite.”", "«В гранит оделася Нева»."),
    ("И, чуя вешни дни", "4_white_night", "“When in my room I sit and write.”", "«Когда я в комнате моей пишу, читаю без лампады»."),
    ("И размечтался, как поэт", "6_garret", "“And fell to dreaming like a poet.”", "«И размечтался, как поэт»."),
    ("И внуки нас", "7_dream", "“Go hand in hand like that together.”", "«Рука с рукой дойдём мы оба»."),
    ("По пояс в воду", "8_surge", "“And suddenly, like a maddened beast.”", "«И вдруг, как зверь остервенясь»."),
    ("И дома тонущий народ", "10_balcony", "“Tsars cannot hope to win.”", "«Царям не совладеть»."),
    ("Насмешка неба", "11_lion", "“Hatless, his arms crossed on his breast.”", "«Без шляпы, руки сжав крестом»."),
    ("Чрез волны страшные", "12_ferry", "“Across the terrifying waves.”", "«Чрез волны страшные везёт»."),
    ("Несчастье невских берегов", "13_ruins", "“Here is the willow. Here were gates.”", "«Вот ива. Были здесь вороты»."),
    ("Сидел на бронзовом коне", "14_wanderer", "“All day he roamed on foot, and slept upon the quay.”", "«Весь день бродил пешком, а спал на пристани»."),
    ("Россию поднял на дыбы", "15_idol", "“Where do you gallop, haughty steed?”", "«Куда ты скачешь, гордый конь?»"),
    ("С тяжёлым топотом", "16_chase", "“Behind him speeds the Bronze Horseman.”", "«За ним несётся Всадник Медный»."),
    ("Похоронили ради", "17_island", "“A little island is seen off shore.”", "«Остров малый на взморье виден»."),
]
figs = []
for last, art, cap, cap_ru in FIGURES:
    hits = [s for s in stanzas if s["ru"][-1].startswith(last)]
    assert len(hits) == 1, last
    s = hits[0]
    mine = [x for x in stanzas if x["part"] == s["part"]]
    after = mine.index(s) + 1 + (1 if s["part"] == "I" else 0)      # in part I the preface is paragraph 1
    figs.append({"part": s["part"], "after": after, "art": art, "caption": cap, "caption_ru": cap_ru})

SRC = "Text from ru.wikisource.org, after the Russian Virtual Library (rvb.ru): A. S. Pushkin, Collected Works in 10 volumes (Moscow: GIKhL, 1959–1962), vol. 3."
SRC_RU = "Текст с ru.wikisource.org, по Русской виртуальной библиотеке: А. С. Пушкин, Собрание сочинений в 10 томах (М.: ГИХЛ, 1959—1962), т. 3."
book = {
    "slug": "the-bronze-horseman", "prefix": PREFIX, "lang": "en", "title": "The Bronze Horseman", "author": "Alexander Pushkin", "author_ru": "Александр Пушкин",
    "year": 1833, "title_original": "Медный всадник. Петербургская повесть",
    "publication_note": "a poem, “a Petersburg tale”, written at Boldino in 1833; printed in full, with the censor’s changes, in 1837, after the poet’s death",
    "source_note": SRC, "translated_from": "the Russian original",
    "text_note": "A new English translation from the Russian original, line for line, in unrhymed verse with an iambic movement. The author’s notes are his own.",
    "parts": PARTS, "names": NAMES, "art": {"I": "1_shore", "II": "9_flood", "III": "16_chase"}, "figures": figs, "scenes": scenes,
    "art_alt": {k: v[1] for k, v in REG.items()}, "focus": {k: v[2] for k, v in REG.items()}, "fx": {k: v[3] for k, v in REG.items() if v[3]},
    "glossary": [
        ["Neva", "the river of St Petersburg, flowing into the Gulf of Finland; west winds could drive it back and flood the city."],
        ["Peter", "Peter the Great (1672–1725), who founded the city in 1703."],
        ["Algarotti’s words", "French: “Petersburg is the window through which Russia looks into Europe.”"],
        ["Mars’s Field", "the parade ground of Petersburg."],
        ["Karamzin", "N. M. Karamzin (1766–1826), historian of the Russian state."],
        ["Kolomna", "a modest quarter of Petersburg."],
        ["Petropolis, Triton", "a Greek name for Peter’s city; Triton is a sea god, half man, half fish."],
        ["the late Tsar", "Alexander I, who reigned during the great flood of November 1824."],
        ["Peter’s Square", "Senate Square, where the monument stands."],
        ["Count Khvostov", "a poet whose industrious, old-fashioned verses were a standing joke."],
        ["the Idol", "Falconet’s equestrian statue of Peter the Great, unveiled in 1782."],
        ["Mickiewicz, Ruban", "the great Polish poet; and V. G. Ruban, a Russian poet of the eighteenth century."],
        ["V. N. Berkh", "the author of a history of the Petersburg floods."],
    ],
    "thumb_art": "15_idol", "thumb_position": "82% 50%", "thumb_sub": "A PETERSBURG TALE<br>FULL-CAST AUDIOBOOK", "cover_bg": ["#141c3a", "#2f4468"],
    "summary": "A great flood drowns the city that Peter built, and a poor clerk, Yevgeny, loses everything he hoped for. One night he stands before the bronze statue of the founder and dares to threaten it. Pushkin’s great Petersburg poem.",
    "site_description": "Peter the Great stands on an empty shore and decides that a city shall rise there. A hundred years later the Neva rises against it. Yevgeny, a poor young clerk who dreams of marrying his Parasha, sits out the flood astride a marble lion, with the bronze rider’s back before him; what he finds when the water falls breaks his mind. Pushkin’s “Petersburg tale” of 1833, with his preface and notes, in a new English translation that follows the Russian line for line.",
    "tags": ["Pushkin", "Alexander Pushkin", "The Bronze Horseman", "Saint Petersburg", "Peter the Great", "narrative poem", "audiobook", "full cast audiobook",
             "classic literature", "Russian literature", "poetry", "public domain", "English audiobook"],
    "hashtags": "#Pushkin #audiobook #poetry #russianliterature #publicdomain", "playlist": "PLVuswr3XMg9E",
    "ru": {
        "title": "Медный всадник", "author": "Александр Пушкин", "names": NAMES_RU,
        "note": "Петербургская повесть. С предисловием и примечаниями автора, в издании для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU, "contents": "Содержание", "back": "О тексте",
        "small": "Текст поэмы находится в общественном достоянии. Иллюстрации сделаны для этого издания.",
        "description": "Пётр стоит на пустынном берегу и решает: здесь будет город заложён. Через сто лет Нева восстаёт против этого города. Бедный чиновник Евгений, мечтавший жениться на своей Параше, пережидает наводнение верхом на мраморном льве, а когда вода спадает, теряет рассудок и однажды ночью бросает вызов медному всаднику. «Петербургская повесть» Пушкина 1833 года с предисловием и примечаниями автора.",
        "thumb_sub": "ПЕТЕРБУРГСКАЯ ПОВЕСТЬ<br>АУДИОКНИГА", "hashtags": "#Пушкин #аудиокнига #поэзия #русскаяклассика #МедныйВсадник",
        "tags": ["Пушкин", "Александр Пушкин", "Медный всадник", "Петербург", "Пётр Первый", "поэма", "аудиокнига", "русская классика", "школьная программа"],
    },
}
json.dump(book, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
cyr = lambda s: len(re.findall(r"[А-Яа-яЁё́]+(?:-[А-Яа-яЁё́]+)*", s))
lat = lambda s: len(re.findall(r"[A-Za-z]+(?:[’'-][A-Za-z]+)*", s))
print(f"481 verse lines ({len(flat)} printed lines, {n_stepped} stepped), {len(stanzas)} stanzas; poem words RU {sum(cyr(s['ru'][i]) for s, i in flat)}, "
      f"EN {sum(lat(s['en'][i]) for s, i in flat)}; {len(rows)} rows; chars RU {sum(len(r['text']) for r in rows_ru)} EN {sum(len(r['text']) for r in rows)}; "
      f"{len(REG)} pictures, {len(scenes)} scenes; longest EN line {max(len(s['en'][i]) for s, i in flat)}")
