#!/usr/bin/env python3
"""Second readers' results (review/reader1..9.json) -> review/ru_fixes.json, review/en_fixes.json (applied by build_inputs.py), alignment.json (machine alignment
with the readers' regrouping, coverage checked), review/differences_all.json."""
import glob, json, re
fr, fe, diffs, skipped = [], [], [], []
al = json.load(open("alignment_machine.json"))
fixes = {}
for f in sorted(glob.glob("review/reader[0-9].json")):
    d = json.load(open(f, encoding="utf-8"))
    for x in d.get("ru_fixes", []): fr.append([x["chapter"], x["old"], x["new"]])
    for x in d.get("en_fixes", []): fe.append([x["chapter"], x["old"], x["new"]])
    for x in d.get("differences", []): diffs.append(x)
    for x in d.get("alignment_fixes", []): fixes.setdefault(x["chapter"], []).append(x)
json.dump(fr, open("review/ru_fixes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(fe, open("review/en_fixes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for ch, fl in fixes.items():
    fl.sort(key=lambda x: -x["replace_groups_from_index"])
    for x in fl:
        a, b = x["replace_groups_from_index"], x["replace_groups_to_index"]
        old = al[ch][a:b + 1]
        ro = sorted(i for g in old for i in g["ru"]); eo = sorted(i for g in old for i in g["en"])
        rn = sorted(i for g in x["new_groups"] for i in g["ru"]); en_ = sorted(i for g in x["new_groups"] for i in g["en"])
        if ro != rn or eo != en_:
            skipped.append((ch, a, b, x["why"][:70])); continue
        al[ch][a:b + 1] = x["new_groups"]
# the epigraphs were 12 (RU) / 11 (EN) paragraphs when the readers saw them and are 2 / 2 now (build_inputs.py): translate the numbers of chapter 1.I
g1 = al["1.I"]; epi_n = sum(1 for g in g1 if max(g["ru"] + [-1]) < 12 and max(g["en"] + [-1]) < 11)
assert epi_n == 11 and all(max(g["ru"] + [-1]) < 12 for g in g1[:11]), epi_n
al["1.I"] = [{"ru": [0], "en": [0]}, {"ru": [1], "en": [1]}] + [{"ru": [i - 10 for i in g["ru"]], "en": [j - 9 for j in g["en"]]} for g in g1[11:]]
ru = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
en = json.load(open("raw/en_fixed.json", encoding="utf-8"))
for ch, gs in al.items():
    R = [i for g in gs for i in g["ru"]]; E = [i for g in gs for i in g["en"]]
    assert R == list(range(len(ru[ch]))), (ch, "ru"); assert E == list(range(len(en[ch]))), (ch, "en")
json.dump(al, open("alignment.json", "w"), indent=0)
json.dump(diffs, open("review/differences_all.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ru fixes", len(fr), "en fixes", len(fe), "differences", len(diffs), "alignment skipped", skipped)
