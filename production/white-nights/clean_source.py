#!/usr/bin/env python3
"""raw/wikisource.wiki (ru.wikisource.org, «Белые ночи (Достоевский)», action=raw) -> source_clean.json.
Compared sign for sign with raw/az_lib_ru.html (az.lib.ru/d/dostoewskij_f_m/text_0230.shtml, cp1251): see the list printed below.
The text keeps the spelling of the source (no «ё», «еще», «никогда не...»); wiki markup, the header template and the categories are dropped.
Parts = the six headings of the text: Ночь первая, Ночь вторая, История Настеньки (the second half of the second night), Ночь третья, Ночь четвёртая, Утро.
The epigraph (Turgenev's lines) opens part I as a «§ » line, which the build files read as a heading line.
Corrections (obvious scan or typing errors): the list FIXES below (printed when applied)."""
import difflib, html, json, re

FIXES = [("наперед поговорю мы познакомимся", "наперед поговорю, мы познакомимся"),     # comma lost (az.lib.ru has it)
         ("Я это внучка, тебе", "Я это, внучка, тебе"),                                   # comma lost (az.lib.ru has it)
         ("тогда еще, В тот вечер", "тогда еще, в тот вечер"),                           # stray capital
         ("вы виноваты.. вы во всем", "вы виноваты, вы во всем"),                         # a comma scanned as a full stop
         ("теперь я счастлив я…", "теперь я счастлив, я…"),                               # comma lost (az.lib.ru has it)
         ("e i suoi amanti, [1] домик", "e i suoi amanti, домик"),                       # the footnote mark [1] of the wiki (the editors' gloss is not part of the text)
         ("чтоб не залепили как-нибудь", "чтоб не залечили как-нибудь"),
         ("— спрашивает бабушка\n", "— спрашивает бабушка.\n"), ("билет пропадает же даром\n", "билет пропадает же даром.\n"),     # full stops lost at the end of a paragraph (az.lib.ru has them)
         ("никогда не была\n", "никогда не была.\n"), ("бредила о «Севильском цирюльнике»\n", "бредила о «Севильском цирюльнике».\n"),
         ("скрылась из глаз моих\n", "скрылась из глаз моих.\n"),
         ('говорит: "Сходи, Настенька, ко мне в спальню, принеси счеты. Я тотчас', 'говорит: «Сходи, Настенька, ко мне в спальню, принеси счеты». Я тотчас'),   # quote marks
         ('\n"Бог видит, что бы я теперь', '\n«Бог видит, что бы я теперь'),
         ("рассердиться!..»\"\n", "рассердиться!..»\n"),
         ("спохватившись.- А вот что", "спохватившись. — А вот что"), ("взглянув на меня.- Вы меня простите", "взглянув на меня. — Вы меня простите"),   # a dash scanned as «.-»
         ("слушайте … Но позвольте", "слушайте… Но позвольте"), ("его еще нет …", "его еще нет…"), ("чувствую … О, дай", "чувствую… О, дай"), ("рознь и…Ах", "рознь и… Ах"), ("на нее…Она", "на нее… Она"),   # spaces round «…»
         ("как ласкалась во мне", "как ласкалась ко мне"), ("если б он были вы", "если б он был вы"), ("Там, у -ского моста", "Там, у —ского моста")]   # misprints / the dash of the elided name                  # misprint: «залечили» (az.lib.ru; the sense: «лечиться у архитектора»)
raw = open("raw/wikisource.wiki", encoding="utf-8").read()
epi = ["...Иль был он создан для того,", "Чтобы побыть хотя мгновенье", "В соседстве сердца твоего?.."]
assert all(l in raw for l in epi)
body = raw.split("== Ночь первая ==", 1)[1].split("[[Категория:")[0]
body = body.replace("&nbsp;", " ").replace("''", "")
for w, r in FIXES:
    assert body.count(w) == 1, w
    body = body.replace(w, r)
assert not re.search(r"\{\{|\}\}|<|&\w+;|\[\[", body), re.findall(r".{20}(?:\{\{|\}\}|<|&\w+;|\[\[).{20}", body)
ROM = ["I", "II", "III", "IV", "V", "VI"]
TITLES = ["Ночь первая", "Ночь вторая", "История Настеньки", "Ночь третья", "Ночь четвёртая", "Утро"]
chunks = re.split(r"\n== (.*?) ==\n", "\n== Ночь первая ==\n" + body)
assert [c.strip() for c in chunks[1::2]] == TITLES, chunks[1::2]
parts = []
for r, t, txt in zip(ROM, TITLES, chunks[2::2]):
    paras = [re.sub(r"\s+", " ", p).strip() for p in txt.split("\n")]
    paras = [p for p in paras if p]
    parts.append({"part": r, "title": t, "paragraphs": paras})
parts[0]["paragraphs"].insert(0, "§ " + " ".join(epi) + " — Ив. Тургенев")

def tok(s):
    s = s.replace("ё", "е").replace("Ё", "Е").replace("§ ", "")
    s = re.sub(r"[—–]|--", " - ", s).replace("«", '"').replace("»", '"').replace("„", '"').replace("“", '"').replace("…", "...")
    return re.findall(r"[^\W_]+|[^\w\s]", s)

d = open("raw/az_lib_ru.html", "rb").read().decode("cp1251", errors="replace")
i0 = d.index("Ночь первая</b>")
d = d[i0:d.index("Комментарии:", i0)]
d = html.unescape(re.sub(r"<[^>]*>", " ", d))
a = tok(d)
w = tok(" ".join(p for x in parts for p in x["paragraphs"]))
n = 0
for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, w, a, autojunk=False).get_opcodes():
    if op != "equal":
        n += 1
        print("differs from az.lib.ru:", op, "| wiki:", " ".join(w[max(0, i1 - 4):i2 + 4]), "| az:", " ".join(a[max(0, j1 - 4):j2 + 4]))
print(n, "differences")
json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print([len(x["paragraphs"]) for x in parts], sum(len(p.split()) for x in parts for p in x["paragraphs"]), "words")
