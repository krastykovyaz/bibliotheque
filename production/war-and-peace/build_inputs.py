#!/usr/bin/env python3
"""raw/ru_clean0.json + raw/en_cut.json + the readers' fixes (review/ru_fixes.json, review/en_fixes.json, review/manual_ru.json) -> source_clean.json,
translation_en.json (same chapter keys, same chapter order). Every fix: 'old' must occur in exactly one paragraph of its chapter."""
import json, os, collections
ru = json.load(open("raw/ru_clean0.json", encoding="utf-8")); en = json.load(open("raw/en_cut.json", encoding="utf-8"))
def load(f): return json.load(open(f, encoding="utf-8")) if os.path.exists(f) else []
def apply(d, fixes, lang):
    bad = []
    for ch, old, new in fixes:
        hits = [i for i, p in enumerate(d[ch]) if old in p]
        if len(hits) != 1: bad.append((lang, ch, old[:40], len(hits))); continue
        d[ch][hits[0]] = d[ch][hits[0]].replace(old, new, 1)
    return bad
bad = apply(ru, load("review/manual_ru.json") + load("review/ru_fixes.json"), "ru") + apply(en, load("review/manual_en.json") + load("review/en_fixes.json"), "en")
for b in bad: print("FIX NOT APPLIED", b)
for m in load("review/moves.json"):      # English paragraphs that Maude's chapter cut leaves at the end of the previous chapter (found by the second readers)
    moved = en[m["from"]][-m["n"]:]; en[m["from"]] = en[m["from"]][:-m["n"]]; en[m["to"]] = moved + en[m["to"]]
json.dump([{"part": k, "paragraphs": v} for k, v in ru.items()], open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
json.dump(en, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
wc = lambda d: sum(len(" ".join(v).split()) for v in d.values())
print("RU", len(ru), "chapters", wc(ru), "words;", "EN", len(en), "chapters", wc(en), "words; not applied:", len(bad))
