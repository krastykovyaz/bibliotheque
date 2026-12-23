#!/usr/bin/env python3
"""raw/wikisource.wiki (ru.wikisource «Чёрный монах (Чехов)», from the academic Complete Works, vol. 8) -> source_clean.json.
Only wiki markup is removed. FIXES are obvious errors, checked against ilibrary.ru/text/985 (raw/ilibrary_p1..9.html)."""
import json, re

FIXES = [("Она говорила с большим чувством", "Она говорила долго и с большим чувством"),   # two words lost on the wiki
         ("— Ну дай бог… — проговорил", "— Ну, дай бог… — проговорил"),
         ("то в Мидии, то на", "то в Индии, то на"),
         ("но и первое же мгновение", "но в первое же мгновение"),
         ("тебе будет не понятно", "тебе будет непонятно"),
         ("Я чего боюсь главным образом", "— Я чего боюсь главным образом"),   # the dash of direct speech
         ("— He все то правда", "— Не все то правда"),                         # Latin "He" for «Не»
         ("Наша близость, встречи", "Ваша близость, встречи"),
         ("усмехнулся Коврин — Поздравляю", "усмехнулся Коврин. — Поздравляю"),
         ("положила голову на подушку,", "положила голову на подушку.")]
JOIN = "Если бы вы знали, — сказал Коврин"     # one paragraph with the line before it (so in ilibrary and the academic text)

s = open("raw/wikisource.wiki", encoding="utf-8").read()
s = s[s.index("== I =="):]
s = re.split(r"\n(?:== Примечания ==|</div>|\[\[Категория)", s)[0]
s = s.replace("\xa0", " ").replace("&nbsp;", " ")
s = re.sub(r"\{\{lang\|\w+\|([^{}]*)\}\}", r"\1", s)
for a, b in FIXES:
    assert s.count(a) == 1, (a, s.count(a))
    s = s.replace(a, b)
s, n = re.subn(r"\s*\n\s*(?=" + re.escape(JOIN) + ")", " ", s)
assert n == 1
out = []
for line in s.split("\n"):
    line = re.sub(r"<ref[^>]*>.*?</ref>", "", line)
    line = re.sub(r"[ \t]+", " ", line.replace("<br />", "")).replace("''", "").strip()
    if not line:
        continue
    m = re.fullmatch(r"== ?([IVX]+) ?==", line)
    if m:
        out.append({"part": m[1], "paragraphs": [], "other_blocks": []})
        continue
    assert not re.search(r"[{}<>\[\]|=]|&#|&\w+;", line), line
    out[-1]["paragraphs"].append(line)
assert [x["part"] for x in out] == ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX"]
json.dump(out, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print({x["part"]: len(x["paragraphs"]) for x in out}, sum(len(p.split()) for x in out for p in x["paragraphs"]), "words")
