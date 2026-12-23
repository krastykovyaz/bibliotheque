#!/usr/bin/env python3
"""Applies the second readers' fixes (review/reader*.json): alignment_machine.json -> alignment.json (the reviewers' group indexes refer to the machine alignment),
and the accepted Russian / English scan fixes. Rejected on purpose (kept as in the source): "Conchez-vous" (Turgenev's own spelling is uncertain), the "..." vs "***" masks,
'Словно обаяние' and 'Х... я' (low confidence)."""
import glob, json
REJECT_RU = {"\"Conchez-vous\"", "в ...м уезде", "жители ...й губернии", "Словно обаяние употребительнее", "Княжна Х... я умерла"}
al = json.load(open("alignment_machine.json"))
en = json.load(open("raw/en_paras.json"))
fixes = {}
for f in sorted(glob.glob("review/reader*.json")):
    d = json.load(open(f))
    for x in d["alignment_fixes"]: fixes.setdefault(x["chapter"], []).append(x)
for ch, fl in fixes.items():
    fl.sort(key=lambda x: -x["replace_groups_from_index"])
    for x in fl:
        a, b = x["replace_groups_from_index"], x["replace_groups_to_index"]
        old = al[ch][a:b + 1]
        r_old = sorted(i for g in old for i in g["ru"]); e_old = sorted(i for g in old for i in g["en"])
        r_new = sorted(i for g in x["new_groups"] for i in g["ru"]); e_new = sorted(i for g in x["new_groups"] for i in g["en"])
        if r_old != r_new or e_old != e_new:
            print("SKIPPED (coverage differs)", ch, a, b, x["why"][:60]); continue
        al[ch][a:b + 1] = x["new_groups"]
# the Gutenberg footer line at the end of XXVIII is not text
last = en["XXVIII"][-1]
if last.startswith("End of Project Gutenberg"):
    en["XXVIII"].pop()
    n = len(en["XXVIII"])
    for g in al["XXVIII"]: g["en"] = [i for i in g["en"] if i < n]
    al["XXVIII"] = [g for g in al["XXVIII"] if g["ru"] or g["en"]]
# check coverage
ru = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json"))}
for ch, gs in al.items():
    R = [i for g in gs for i in g["ru"]]; E = [i for g in gs for i in g["en"]]
    assert R == list(range(len(ru[ch]))), (ch, "ru")
    assert E == list(range(len(en[ch]))), (ch, "en", len(E), len(en[ch]))
json.dump(al, open("alignment.json", "w"), indent=0)
# English fixes
log = []
for f in sorted(glob.glob("review/reader*.json")):
    for x in json.load(open(f))["en_fixes"]:
        ps = en[x["chapter"]]; hit = [i for i, p in enumerate(ps) if x["old"] in p]
        if len(hit) != 1:
            print("EN fix not applied (found %d)" % len(hit), x["chapter"], x["old"][:50]); continue
        ps[hit[0]] = ps[hit[0]].replace(x["old"], x["new"]); log.append(("en", x["chapter"], x["old"], x["new"]))
        ps[hit[0]] = ps[hit[0]]
for ch in en: en[ch] = [p for p in en[ch] if p.strip()] if False else en[ch]
json.dump(en, open("raw/en_paras_fixed.json", "w"), ensure_ascii=False, indent=1)
ruf = []
for f in sorted(glob.glob("review/reader*.json")):
    for x in json.load(open(f))["ru_fixes"]:
        if x["old"] in REJECT_RU: continue
        ruf.append((x["chapter"], x["old"], x["new"]))
json.dump(ruf, open("review/ru_fixes_accepted.json", "w"), ensure_ascii=False, indent=1)
json.dump(log, open("review/en_fixes_applied.json", "w"), ensure_ascii=False, indent=1)
print("groups", sum(len(v) for v in al.values()), "| en fixes applied", len(log), "| ru fixes accepted", len(ruf))
