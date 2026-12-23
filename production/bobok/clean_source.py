#!/usr/bin/env python3
"""raw/wikisource.wiki (ru.wikisource «Бобок (Достоевский)») -> source_clean.json. Wiki markup and the two editorial footnotes (Russian glosses of the
French words) are removed. The four parts follow the story's own breaks (rules on the page); their titles belong to this edition.
FIXES are the obvious errors, checked against the academic text on az.lib.ru (raw/azlib.html, the page ru.wikisource names as its source)."""
import json, re

FIXES = [("с насмешкою. — аттической?", "с насмешкою, — аттической?"),   # a full stop for the comma
         ("Равные разряды.", "Разные разряды."),
         ("Я горд, я если меня", "Я горд, и если меня"),
         ("советника Тарасовича", "советника Тарасевича"),                # the name is Тарасевич everywhere else
         ("господин Тарасович,", "господин Тарасевич,"),
         ("Лебезятниковьм", "Лебезятниковым")]

s = open("raw/wikisource.wiki", encoding="utf-8").read()
s = s[s.index("== Бобок =="):s.index('----\n<div style="font-size')]
s = s.replace("== Бобок ==", "", 1)
s = re.sub(r"\s*<small><ref>.*?</ref></small>", "", s)
s = re.sub(r"\[\[[^\]|]*\|([^\]]*)\]\]", r"\1", s).replace("''", "").replace("\xa0", " ").replace("&nbsp;", " ")
for a, b in FIXES:
    assert s.count(a) == 1, (a, s.count(a))
    s = s.replace(a, b)
KEYS = ["I", "II", "III", "IV"]
out = [{"part": "I", "paragraphs": [], "other_blocks": []}]
for line in s.split("\n"):
    line = re.sub(r"[ \t]+", " ", line).strip()
    if not line:
        continue
    if "______" in line:
        out.append({"part": KEYS[len(out)], "paragraphs": [], "other_blocks": []}); continue
    m = re.fullmatch(r"==== (.*?) ====", line)
    if m:
        out[-1]["paragraphs"].append("§ " + m[1]); continue
    assert not re.search(r"[{}<>\[\]|=]|&#", line), line
    out[-1]["paragraphs"].append(line)
assert [x["part"] for x in out] == KEYS
json.dump(out, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print({x["part"]: len(x["paragraphs"]) for x in out}, sum(len(p.split()) for x in out for p in x["paragraphs"]), "words")
