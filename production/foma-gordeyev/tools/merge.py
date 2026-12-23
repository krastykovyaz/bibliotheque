#!/usr/bin/env python3
"""review/out/<ch>.json (aligners) + raw/en_sents.json -> translation_en.json, alignment.json, review/{differences_all,english_only}.json;
applies the letter-level scan fixes of the second readers to source_clean.json (run tools/prep.py first; punctuation-only proposals are not applied)."""
import json, re
R = "I II III IV V VI VII VIII IX X XI XII XIII".split()
ES = json.load(open("raw/en_sents.json")); S = json.load(open("source_clean.json")); RU = {x["part"]: x["paragraphs"] for x in S}
log = json.load(open("source_fixes.json")); letters = lambda s: "".join(c for c in s if c.isalnum())
T = {}; AL = {}; diffs = []; only = []; skipped = []; bad = []
for k in R:
    d = json.load(open(f"review/out/{k}.json")); n = len(RU[k]); sents = ES[k]
    sp = {}
    for x in d.get("splits", []): sp.setdefault(x["s"], []).append(x)
    got = [[] for _ in range(n)]; owner = {}
    for i in range(n):
        v = d["map"][str(i)]
        if not v: continue
        for a, b in (v if isinstance(v[0], list) else [v]):
            for s in range(a, b + 1):
                if s in sp: continue
                if s in owner: bad.append((k, "sentence twice", s, owner[s], i)); continue
                owner[s] = i; got[i].append((s, 0, sents[s][1]))
    for s, lst in sp.items():
        text = sents[s][1]; cuts = []
        for x in lst:
            p = text.find(x["at"])
            if p < 0: bad.append((k, "split not found", s, x["at"])); continue
            cuts.append((p, x["ru"][0], x["ru"][1]))
        cuts.sort()
        pos = [0] + [c[0] for c in cuts] + [len(text)]; who = [cuts[0][1]] + [c[2] for c in cuts]
        for j, (p, a, b) in enumerate(cuts):
            if who[j] != a: bad.append((k, "split chain", s, who, a))
        for j, i in enumerate(who):
            piece = text[pos[j]:pos[j + 1]].strip()
            if piece: got[i].append((s, pos[j], piece)); owner[s] = i
    T[k] = [" ".join(t for _, _, t in sorted(g)) for g in got]
    AL[k] = [sorted({sents[s][0] for s, _, _ in g}) for g in got]
    order = [min(s for s, _, _ in g) for g in got if g]
    back = sum(1 for a, b in zip(order, order[1:]) if b < a)
    free = [s for s in range(len(sents)) if s not in owner]
    runs = []
    for s in free:
        if runs and s == runs[-1][1] + 1: runs[-1][1] = s
        else: runs.append([s, s])
    notes = d.get("english_only", [])
    for a, b in runs:
        note = next((x["note"] for x in notes if x["first"] <= b and x["last"] >= a), "")
        only.append({"chapter": k, "first": a, "last": b, "words": sum(len(sents[s][1].split()) for s in range(a, b + 1)), "note": note, "text": " ".join(sents[s][1] for s in range(a, b + 1))})
    diffs += [dict(x, chapter=k) for x in d.get("differences", [])]
    for x in d.get("ru_errors", []):
        i = x["par"]; o, w = x["old"], x["new"]
        if letters(o) == letters(w) or "божий" in o or "сво-боди" in o or RU[k][i].count(o) != 1:
            skipped.append(dict(x, chapter=k)); continue
        RU[k][i] = RU[k][i].replace(o, w); log.append([k, i, o, w])
    empty = [i for i, t in enumerate(T[k]) if not t]
    print(k, "empty", len(empty), "en-only words", sum(x["words"] for x in only if x["chapter"] == k), "used", sum(len(t.split()) for t in T[k]), "ru", sum(len(p.split()) for p in RU[k]), "backsteps", back)
print("PROBLEMS", bad)
ruw = sum(len(p.split()) for v in RU.values() for p in v); emw = sum(len(RU[k][i].split()) for k in R for i, t in enumerate(T[k]) if not t)
print("RU words", ruw, "in empty paragraphs", emw, "EN used", sum(len(t.split()) for v in T.values() for t in v), "en-only", sum(x["words"] for x in only), "empty", sum(not t for v in T.values() for t in v), "fixes", len(log), "skipped", len(skipped))
json.dump(S, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(log, open("source_fixes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(T, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(AL, open("alignment.json", "w"))
json.dump({"differences": diffs, "ru_proposals_not_applied": skipped}, open("review/differences_all.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(only, open("review/english_only.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for k in R:
    for i, t in enumerate(T[k]):
        r = len(RU[k][i].split()); e = len(t.split())
        if r > 30 and e < .9 * r or r and e > 4 * r + 25: print("CHK", k, i, r, e)
