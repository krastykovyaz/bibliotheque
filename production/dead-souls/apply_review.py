#!/usr/bin/env python3
"""Applies the second readers' fixes (review/reader*.json): alignment_machine.json -> alignment.json (the readers' group indexes refer to the machine alignment),
the English typo fixes (raw/en_paras_fixed.json, review/en_fixes_applied.json) and the Russian scan fixes (review/ru_fixes_accepted.json, then run clean_source.py)."""
import glob, json
al = json.load(open("alignment_machine.json")); en = json.load(open("raw/en_paras.json", encoding="utf-8"))
fixes = {}
for f in sorted(glob.glob("review/reader*.json")):
    for x in json.load(open(f))["alignment_fixes"]: fixes.setdefault(x["chapter"], []).append(x)
skipped = 0
for ch, fl in fixes.items():
    fl.sort(key=lambda x: -x["replace_groups_from_index"])
    for x in fl:
        a, b = x["replace_groups_from_index"], x["replace_groups_to_index"]
        old = al[ch][a:b + 1]
        r_old = sorted(i for g in old for i in g["ru"]); e_old = sorted(i for g in old for i in g["en"])
        r_new = sorted(i for g in x["new_groups"] for i in g["ru"]); e_new = sorted(i for g in x["new_groups"] for i in g["en"])
        if r_old != r_new or e_old != e_new:
            print("SKIPPED (coverage differs)", ch, a, b, x["why"][:60]); skipped += 1; continue
        al[ch][a:b + 1] = x["new_groups"]
ru = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
for ch, gs in al.items():
    R = [i for g in gs for i in g["ru"]]; E = [i for g in gs for i in g["en"]]
    assert R == list(range(len(ru[ch]))), (ch, "ru"); assert E == list(range(len(en[ch]))), (ch, "en")
json.dump(al, open("alignment.json", "w"), indent=0)
log = []
for f in sorted(glob.glob("review/reader*.json")):
    for x in json.load(open(f))["en_fixes"]:
        ps = en[x["chapter"]]; hit = [i for i, p in enumerate(ps) if x["old"] in p]
        if len(hit) != 1:
            print("EN fix not applied (found %d)" % len(hit), x["chapter"], x["old"][:50]); continue
        ps[hit[0]] = ps[hit[0]].replace(x["old"], x["new"]); log.append(("en", x["chapter"], hit[0], x["old"], x["new"], x.get("why", "")))
json.dump(en, open("raw/en_paras_fixed.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
ruf = [(x["chapter"], x["old"], x["new"]) for f in sorted(glob.glob("review/reader*.json")) for x in json.load(open(f))["ru_fixes"]]
json.dump(ruf, open("review/ru_fixes_accepted.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(log, open("review/en_fixes_applied.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
from collections import Counter
print("groups", sum(len(v) for v in al.values()), "| skipped", skipped, "| en fixes applied", len(log), "| ru fixes", len(ruf))
print(Counter((len(g["ru"]), len(g["en"])) for v in al.values() for g in v).most_common(8))
