#!/usr/bin/env python3
"""Fet, Selected Poems. raw/wikisource.json (the wikitext of 20 pages of ru.wikisource.org, as fetched) + translation_lines.txt (our English, line for line)
-> source_clean.json, translation_en.json, both voice scripts, voices_gemini.json. Each poem is a part. The Russian lines are taken from the pages as they
stand: only the wiki markup is removed (line numbers {{№|5}}, {{indent|n|…}} becomes n em spaces, &nbsp; becomes a no-break space). Run in this folder."""
import json, re

# (key in translation_lines.txt, page, Russian name of the part, date as the page gives it, a spoken title of its own (RU, EN) or None)
POEMS = [
    ("bereza", "Печальная берёза", "Печальная берёза", "1842", None),
    ("kot", "Кот поёт, глаза прищуря", "«Кот поёт, глаза прищуря…»", "1842", None),
    ("kartina", "Чудная картина", "«Чудная картина…»", "1842", None),
    ("zare", "На заре ты её не буди", "«На заре ты её не буди…»", "1842", None),
    ("oblako", "Облаком волнистым", "«Облаком волнистым…»", "1843", None),
    ("privet", "Я пришёл к тебе с приветом", "«Я пришёл к тебе с приветом…»", "1843", None),
    ("shepot", "Шёпот, робкое дыханье", "«Шёпот, робкое дыханье…»", "<1850>", None),
    ("lastochki", "Ласточки пропали", "«Ласточки пропали…»", "1854", None),
    ("vecher", "Вечер", "Вечер", "1855", ("Вечер.", "Evening.")),
    ("dozhd", "Весенний дождь", "Весенний дождь", "1857", ("Весенний дождь.", "Spring Rain.")),
    ("mai", "Ещё майская ночь", "Ещё майская ночь", "<1857>", ("Ещё майская ночь.", "May Night, Once More.")),
    ("rozh", "Зреет рожь над жаркой нивой", "«Зреет рожь над жаркой нивой…»", "Конец 1850-х гг.", None),
    ("siyala", "Сияла ночь. Луной был полон сад. Лежали", "«Сияла ночь. Луной был полон сад…»", "2 августа 1877", None),
    ("utro", "Это утро, радость эта", "«Это утро, радость эта…»", "1881?", None),
    ("uchis", "Учись у них — у дуба, у берёзы", "«Учись у них — у дуба, у берёзы…»", "31 декабря 1883", None),
    ("skazhu", "Я тебе ничего не скажу", "«Я тебе ничего не скажу…»", "2 сентября 1885", None),
    ("roza", "Осенняя роза", "Осенняя роза", "18 сентября 1886", ("Осенняя роза.", "The Autumn Rose.")),
    ("tolchok", "Одним толчком согнать ладью живую", "«Одним толчком согнать ладью живую…»", "28 октября 1887\nМосква", None),
    ("mama", "Мама! глянь-ка из окошка", "«Мама! глянь-ка из окошка…»", "9 декабря 1887", None),
    ("el", "Ель рукавом мне тропинку завесила", "«Ель рукавом мне тропинку завесила…»", "4 ноября 1891", None),
]
DATE_EN = {"Конец 1850-х гг.": "Late 1850s", "2 августа 1877": "2 August 1877", "31 декабря 1883": "31 December 1883", "2 сентября 1885": "2 September 1885",
           "18 сентября 1886": "18 September 1886", "28 октября 1887\nМосква": "28 October 1887\nMoscow", "9 декабря 1887": "9 December 1887", "4 ноября 1891": "4 November 1891"}
ROMAN = "I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI XVII XVIII XIX XX".split()
EM = "\u2003"


