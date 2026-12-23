#!/usr/bin/env python3
"""Merges the 16 aligners' files (work/align_NN.json: each English paragraph -> first/last Russian paragraph gid) into
- review/ru_fixes_accepted.json (Russian scan fixes accepted; then clean_source.py is run again), raw/en_paras_fixed.json + review/en_fixes_applied.json,
- translation_en.json: for every Russian chapter a list as long as the Russian one; the English text of an English paragraph stands at the first free Russian paragraph of its range
  (inside the Russian chapter where the range starts), '' where the English has nothing; English paragraphs with no Russian counterpart are joined to the previous one,
- alignment.json, review/differences_all.json, review/coverage.json."""
import json, glob, re, collections
ru = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
en = json.load(open("raw/en_paras.json", encoding="utf-8"))
RU = [(k, i) for k, ps in ru.items() for i in range(len(ps))]; RG = {v: n for n, v in enumerate(RU)}
EN = [(k, i) for k, ps in en.items() for i in range(len(ps))]
al, diffs, rfix, efix = [], [], [], []
for f in sorted(glob.glob("work/align_*.json")):
    d = json.load(open(f, encoding="utf-8")); al += d["alignment"]
    diffs += d["differences"]; rfix += d["ru_fixes"]; efix += d["en_fixes"]
assert [x[0] for x in al] == list(range(len(EN)))
# second readers (review/reader_NN.json): range corrections, verdicts on the aligners' differences, more differences, more fixes
RD = [json.load(open(f, encoding="utf-8")) for f in sorted(glob.glob("review/reader_*.json"))]
nreal = 0
for d in RD:
    for x in d["realign"]:
        g = int(str(x["egid"]).lstrip("E")); al[g][1], al[g][2] = x["ru_from"], x["ru_to"]; nreal += 1
prev = -1
for x in al:
    if x[1] is None: continue
    assert x[1] <= x[2] and x[1] >= prev, ("order broken after the readers' corrections", x)
    prev = max(prev, x[1])
for d in RD:
    rfix += d["ru_fixes"]; efix += d["en_fixes"]
D0 = list(diffs)
for d in RD:
    for x in d["diff_fixes"]:
        n = x["id"]
        if x["action"] == "delete": D0[n] = None
        elif D0[n] is not None:
            if x.get("kind"): D0[n]["kind"] = x["kind"]
            if x.get("note"): D0[n]["note"] = x["note"]
    D0 += d["differences_add"]
diffs = [x for x in D0 if x is not None]
# rejected fixes: not scan errors (rewordings, a slip of the author or translator, a rhetorical repetition): kept as in the sources
REJECT_RU = {(2483, "Настеньке"), (5385, "благонадежным благонадежным"), (5800, "И им одними только"), (9461, "покачал ель"), (7150, "Тит Нилыч"), (3331, "Хуже татарина…"), (3526, 'дружбу"!'), (9075, "сжал радоваться")}
REJECT_EN = {1564, 1596}
rf, seen = [], set()
for x in rfix:
    g = int(str(x["gid"]).lstrip("R"))
    if (g, x["old"]) in REJECT_RU or (g, x["old"]) in seen: continue
    seen.add((g, x["old"]))
    k, i = RU[g]
    if ru[k][i].count(x["old"]) != 1 and x["new"] not in ru[k][i]: print("RU fix not applied", g, x["old"]); continue   # (source_clean.json may already carry the fix)
    rf.append([k, x["old"], x["new"], i])
