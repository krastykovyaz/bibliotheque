#!/usr/bin/env python3
"""Readers' results (review/reader1..72.json) -> review/ru_fixes.json, review/en_fixes.json (applied by build_inputs.py), alignment.json (machine alignment with
the readers' regrouping, coverage checked), review/differences_all.json, review/captions.json, review/ru_source_decisions.json."""
import glob, json, re
fr, fe, diffs, caps, dec, unc, skipped, fixes = [], [], [], {}, [], [], [], {}
al = json.load(open("alignment_machine.json"))
for f in sorted(glob.glob("review/reader[0-9]*.json"), key=lambda s: int(re.findall(r"\d+", s)[-1])):
    d = json.load(open(f, encoding="utf-8"))
    for x in d.get("ru_fixes", []): fr.append([x["chapter"], x["old"], x["new"]])
    for x in d.get("en_fixes", []): fe.append([x["chapter"], x["old"], x["new"]])
    diffs += d.get("differences", [])
    for x in d.get("alignment_fixes", []): fixes.setdefault(x["chapter"], []).append(x)
    c = d.get("captions", {})
    if isinstance(c, list): c = {x["chapter"]: x for x in c}
    caps.update(c); dec += d.get("ru_source_decisions", [])
    unc += [{"reader": f, "item": u} for u in d.get("uncertain", [])]
json.dump(fr, open("review/ru_fixes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(fe, open("review/en_fixes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(caps, open("review/captions.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(dec, open("review/ru_source_decisions.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(unc, open("review/uncertain_all.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for ch, fl in fixes.items():
    fl.sort(key=lambda x: -x["replace_groups_from_index"])
    last_from = 10**9
    for x in fl:
        a, b = x["replace_groups_from_index"], x["replace_groups_to_index"]
        if b >= last_from: skipped.append((ch, a, b, "overlaps another fix")); continue
        old = al[ch][a:b + 1]
        ro = sorted(i for g in old for i in g["ru"]); eo = sorted(i for g in old for i in g["en"])
        rn = sorted(i for g in x["new_groups"] for i in g["ru"]); en_ = sorted(i for g in x["new_groups"] for i in g["en"])
        if ro != rn or eo != en_: skipped.append((ch, a, b, x["why"][:70])); continue
        al[ch][a:b + 1] = x["new_groups"]; last_from = a
for m in (json.load(open("review/moves.json")) if __import__("os").path.exists("review/moves.json") else []):
    f, t, n = m["from"], m["to"], m["n"]
    efrom = sorted(j for g in al[f] for j in g["en"]); cut = efrom[-n:]
    moved_groups = [g for g in al[f] if g["en"] and set(g["en"]) & set(cut)]
    for g in al[f]: g["en"] = [j for j in g["en"] if j not in cut]
    al[f] = [g for g in al[f] if g["ru"] or g["en"]]
    for g in al[t]: g["en"] = [j + n for j in g["en"]]
    g0 = al[t][0]
    assert g0["ru"] and not g0["en"], (t, g0)
    # the moved paragraphs go with the first group(s): n RU paragraphs in the first group take them 1:1 when the counts agree, else all with the first group
    g0["en"] = list(range(n))
ru = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
en = json.load(open("translation_en.json", encoding="utf-8"))
bad = []
for ch, gs in al.items():
    R = [i for g in gs for i in g["ru"]]; E = [i for g in gs for i in g["en"]]
    if R != list(range(len(ru[ch]))) or E != list(range(len(en[ch]))): bad.append(ch)
assert not bad, bad
json.dump(al, open("alignment.json", "w"), indent=0)
json.dump(diffs, open("review/differences_all.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ru fixes", len(fr), "en fixes", len(fe), "differences", len(diffs), "captions", len(caps), "decisions", len(dec), "alignment skipped", len(skipped))
for s in skipped: print(s)