def ru_stanzas(text):
    text = text.split("<!--")[0]
    m = re.search(r"<poem>\n?(.*?)</poem>", text, re.S)
    if m:
        body = m.group(1).split("\n''28 октября")[0]
    else:                                   # {{poemx|title|body|date}}
        body = re.search(r"\{\{poemx\|[^|\n]*\|\n?(.*?)\n\|[^|\n]*\}\}", text, re.S).group(1)
    body = re.sub(r"\{\{№\|\d+\}\}", "", body)
    body = re.sub(r"\{\{indent\|(\d+)\|(.*?)\}\}", lambda m: EM * int(m.group(1)) + m.group(2), body)
    body = body.replace("&nbsp;", "\u00a0")
    assert not re.search(r"\{\{|\[\[|<|''", body), body
    return [[l.rstrip() for l in s.split("\n")] for s in re.split(r"\n[ \t]*\n", body.strip("\n "))]


def en_poems():
    out = {}
    for chunk in open("translation_lines.txt", encoding="utf-8").read().split("## ")[1:]:
        head, body = chunk.split("\n", 1)
        key, name = head.split(" | ")
        out[key] = (name, [s.split("\n") for s in body.strip("\n").split("\n\n")])
    return out


raw = json.load(open("raw/wikisource.json", encoding="utf-8"))
EN = en_poems()
assert list(EN) == [p[0] for p in POEMS] and len(raw) == len(POEMS)
NAMES, NAMES_RU, T_RU, T_EN, rows, rrows, FIRST = {}, {}, {}, {}, [], [], {}


def add(lst, part, par, text):
    lst.append({"id": len(lst) + 1, "part": part, "paragraph": par, "speaker": "NARRATOR", "text": text})


for i, (key, page, name_ru, date, title) in enumerate(POEMS):
    part = ROMAN[i]
    ru = ru_stanzas(raw[page + " (Фет)"]["text"])
    name_en, en = EN[key]
    assert [len(s) for s in ru] == [len(s) for s in en], (key, [len(s) for s in ru], [len(s) for s in en])
    NAMES[part], NAMES_RU[part] = name_en, name_ru
    T_RU[part] = ["\n".join(s) for s in ru]
    T_EN[part] = ["\n".join(EM * (len(r) - len(r.lstrip(EM))) + e for r, e in zip(rs, es)) for rs, es in zip(ru, en)]
    T_RU[part].append("§ " + date)
    T_EN[part].append("§ " + DATE_EN.get(date, date))
    FIRST[part] = len(rows) + 1
    par = 0
    if i == 0:
        add(rows, part, 0, "Selected Poems, by Afanasy Fet."); add(rrows, part, 0, "Афанасий Фет. Избранные стихи.")
    if title:
        add(rows, part, 1, title[1]); add(rrows, part, 1, title[0])
    for k, (rs, es) in enumerate(zip(ru, en)):
        add(rows, part, k + 2, "\n".join(es))
        add(rrows, part, k + 2, "\n".join(l.lstrip(EM) for l in rs))


def dump(o, f):
    json.dump(o, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


dump([{"part": p, "paragraphs": T_RU[p], "other_blocks": []} for p in T_RU], "source_clean.json")
dump(T_EN, "translation_en.json")
dump(rows, "Fet_Poems_voice_script.json"); dump(rrows, "Fet_Poems_voice_script_ru.json")
dump({"NARRATOR": {"voice": "Charon", "style": ""}}, "voices_gemini.json")
dump({"NARRATOR": {"voice": "bm_george", "speed": 0.92, "lang": "en-gb"}}, "voices_kokoro.json")
with open("Fet_Poems_voice_script.md", "w", encoding="utf-8") as f:
    cur = None
    for r in rows:
        if r["part"] != cur:
            cur = r["part"]; f.write(f"\n## {cur} · {NAMES[cur]}\n\n")
        f.write(f"**{r['speaker']}**: {r['text']}\n\n")
if __name__ == "__main__":
    w = lambda rr: sum(len(r["text"].split()) for r in rr)
    print(len(POEMS), "poems;", sum(len(t.split("\n")) for p in T_RU for t in T_RU[p] if not t.startswith("§")), "lines; EN", w(rows), "words,", len(rows), "rows; RU", w(rrows), "words,", len(rrows), "rows")