json.dump(rf, open("review/ru_fixes_accepted.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
log = []
for x in efix:
    g = int(str(x["egid"]).lstrip("E")); k, i = EN[g]
    if g in REJECT_EN: continue
    if en[k][i].count(x["old"]) != 1: print("EN fix not applied", g, x["old"]); continue
    en[k][i] = en[k][i].replace(x["old"], x["new"]); log.append([k, i, x["old"], x["new"]])
json.dump(en, open("raw/en_paras_fixed.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(log, open("review/en_fixes_applied.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
T = {k: [""] * len(v) for k, v in ru.items()}
placed = {}; prev = -1; merged = []; dropped = []; owner = {}
for g, a, b, *_ in al:
    k, i = EN[g]; text = en[k][i]
    if a is None:
        if text.strip().upper() == "THE END": dropped.append(g); continue
        a = b = prev if prev >= 0 else 0; slot = prev; merged.append(g)
    else:
        ch = RU[a][0]; slot = None
        for s in range(max(a, prev), b + 1):
            if RU[s][0] != ch: break
            if not T[ch][RU[s][1]]: slot = s; break
        if slot is None:
            slot = max(a, prev) if max(a, prev) < len(RU) else len(RU) - 1; merged.append(g)
    ck, ci = RU[slot]
    T[ck][ci] = (T[ck][ci] + " " + text).strip()
    placed.setdefault(slot, []).append(g); prev = max(prev, slot)
    if a is not None: pass
json.dump(T, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
# alignment.json: per Russian chapter, per paragraph: English paragraphs placed here and the ones whose range covers it
within = collections.defaultdict(list)
for g, a, b, *_ in al:
    if a is not None:
        for s in range(a, b + 1): within[s].append(g)
AL = {}
for k, ps in ru.items():
    AL[k] = []
    for i in range(len(ps)):
        s = RG[(k, i)]
        AL[k].append({"ru": i, "en_paragraphs": [f"{EN[g][0]}.{EN[g][1]}" for g in placed.get(s, [])], "covered_by": [f"{EN[g][0]}.{EN[g][1]}" for g in within[s] if g not in placed.get(s, [])]})
json.dump({"note": "Paragraph n of translation_en.json is Russian paragraph n of source_clean.json. The English is a condensation: an English paragraph (chapter.index of the Gutenberg file, raw/en_paras.json) is placed at the first free Russian paragraph of the Russian range it renders ('en_paragraphs'); 'covered_by' lists English paragraphs placed earlier whose Russian range also covers this paragraph (the content is in that English paragraph); a Russian paragraph with neither has no English (omitted). Ranges per English paragraph: work/align_NN.json (aligners).", "chapters": AL},
          open("alignment.json", "w", encoding="utf-8"), ensure_ascii=False)
def cr(g): return f"{RU[g][0]}.{RU[g][1]}" if g is not None else None
D = []
for x in diffs:
    e = int(str(x["egid"]).lstrip("E")) if x.get("egid") is not None else None
    r = x.get("ru")
    D.append({"en": f"{EN[e][0]}.{EN[e][1]}" if e is not None else None, "ru_from": cr(r[0]) if r else None, "ru_to": cr(r[1]) if r else None, "kind": x["kind"], "ru_text": x.get("ru_text", ""), "en_text": x.get("en_text", ""), "note": x.get("note", "")})
json.dump({"note": "Notable differences between the English (anonymous condensed version, Project Gutenberg #7307) and Goncharov's Russian, noted by 16 aligners (one per 1-4 English chapters). Not exhaustive: whole omitted stretches are visible in alignment.json (paragraphs with no English).", "differences": D}, open("review/differences_all.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
# coverage
tot_p = len(RU); have = sum(1 for k in T for t in T[k] if t); cov = sum(1 for s in range(len(RU)) if within[s] or s in placed)
rw = sum(len(p.split()) for ps in ru.values() for p in ps); cw = sum(len(ru[RU[s][0]][RU[s][1]].split()) for s in range(len(RU)) if within[s] or s in placed)
ew = sum(len(t.split()) for k in T for t in T[k])
st = {"ru_paragraphs": tot_p, "ru_paragraphs_with_english_text": have, "ru_paragraphs_inside_an_english_range": cov, "ru_words": rw, "ru_words_inside_ranges": cw, "en_words_used": ew, "merged_paragraphs": len(merged), "dropped": dropped,
      "by_chapter": {k: [sum(1 for t in T[k] if t), len(T[k])] for k in T}}
json.dump(st, open("review/coverage.json", "w", encoding="utf-8"), indent=1)
print({a: b for a, b in st.items() if a != "by_chapter"}, len(rf), "ru fixes;", len(log), "en fixes")
