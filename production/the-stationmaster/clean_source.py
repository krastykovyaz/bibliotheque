#!/usr/bin/env python3
"""raw/wikisource.wiki (ru.wikisource.org, «Повести покойного Ивана Петровича Белкина (Пушкин)/Станционный смотритель», after РВБ 1959) -> source_clean.json.
Compared word for word with raw/az_lib_ru_text_0422.html (az.lib.ru, cp1251): the two differ only in spelling (the Wikisource copy keeps Pushkin's
"подъячим, в течении, в следствие, на пример, фельд-егерь, уме моем"; az modernises them) and az lacks nothing else, so the Wikisource spelling is kept
and NO text fix is made (FIXES is empty). Editors' footnotes and wiki markup are removed. The story is not divided by the author: the three parts
and their titles are made for this edition (cut before «Прошло несколько лет» and «Недавно еще»). The epigraph is kept as the first paragraphs of
part I; the three-line verse insert about the kisses is kept as three paragraphs, as in both sources."""
import json, re

FIXES = []          # (wrong, right): scanning errors found in the sources: none
STARTS = [("I", "Кто не проклинал"), ("II", "Прошло несколько лет"), ("III", "Недавно еще")]

raw = open("raw/wikisource.wiki", encoding="utf-8").read()
body = raw.split("<onlyinclude>")[1].split("</onlyinclude>")[0]
body = re.sub(r"<ref>.*?</ref>", "", body, flags=re.S)
epi, rest = body.split("|[[Станция (Вяземский)|Князь Вяземский]].}}")
epi_lines = [l.strip() for l in re.sub(r"<[^>]+>|\{\{эпиграф3\|", "", epi).split("\n") if l.strip()]
assert epi_lines == ["Коллежский регистратор,", "Почтовой станции диктатор."], epi_lines
rest = re.sub(r"\{\{poemx1\|\|\s*(.*?)\s*\|\}\}", r"\n\1\n", rest, flags=re.S)
rest = re.sub(r"\{\{Noindent\|(.*?)\}\}", r"\1", rest)
rest = rest.replace("''", "")      # wiki italics markup (the words stay)
for a, b in FIXES:
    assert a in rest; rest = rest.replace(a, b)
m = re.search(r".{0,30}(?:\{\{|\[\[|<|''|\}\}).{0,30}", rest)
assert not m, m and m.group(0)
paras = ["Коллежский регистратор, Почтовой станции диктатор.", "Князь Вяземский."] + [
    p for p in (re.sub(r"\s+", " ", p).strip() for p in rest.split("\n")) if p]
# a Latin letter inside a Cyrillic word would be a scanning error
for p in paras:
    assert not re.search(r"[А-Яа-я][A-Za-z]|[A-Za-z][А-Яа-я]", p), p
parts = []
for p in paras:
    if len(parts) < len(STARTS) and (p.startswith(STARTS[len(parts)][1]) or (not parts and p.startswith("Коллежский"))):
        parts.append({"part": STARTS[len(parts)][0], "paragraphs": []})
    parts[-1]["paragraphs"].append(p)
assert len(parts) == 3, len(parts)
json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print([len(x["paragraphs"]) for x in parts], sum(len(re.findall(r"[^\W\d_]+(?:[-’'][^\W\d_]+)*", p)) for x in parts for p in x["paragraphs"]), "words")
