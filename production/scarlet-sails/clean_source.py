#!/usr/bin/env python3
"""raw/lines.json (the lines of the rendered ru.wikisource page "Алые паруса (Грин)/1923", made by parse_wikisource.py) -> source_clean.json.
The text is kept as Wikisource prints it from the 1923 edition (its spelling and misprints included). Seven chapters, under the edition's titles.
The edition's "II." inside the first chapter and the rule before the closing lines are kept as section marks ("§ ...")."""
import json, re

L = json.load(open("raw/lines.json", encoding="utf-8"))
HEADS = ["ПРЕДСКАЗАНИЕ.", "ГРЭЙ.", "РАССВЕТ.", "НАКАНУНЕ.", "БОЕВЫЕ ПРИГОТОВЛЕНИЯ.", "АССОЛЬ ОСТАЕТСЯ ОДНА.", "АЛЫЙ «СЕКРЕТ»."]
KEYS = ["I", "II", "III", "IV", "V", "VI", "VII"]
start = L.index(HEADS[0])
parts = []
for x in L[start:]:
    if x in HEADS:
        assert HEADS.index(x) == len(parts), x
        parts.append({"part": KEYS[len(parts)], "paragraphs": []})
    elif x == "<HR>":
        parts[-1]["paragraphs"].append("<HR>")
    else:
        x = "§ II" if x == "II." else re.sub(r" +", " ", x).strip()
        parts[-1]["paragraphs"].append(x)
assert len(parts) == 7
for p in parts:
    ps = p["paragraphs"]
    while ps and ps[-1] == "<HR>":
        ps.pop()
    # a rule directly before "§ II" only divides the two sections
    ps = [t for i, t in enumerate(ps) if not (t == "<HR>" and i + 1 < len(ps) and ps[i + 1].startswith("§ "))]
    ps = ["§ ⁂" if t == "<HR>" else t for t in ps]
    # the two couplets of the coal-man's song: one paragraph each
    i = 0
    while i < len(ps):
        if ps[i] in ("„Корзинщик, корзинщик,", "„…Но только бойся попадать"):
            ps[i:i + 2] = [ps[i] + " " + ps[i + 1]]
        i += 1
    for t in ps:
        assert not re.search(r"\{\{|\[\[|<|''|&\w+;|\[\d+\]", t), t
    p["paragraphs"] = ps
json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
open("raw/ru_paras.txt", "w", encoding="utf-8").write("\n".join(f"{x['part']}.{n}: {t}" for x in parts for n, t in enumerate(x["paragraphs"], 1)) + "\n")
print([len(x["paragraphs"]) for x in parts], sum(len(t.split()) for x in parts for t in x["paragraphs"]), "words")
