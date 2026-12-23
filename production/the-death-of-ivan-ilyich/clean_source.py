#!/usr/bin/env python3
"""raw/wikisource.wiki (ru.wikisource.org «Смерть Ивана Ильича (Толстой)», the az.lib.ru text, Собр. соч. в 12 т., т. 11, М., 1984) -> source_clean.json.
Compared with raw/az_0136.html (az.lib.ru, cp1251) by compare_source.py. Chapters I-XII as published. Removed: the editors' footnote blocks («Prim.» ...), the
footnote marks <"n">, the editors' notes after the story («Примечания»), wiki markup, the date line «1886».
Fixes of obvious scanning errors (the only ones; see FIXES) are made after the comparison with the second copy."""
import json, re

ROM = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII"]
# (chapter, wrong, right): obvious errors of the scan, confirmed by the sense or by the second copy
FIXES = [
    ("была и том, какое", "была о том, какое"),
    ("никого побыло", "никого не было"),
    ("Иваном Ильичам", "Иваном Ильичом"),
    ("le phenix de la famille", "le phénix de la famille"),
    ("jeumesse", "jeunesse"),
    ("de gaite de coeur", "de gaité de cœur"),
    ("etablissement", "établissement"),
    ("что о этом положении", "что в этом положении"),
    ("самый тяжелый жизни", "самый тяжелый в жизни"),
    ("к своем прежнем", "в своем прежнем"),
    ("любили Петербурге", "любили в Петербурге"),
    ("и вместо с ненавистью", "и вместе с ненавистью"),
    ("опросил он себя", "спросил он себя"),
    ("Но эта не облегчало", "Но это не облегчало"),
    ("итак год, и два", "и так год, и два"),
    ("были довольны итак много", "были довольны и так много"),
    ("что дальше, то мертвое", "что дальше, то мертвее"),
    ("все это смещалось", "все это смешалось"),
    ("ни в земле, — последнее время", "ни в земле, — в последнее время"),
    ('comme il faut"ным', "comme il faut'ным"),
    ("Он поставил себя, в некотором", "Он поставил себя в некотором"),
    ("По, мере того", "По мере того"),
    ("выработал себе Иван Ильич Он требовал", "выработал себе Иван Ильич. Он требовал"),
    ("простился с Нами", "простился с нами"),
    ("глазами Обратил Иван Ильич", "глазами обратил Иван Ильич"),
    ("бровей Показал Петру", "бровей показал Петру"),
    ("прелестно , —", "прелестно, —"),
    ("его болезнь И что", "его болезнь и что"),
    ("нее, И что было", "нее. И что было"),
]
raw = open("raw/wikisource.wiki", encoding="utf-8").read()
raw = raw.split("== Примечания ==")[0]
chap = re.split(r"(?m)^== ([IVX]+) ==\s*$", raw)
assert chap[1::2] == ROM, chap[1::2]
parts = []
for k, body in zip(chap[1::2], chap[2::2]):
    body = re.split(r"(?m)^Prim\.", body)[0]               # the editors' footnotes at the end of a chapter
    body = re.sub(r'\s*<"\d+">', "", body)
    body = re.sub(r"(?m)^Prim\..*$", "", body)
    paras = []
    for blk in re.split(r"\n\s*\n", body):
        t = re.sub(r"\s+", " ", blk).strip()
        if t:
            paras.append(t)
    if k == "XII":
        assert paras[-1] == "1886", paras[-1]
        paras.pop()
    m = [p for p in paras if re.search(r"[<>{}\[\]]|Prim", p)]
    assert not m, m[:2]
    parts.append({"part": k, "paragraphs": paras})
whole = [p for x in parts for p in x["paragraphs"]]
for bad, good in FIXES:
    n = sum(p.count(bad) for p in whole)
    if bad == good:
        continue
    assert n == 1, (bad, n)
    for x in parts:
        x["paragraphs"] = [p.replace(bad, good) for p in x["paragraphs"]]
for x in parts:      # fix: a hyphen set as a dash (16 places)
    x["paragraphs"] = [re.sub(r"(?<= )-(?= )", "—", p) for p in x["paragraphs"]]
json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print([len(x["paragraphs"]) for x in parts], sum(len(p.split()) for x in parts for p in x["paragraphs"]), "words")
