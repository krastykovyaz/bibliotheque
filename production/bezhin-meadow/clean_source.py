#!/usr/bin/env python3
"""raw/ws.html (ru.wikisource.org, "Бежин луг (Тургенев)", the copy of the Sovremennik text of 1851, from A Sportsman's Sketches) -> source_clean.json.
Compared word for word with raw/az_sketches.html (az.lib.ru, "Записки охотника", Бежин луг) and raw/rvb.html (rvb.ru, text of the Complete Works vol. 3, 1979).
Wikisource and az.lib.ru agree word for word (az has three scanning slips of its own: "погрузится а лиловый", "по моему липу" and a displaced phrase in the last
section; the rvb copy has the modernised spelling and Turgenev's own footnotes, which go to the glossary). Obvious errors shared by the Wikisource copy are mended (FIXES),
each restores the word the other copies show. Paragraph breaks: Wikisource joins four pairs of paragraphs that az.lib.ru and rvb.ru print separately; they are split (SPLITS).
Turgenev's footnotes (рольня, лисовщики, дворец, форма, казюли, предвиденье, Тришка, сугибель, бучило) are not part of the running text: see the glossary in book.json.
The story is not divided by the author; the five parts are made for this edition (the first paragraph of each is listed in STARTS)."""
import html, json, re, sys

STARTS = [("I", "Был прекрасный июльский"), ("II", "Я ошибся, приняв"), ("III", "Сперва они покалякали"), ("IV", "— А слыхали вы, ребятки"), ("V", "Странный, резкий")]
FIXES = [("на тог угол", "на тот угол"),
         ("Странно»! Теперь", "Странно! Теперь"),
         ("Всех мальчиков был пять", "Всех мальчиков было пять"),
         ("свою же дверную собаку", "свою же дворную собаку"),
         ("вон Хочется, вон", "вон хочется, вон"),
         ("уродил он руку", "уронил он руку")]
SPLITS = ["Ваня опять забился под рогожку.", "Настало опять молчание.", "— А вот Павлуша идет, — молвил Федя.", "Павел прислушался."]

t = open("raw/ws.html", encoding="utf-8").read()
i = t.find('<div class="text">'); j = t.find('<div class="mw-heading mw-heading2"><h2 id="Примечания"')
body = re.sub(r'<sup[^>]*class="reference".*?</sup>', "", t[i:j], flags=re.S)
paras = []
for m in re.finditer(r"<p[^>]*>(.*?)</p>", body, flags=re.S):
    x = html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).replace("\xa0", " ")
    x = re.sub(r"\s+", " ", x).strip()
    if x:
        paras.append(x)
assert len(paras) == 159
text = "\n".join(paras)
for a, b in FIXES:
    assert text.count(a) == 1, a
    text = text.replace(a, b)
text = text.replace("\n", "\x00")
for s in SPLITS:       # the piece starts a paragraph of its own
    if s.startswith("—"):
        a = " " + s; assert text.count(a) == 1, s; text = text.replace(a, "\x00" + s)
    else:
        a = ". " + s; assert text.count(a) == 1, s; text = text.replace(a, ".\x00" + s)
paras = text.split("\x00")
assert len(paras) == 163
parts = []
for p in paras:
    if len(parts) < len(STARTS) and p.startswith(STARTS[len(parts)][1]):
        parts.append({"part": STARTS[len(parts)][0], "paragraphs": []})
    parts[-1]["paragraphs"].append(p)
assert len(parts) == len(STARTS)
json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print([len(x["paragraphs"]) for x in parts], sum(len(p.split()) for p in paras), "words")
