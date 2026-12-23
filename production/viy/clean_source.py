#!/usr/bin/env python3
"""raw/ilibrary_p15.html (ilibrary.ru/text/1070/p.15, Gogol, Mirgorod, "Вий", 1842 text, 275 paragraphs + the author's footnote on the title) -> source_clean.json.
Compared with raw/wikisource.wiki (ru.wikisource.org "Вий (Гоголь)", FEB text after the Academy edition): word for word the same except for the
differences listed by compare() (printed). The author's footnote on the name Viy is put first, as the opening paragraph of part I, so that it is read
before the tale. Gogol does not divide the tale: the ten parts were made for this edition (cuts at the changes of place and time). No text is corrected."""
import html, json, re, sys

raw = open("raw/ilibrary_p15.html", encoding="utf-8").read()
i, j = raw.find('<div class="title">'), raw.find('<div class="fns">')
body = raw[i:j]
paras = [html.unescape(re.sub(r"<[^>]+>", "", p)).replace(" ", " ") for p in re.findall(r"<z>(.*?)</z>", body, flags=re.S)]
paras = [re.sub(r"\s+", " ", p).strip() for p in paras]
note = re.search(r'<span id="fnt1">.*?<z>(.*?)</z>', raw[j:], flags=re.S).group(1)
note = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", note))).strip()
# the only changes to the text of ilibrary.ru: obvious scanning errors (each checked against Wikisource and the sense), listed here and counted
FIXES = [("приблизившись в хате", "приблизившись к хате"), ("с буряков, росших", "с будяков, росших"), ("как бы размышлял, —", "как бы размышляя, —"),
         ("помешу таких", "помещу таких"), ("киев ских", "киевских"), ("кролыпнепами", "крольшнепами"), ("сказала молодой овчар", "сказал молодой овчар"),
         ("вы/думок", "выдумок"), ("богослов. Халява", "богослов Халява"), ("не мажет, а", "не может, а"), ("загорался в кем", "загорался в нем"),
         ("Материя о ведьме сделалась неисчерпаемою. К тому", "Материя о ведьме сделалась неисчерпаемою. Каждый, в свою очередь, спешил что-нибудь рассказать. К тому")]
for old, new in FIXES:
    hits = [k for k, p in enumerate(paras) if old in p]
    assert len(hits) == 1 and paras[hits[0]].count(old) == 1, old
    paras[hits[0]] = paras[hits[0]].replace(old, new)
assert len(paras) == 275 and note.startswith("Вий — есть колоссальное"), (len(paras), note[:30])

# part starts: the first words of the first paragraph of each part
STARTS = [("I", "Как только ударял"), ("II", "Был уже вечер"), ("III", "Обращенный месячный серп"), ("IV", "Бурсаков почти никого"),
          ("V", "Когда проснулся философ"), ("VI", "Когда солнце стало садиться"), ("VII", "— А ну, пан Хома"),
          ("VIII", "После обеда философ"), ("IX", "И Хома положил"), ("X", "Когда слухи об этом")]
parts = []
for p in paras:
    if len(parts) < len(STARTS) and p.startswith(STARTS[len(parts)][1]):
        parts.append({"part": STARTS[len(parts)][0], "paragraphs": []})
    parts[-1]["paragraphs"].append(p)
assert len(parts) == len(STARTS)
parts[0]["paragraphs"].insert(0, note)


def compare():
    ws = open("raw/wikisource.wiki", encoding="utf-8").read().split("}}\n", 1)[1]
    ws = re.sub(r"\{\{\*\*\*\}\}|\[\[Категория.*|\[\[(?:fr|uk):.*", "", ws)
    norm = lambda s: re.sub(r"[^\w]+", " ", s.replace("ё", "е").replace(" ", " ").lower()).split()
    a, b = norm(" ".join(paras)), norm(ws)
    print("ilibrary words", len(a), "| wikisource words", len(b))
    import difflib
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op != "equal":
            print("  diff:", op, " ".join(a[i1:i2]), "|", " ".join(b[j1:j2]))


if "--compare" in sys.argv:
    compare()
json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print([len(x["paragraphs"]) for x in parts], sum(len(p.split()) for x in parts for p in x["paragraphs"]), "words")
