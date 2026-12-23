#!/usr/bin/env python3
"""raw/il.html (https://ilibrary.ru/text/1250/p.1/index.html, I. S. Turgenev, «Муму») -> source_clean.json.
The story has no chapters; the ten parts are cut at changes of place or time for this edition (part titles are ours). Only markup is removed.
Three obvious slips of the electronic copy are corrected, each checked against ru.wikisource.org (raw/wikisource.txt)."""
import html, json, re

t = open("raw/il.html", "rb").read().decode("cp1251")
ps = [html.unescape(p.replace("<o></o>", "")).replace("\xa0", " ").strip() for p in re.findall(r"<z>(.*?)</z>", t, flags=re.S)]
assert ps.pop(0) == "Иван Тургенев"
assert len(ps) == 171
FIXES = [("— Ну, промолвил он,", "— Ну, — промолвил он,"), ("во всю длину Гаврила подошел", "во всю длину. Гаврила подошел"),
         ("взапуски переклинивались коростели", "взапуски перекликивались коростели")]
for a, b in FIXES:
    hit = [i for i, p in enumerate(ps) if a in p]
    assert len(hit) == 1, a
    ps[hit[0]] = ps[hit[0]].replace(a, b)
    print("fixed:", a, "->", b, "| paragraph", hit[0] + 1)
KEYS = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"]
TITLES = ["Дворник Герасим", "Татьяна", "Хлопоты дворецкого", "Хитрость", "Муму", "Барыня", "Пропажа", "Обещание", "На реке", "Дорога домой"]
FIRST = [1, 5, 16, 75, 78, 81, 116, 120, 156, 168]      # first source paragraph (1-based) of every part
out = [{"part": k, "title": ti, "paragraphs": ps[a - 1:b - 1], "other_blocks": []} for k, ti, a, b in zip(KEYS, TITLES, FIRST, FIRST[1:] + [172])]
assert [p for x in out for p in x["paragraphs"]] == ps
for p in ps:
    assert not re.search(r"[<>{}\[\]&A-Za-z]", p), p
json.dump(out, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for x in out:
    print(x["part"], len(x["paragraphs"]), sum(len(p.split()) for p in x["paragraphs"]), "|", x["paragraphs"][0][:60])
print("words", sum(len(p.split()) for p in ps))
