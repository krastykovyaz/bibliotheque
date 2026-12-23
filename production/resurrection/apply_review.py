#!/usr/bin/env python3
"""Applies the second readers' files review/reader*.json: alignment_machine.json -> alignment.json (reader group indexes refer to the machine alignment),
EN scan fixes -> raw/en_paras_fixed.json (+ review/en_fixes_applied.json), RU scan fixes -> raw/source_fixes.json (applied by clean_source.py), review/differences_all.json."""
import glob, json
al = json.load(open("alignment_machine.json")); en = json.load(open("raw/en_paras.json"))
fixes = {}; diffs = []; cov = {}
for f in sorted(glob.glob("review/reader*.json")):
    d = json.load(open(f, encoding="utf-8")); diffs += d["differences"]; cov[f] = d.get("coverage", "")
    for x in d["alignment_fixes"]: fixes.setdefault(x["chapter"], []).append(x)
for ch, fl in fixes.items():
    fl.sort(key=lambda x: -x["replace_groups_from_index"])
    for x in fl:
        a, b = x["replace_groups_from_index"], x["replace_groups_to_index"]
        old = al[ch][a:b + 1]
        ro = sorted(i for g in old for i in g["ru"]); eo = sorted(i for g in old for i in g["en"])
        rn = sorted(i for g in x["new_groups"] for i in g["ru"]); enw = sorted(i for g in x["new_groups"] for i in g["en"])
        if ro != rn or eo != enw: print("SKIPPED (coverage differs)", ch, a, b); continue
        al[ch][a:b + 1] = x["new_groups"]
ru = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json"))}
for ch, gs in al.items():
    assert [i for g in gs for i in g["ru"]] == list(range(len(ru[ch]))), (ch, "ru")
    assert [i for g in gs for i in g["en"]] == list(range(len(en[ch]))), (ch, "en")
json.dump(al, open("alignment.json", "w"), indent=0)
log = []
for f in sorted(glob.glob("review/reader*.json")):
    for x in json.load(open(f, encoding="utf-8"))["en_fixes"]:
        ps = en[x["chapter"]]; hit = [i for i, p in enumerate(ps) if x["old"] in p]
        if len(hit) != 1: print("EN fix not applied (found %d)" % len(hit), x["chapter"], x["old"][:50]); continue
        ps[hit[0]] = ps[hit[0]].replace(x["old"], x["new"]); log.append([x["chapter"], x["old"], x["new"], x["why"]])
json.dump(en, open("raw/en_paras_fixed.json", "w"), ensure_ascii=False, indent=1)
ruf = []
for f in sorted(glob.glob("review/reader*.json")):
    for x in json.load(open(f, encoding="utf-8"))["ru_fixes"]: ruf.append([x["chapter"], x["old"], x["new"], x["why"]])
json.dump([x[:3] for x in ruf], open("raw/source_fixes.json", "w"), ensure_ascii=False, indent=1)
json.dump(ruf, open("review/ru_fixes_accepted.json", "w"), ensure_ascii=False, indent=1)
json.dump(log, open("review/en_fixes_applied.json", "w"), ensure_ascii=False, indent=1)
json.dump(diffs, open("review/differences_all.json", "w"), ensure_ascii=False, indent=1)
print("groups", sum(len(v) for v in al.values()), "| en fixes", len(log), "| ru fixes", len(ruf), "| differences", len(diffs))
