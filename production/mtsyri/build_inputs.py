#!/usr/bin/env python3
"""From raw/ilibrary_text.txt (the Russian text, taken from ilibrary.ru/text/991 by raw/extract.py) and translation_lines.txt (our English,
line for line) writes source_clean.json, translation_en.json, both voice scripts, both Gemini voice files and book.json.  Run in this folder."""
import json, re
from make_art_mtsyri import REG

PREFIX = "Mtsyri"
EM = " "
# The only change to the source: a full stop that breaks one sentence in two (ru.wikisource has no stop there). (section, wrong, right)
FIXES = [(26, "Отер внимательной рукой.", "Отер внимательной рукой")]
EPIGRAPH = {"ru": "Вкушая, вкусих мало меда, и се аз умираю.\n1-я Книга Царств",
            "en": "Tasting, I tasted but a little honey, and behold, I die.\nThe First Book of Kings (1 Samuel in English Bibles)"}
PARTS = [str(i) for i in range(1, 27)]


def read(path):
    """{section: [(kind, [lines])]}: kind "v" is a stanza, "d" a divider."""
    out, sec, cur = {}, None, []
    for line in open(path, encoding="utf-8").read().split("\n") + [""]:
        if line.startswith("## ") or not line.strip() or line in ("---", "*"):
            if cur:
                out[sec].append(("v", cur))
                cur = []
            if line.startswith("## "):
                sec = line[3:]
                out[sec] = []
            elif line in ("---", "*"):
                out[sec].append(("d", ["———" if line == "---" else "*"]))
        else:
            cur.append(line)
    return out


ru, en = read("raw/ilibrary_text.txt"), read("translation_lines.txt")
assert list(ru) == list(en) == PARTS
for sec, bad, good in FIXES:
    st = next(l for k, l in ru[str(sec)] if bad in l)
    st[st.index(bad)] = good
S = {}          # section -> {"ru": [stanzas], "en": [stanzas], "rule": {stanza index: divider before it}, "lines": {"ru": [...], "en": [...]}}
for p in PARTS:
    a, b = [l for k, l in ru[p] if k == "v"], [l for k, l in en[p] if k == "v"]
    assert [len(x) for x in a] == [len(x) for x in b], (p, [len(x) for x in a], [len(x) for x in b])
    rule, i, mark = {}, 0, None
    for k, l in ru[p]:
        if k == "d":
            mark = l[0]
        else:
            if mark:
                rule[i], mark = mark, None
            i += 1
    # indents as printed: the second half of a split line, and the short lines of the fish's song
    ind = [[EM * (len(l) - len(l.lstrip("@>"))) if l.startswith(">") else EM * 8 if l.startswith("@@@@") else "" for l in st] for st in a]
    ind = [[EM * 2 if x == EM else x for x in st] for st in ind]
    a = [[l.lstrip("@>") for l in st] for st in a]
    S[p] = {"ru": a, "en": b, "ind": ind, "rule": rule,
            "lines": {"ru": [l for st in a for l in st], "en": [l for st in b for l in st]}, "starts": [sum(len(x) for x in a[:i]) for i in range(len(a))]}
N = sum(len(S[p]["lines"]["ru"]) for p in PARTS)
assert N == 749, N       # 748 verse lines; one of them is printed in two steps (section 23)

NAMES = dict(zip(PARTS, [
    "The Ruined Monastery", "The Captive Child", "The Confession", "The Orphan", "The Thirst for Life", "The Mountains", "My Father’s House",
    "The Storm", "The Flight", "Above the Abyss", "The Garden of God", "The Song by the Stream", "The Georgian Girl", "The Moonlit Night",
    "The Forest", "The Leopard", "The Combat", "The Victory", "The Marks of the Claws", "The Bell", "The Prison Flower", "The Noon Heat",
    "The Golden Fish", "Found", "Farewell", "The Last Wish"]))
NAMES_RU = dict(zip(PARTS, [
    "Забытый монастырь", "Пленный мальчик", "Исповедь", "Сирота", "Жажда жизни", "Горы", "Отцовский дом", "Гроза", "Побег", "Над бездной",
    "Божий сад", "Песня у потока", "Грузинка", "Лунная ночь", "Лес", "Барс", "Схватка", "Победа", "Следы когтей", "Колокол", "Темничный цветок",
    "Полдневный зной", "Золотая рыбка", "Найден", "Прощание", "Последняя просьба"]))


