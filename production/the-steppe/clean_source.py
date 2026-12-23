#!/usr/bin/env python3
"""Chekhov, «Степь» (1888). raw/wikisource_step.wiki (ru.wikisource.org «Степь (Чехов)», from PSS vol. 7, Nauka 1985) -> source_clean.json, 8 chapters I-VIII as published.
Compared word by word with raw/az_lib_ru_step.html (az.lib.ru, same edition, cp1251): see compare_source.py. Wikisource footnotes (<ref>), templates and categories are removed
({{lang|la|Fini!}} -> Fini!). Each paragraph is one line. Fixes are listed in FIXES (applied only if the wrong text occurs exactly once)."""
import json, re
# The only fixes: (wrong, right, how many times). Each wrong form is a Wikisource typing slip; az.lib.ru (the same edition) has the right form. Every fix restores
# a word (or removes a stray mark); none deletes a word. Stress marks (combining U+0301) in «сахара́ми», «хо́чу», «парубка́ми» are not in the az.lib.ru copy and are removed.
FIXES = [("Егоргия", "Егория", 1), ("Нет пуше лиха", "Нет пуще лиха", 1), ("видимо-немдимо", "видимо-невидимо", 1), ("манила, к себе", "манила к себе", 1),
         ("чго-то", "что-то", 1), ("наощупь", "на ощупь", 1), ("\u0301", "", 5)]

def clean(raw):
    raw = re.sub(r"<ref>.*?</ref>", "", raw, flags=re.S)
    raw = re.sub(r"\{\{lang\|[a-z]+\|([^}]*)\}\}", r"\1", raw)
    raw = raw.replace("&nbsp;", " ").replace(" ", " ")
    raw = re.sub(r"</?div[^>]*>", "", raw)
    raw = raw.replace("''", "")
    assert not re.search(r"\{\{|\[\[|<[a-z/]|\|\}", raw), re.search(r".{0,30}(\{\{|\[\[|<[a-z/]).{0,30}", raw)
    return [p for p in (re.sub(r"[ \t]+", " ", p).strip() for p in raw.split("\n")) if p]

if __name__ == "__main__":
    t = open("raw/wikisource_step.wiki", encoding="utf-8").read()
    t = t.split("\n== I ==\n", 1)[1].split("\n== Примечания ==")[0]
    chunks = re.split(r"\n== ([IVX]+) ==\n", "== I ==\n" + t) if False else None
    heads = list(re.finditer(r"(?m)^== ([IVX]+) ==\n", "== I ==\n" + t))
    s = "== I ==\n" + t
    parts = []
    for i, m in enumerate(heads):
        body = s[m.end(): heads[i + 1].start() if i + 1 < len(heads) else len(s)]
        parts.append({"part": m.group(1), "paragraphs": clean(body)})
    assert [p["part"] for p in parts] == ["I", "II", "III", "IV", "V", "VI", "VII", "VIII"]
    for wrong, right, n in FIXES:
        assert sum(q.count(wrong) for p in parts for q in p["paragraphs"]) == n, wrong
        for p in parts:
            p["paragraphs"] = [q.replace(wrong, right) for q in p["paragraphs"]]
    json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print([len(x["paragraphs"]) for x in parts], sum(len(p.split()) for x in parts for p in x["paragraphs"]), "words")