def paragraphs(lang):
    out = {}
    for p in PARTS:
        s, ps = S[p], ["§ " + EPIGRAPH[lang]] if p == "1" else []
        for i, st in enumerate(s[lang]):
            if i in s["rule"]:
                ps.append("§ " + s["rule"][i])
            ps.append("\n".join(ind + l for ind, l in zip(s["ind"][i], st)))
        out[p] = ps
    return out


T_RU, T_EN = paragraphs("ru"), paragraphs("en")
json.dump([{"part": p, "paragraphs": T_RU[p], "other_blocks": []} for p in PARTS], open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(T_EN, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def line_no(p, first):
    """0-based index, within section p, of the line that begins with these Russian words."""
    hits = [i for i, l in enumerate(S[p]["lines"]["ru"]) if l.startswith(first)]
    assert len(hits) == 1, (p, first, hits)
    return hits[0]


# ---- scenes: (section, first words of the first line, picture)
SCENES = [("1", "Немного лет", "1_confluence"), ("2", "Однажды русский", "2_captive"), ("2", "Он страшно бледен", "3_confession"), ("5", "Меня могила", "4_tower"),
          ("6", "Ты хочешь знать", "5_mountains"), ("7", "И вспомнил я отцовский", "6_aul"), ("8", "Ты хочешь знать", "7_storm"), ("10", "Внизу глубоко", "8_garden"),
          ("12", "Тогда к потоку", "9_stream"), ("14", "Трудами ночи", "10_sakli"), ("15", "Напрасно в бешенстве", "11_forest"), ("16", "Озарена его", "12_leopard"),
          ("17", "Я ждал.", "13_fight"), ("18", "Но враг мой", "14_victory"), ("20", "Я вышел из лесу", "15_bell"), ("21", "Да, заслужил", "16_flower"),
          ("22", "И как его", "17_noon"), ("23", "Я умирал.", "18_fish"), ("24", "Так я найден", "19_farewell"), ("26", "Когда я стану", "20_acacias")]
CUTS = {(p, line_no(p, w)) for p, w, _ in SCENES}

# ---- speakers: the author tells sections 1-2, Mtsyri sections 3-26, and in section 23 the fish sings
SONG_FROM, SONG_TO = line_no("23", "Он говорил:"), line_no("23", "Люблю как жизнь мою")
LEAD = {"ru": "Он говорил:", "en": "Her voice kept saying:"}      # the first line of the song opens with Mtsyri's own words
OPEN = {"ru": "«", "en": "‘"}


def script(lang, intro):
    rows, ids = [], {}

    def add(part, par, speaker, text):
        rows.append({"id": len(rows) + 1, "part": part, "paragraph": par, "speaker": speaker, "text": text})
    add("1", 0, "NARRATOR", intro)
    add("1", 0, "NARRATOR", EPIGRAPH[lang])
    for p in PARTS:
        lines = S[p]["lines"][lang]
        cuts = sorted(set(S[p]["starts"]) | {i for q, i in CUTS if q == p}) + [len(lines)]
        for par, (a, e) in enumerate(zip(cuts, cuts[1:]), 1):
            ids[(p, a)] = len(rows) + 1
            pieces = []
            for i in range(a, e):
                who = "NARRATOR" if p in ("1", "2") else "FISH" if p == "23" and SONG_FROM <= i <= SONG_TO else "MTSYRI"
                text = lines[i]
                if p == "23" and i == SONG_FROM:
                    assert text.startswith(LEAD[lang] + " " + OPEN[lang]), text
                    pieces.append(("MTSYRI", LEAD[lang]))
                    text = text[len(LEAD[lang]) + 1:]
                pieces.append((who, text))
            i = 0
            while i < len(pieces):
                j = i
                while j < len(pieces) and pieces[j][0] == pieces[i][0]:
                    j += 1
                add(p, par, pieces[i][0], "\n".join(t for _, t in pieces[i:j]))
                i = j
    return rows, ids


rows, ids = script("en", "Mtsyri. A poem by Mikhail Lermontov.")
rows_ru, _ = script("ru", "Михаил Юрьевич Лермонтов. Мцыри.")
assert [(r["id"], r["part"], r["paragraph"], r["speaker"]) for r in rows] == [(r["id"], r["part"], r["paragraph"], r["speaker"]) for r in rows_ru]
for lang, rr in (("ru", rows_ru), ("en", rows)):       # the scripts hold every line of the text, in order, unchanged
    assert " ".join(" ".join(r["text"] for r in rr[2:]).split()) == " ".join(" ".join(S[p]["lines"][lang][i] for p in PARTS for i in range(len(S[p]["lines"][lang]))).split())
json.dump(rows, open(f"{PREFIX}_voice_script.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(rows_ru, open(f"{PREFIX}_voice_script_ru.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
with open(f"{PREFIX}_voice_script.md", "w", encoding="utf-8") as f:
    cur = None
    for r in rows:
        if r["part"] != cur:
            cur = r["part"]
            f.write(f"\n## {cur} · {NAMES[cur]}\n\n")
        f.write(f"**{r['speaker']}**: {r['text']}\n\n")

VOICES = {"NARRATOR": "Charon", "MTSYRI": "Enceladus", "FISH": "Leda"}
assert {r["speaker"] for r in rows} == set(VOICES)
for path in ("voices_gemini_en.json", "voices_gemini.json"):
    json.dump({k: {"voice": v, "style": ""} for k, v in VOICES.items()}, open(path, "w"), indent=1)

# ---- PDF pictures: (section, after its n-th stanza, picture, caption, caption_ru)
FIGURES = [
    ("2", 1, "2_captive", "“He brought with him a captive child.”", "«Ребенка пленного он вез»."),
    ("3", 1, "3_confession", "“You came to listen here to me.”", "«Ты слушать исповедь мою сюда пришел»."),
    ("6", 1, "5_mountains", "“The hoary, the unshaken Caucasus.”", "«Седой незыблемый Кавказ»."),
    ("8", 1, "7_storm", "“I would have gladly clasped the tempest!”", "«Обняться с бурей был бы рад!»"),
    ("11", 1, "8_garden", "“Around me bloomed the garden of God.”", "«Кругом меня цвел божий сад»."),
    ("13", 1, "9_stream", "“Her pitcher held above her head.”", "«Держа кувшин над головой»."),
    ("16", 1, "12_leopard", "“The mighty leopard.”", "«Могучий барс»."),
    ("17", 1, "13_fight", "“The fight boiled up.”", "«Бой закипел»."),
    ("20", 1, "15_bell", "“All suddenly a far bell’s stroke.”", "«Вдруг дальний колокола звон»."),
    ("23", 1, "18_fish", "“And flocks of little speckled fish.”", "«И рыбок пестрые стада»."),
    ("26", 1, "20_acacias", "“Two bushes of the white acacia.”", "«Акаций белых два куста»."),
]
for p, n, art, cap, cap_ru in FIGURES:       # every caption is a quotation from the text
    for lang, c in (("ru", cap_ru), ("en", cap)):
        flat = " ".join(" ".join(S[p]["lines"][lang]).split()).lower()
        assert c.strip("«»“”.!").rstrip("!").lower() in flat, (p, c)
figs = [{"part": p, "after": n, "art": art, "caption": cap, "caption_ru": cap_ru} for p, n, art, cap, cap_ru in FIGURES]

NOTE = "Mtsyri: in Georgian the word means “a monk who does not serve”, something like a novice. (Lermontov’s own note.)"
NOTE_RU = "Мцыри — на грузинском языке значит «неслужащий монах», нечто вроде «послушника». (Прим. М. Ю. Лермонтова.)"
SRC_RU = "Текст поэмы по ilibrary.ru (Интернет-библиотека Алексея Комарова), сверен с ru.wikisource.org."
book = {
    "slug": "mtsyri", "prefix": PREFIX, "lang": "en", "title": "Mtsyri", "author": "Mikhail Lermontov", "author_ru": "Михаил Лермонтов", "year": 1840,
    "title_original": "Мцыри", "publication_note": "a poem in verse, written in 1839 and first published in 1840",
    "source_note": "Russian text from ilibrary.ru (Alexei Komarov’s Internet Library), collated with ru.wikisource.org.",
    "translated_from": "the Russian original",
    "note": NOTE,
    "text_note": "A new English translation from the Russian original, line for line, mostly unrhymed, in iambic measure. The names of the parts were made for this edition.",
    "parts": PARTS, "names": NAMES, "art": {"1": "1_confluence"}, "figures": figs,
    "scenes": [{"id": ids[(p, line_no(p, w))], "art": a} for p, w, a in SCENES],
    "art_alt": {k: v[1] for k, v in REG.items()}, "focus": {k: v[2] for k, v in REG.items()}, "fx": {k: v[3] for k, v in REG.items() if v[3]},
    "glossary": [
        ["Mtsyri", "Georgian for a monk who does not yet serve; a novice."],
        ["Aragva and Kura", "two rivers of Georgia that meet at Mtskheta, the old capital."],
        ["Georgia", "in 1801 the Georgian kingdom was joined to the Russian Empire; the last lines of section 1 speak of this."],
        ["Tiflis", "the old name of Tbilisi."],
        ["chamois", "a small, shy goat-antelope of the mountains."],
        ["Caucasus", "the great mountain range between the Black and Caspian seas."],
        ["mountain village", "in the original an aul, a village of the Caucasian highlanders."],
        ["mountain huts", "saklyas, the flat-roofed stone houses of the Caucasus."],
        ["veil", "the chadra, a long covering worn by women."],
        ["leopard", "the bars of the original, the leopard of the Caucasus."],
        ["Evil Spirit", "the fallen angel, cast down from heaven."],
        ["corncrake", "a field bird with a harsh, repeated call."],
    ],
    "thumb_art": "13_fight", "thumb_position": "50% 50%", "thumb_sub": "A POEM OF THE CAUCASUS<br>FULL-CAST AUDIOBOOK", "cover_bg": ["#141c40", "#223628"],
    "summary": "A boy of the mountains, carried off as a captive and raised in a Georgian monastery, runs away on a night of storm. For three days he is free. Dying, he tells an old monk what he saw: the garden of God, a girl at the stream, the fight with a leopard. Lermontov’s poem of 1840.",
    "site_description": "A captive child from the mountains grows up in a Georgian monastery. On the eve of taking his vows he vanishes into a night of thunderstorm, and three days later he is found in the steppe, close to death. His confession is the poem: three days of freedom, the longing for a home he barely remembers, a girl with a pitcher at the stream, a fight with a leopard, and the bell that tells him he has come back to his prison. Lermontov’s poem of 1840 in a new English translation that follows the Russian line for line.",
    "tags": ["Lermontov", "Mikhail Lermontov", "Mtsyri", "The Novice", "narrative poem", "Caucasus", "Romantic poetry", "audiobook", "full cast audiobook",
             "classic literature", "Russian literature", "public domain", "English audiobook"],
    "hashtags": "#Lermontov #Mtsyri #audiobook #poetry #russianliterature", "playlist": "PLVuswr3XMg9E",
    "ru": {
        "title": "Мцыри", "author": "Михаил Лермонтов", "names": NAMES_RU, "note": NOTE_RU, "source_note": SRC_RU, "contents": "Содержание", "back": "О тексте",
        "small": "Текст поэмы находится в общественном достоянии. Названия частей и иллюстрации сделаны для этого издания.",
        "description": "Мальчика-горца, взятого в плен, вырастили в грузинском монастыре. Перед самым постригом он бежит в грозовую ночь, а через три дня его находят в степи без чувств. Умирая, он рассказывает старому монаху, что видел на воле: божий сад, грузинку у потока, бой с барсом — и как колокол вернул его в тюрьму. Поэма Лермонтова о свободе и тоске по родине.",
        "thumb_sub": "ПОЭМА О СВОБОДЕ<br>АУДИОКНИГА", "hashtags": "#Лермонтов #Мцыри #аудиокнига #поэзия #русскаяклассика",
        "tags": ["Лермонтов", "Михаил Лермонтов", "Мцыри", "поэма", "Кавказ", "аудиокнига", "русская классика", "школьная программа"],
    },
}
json.dump(book, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
cyr = lambda s: len(re.findall(r"[А-Яа-яЁё]+(?:-[А-Яа-яЁё]+)*", s))
lat = lambda s: len(re.findall(r"[A-Za-zè]+(?:[’'-][A-Za-zè]+)*", s))
print(f"{N} printed lines; words RU {sum(cyr(l) for p in PARTS for l in S[p]['lines']['ru'])}, EN {sum(lat(l) for p in PARTS for l in S[p]['lines']['en'])}; "
      f"{len(rows)} rows; {len(REG)} pictures, {len(SCENES)} scenes; chars EN {sum(len(r['text']) for r in rows)}, RU {sum(len(r['text']) for r in rows_ru)}")
at = [sum(len(r["text"]) for r in rows_ru if r["id"] < s["id"]) / 14 / 60 for s in book["scenes"]]
print("scene starts (RU, minutes, about):", [round(x, 1) for x in at])
