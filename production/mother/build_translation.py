#!/usr/bin/env python3
"""align_final.json + en_chapters.json -> translation_en.json ({part: [English paragraphs]}, parts = the Russian chapters) and alignment.json (per part: beads with
Russian paragraph numbers and indexes into that part's English list). English text is not changed. Separator lines '* * *' of the Gutenberg text are not text and are left out."""
import json, re
RU = json.load(open("source_clean.json")); EN = json.load(open("en_chapters.json")); B = json.load(open("align_final.json")); A = json.load(open("anchors_used.json"))["used"]
bstart = set()
# English start index of every boundary anchor: recompute from beads (first bead whose ru first paragraph is para 0 of its chapter and which is an anchor)
bounds = {tuple(x[:2]) for x in A}
flat_en = [(a, b) for a, x in enumerate(EN) for b, p in enumerate(x["paragraphs"]) if p.strip("* ") and not p.startswith("Transcriber") and not p.startswith("Page numbers")]
eidx = {k: i for i, k in enumerate(flat_en)}
chap = []                       # chapter (Russian part index) of every bead
cur = None
for k, b in enumerate(B):
    chap.append(b["ru"][0][0] if b["ru"] else None)
for k in range(len(B)):
    if chap[k] is None:
        nxt = next((chap[m] for m in range(k + 1, len(B)) if chap[m] is not None), None)
        prv = next((chap[m] for m in range(k - 1, -1, -1) if chap[m] is not None), None)
        first = eidx[tuple(B[k]["en"][0])]
        isb = any(e == first for r, e, w in A)
        chap[k] = nxt if (isb and nxt is not None) else (prv if prv is not None else nxt)
T = {x["part"]: [] for x in RU}; AL = {x["part"]: [] for x in RU}
for k, b in enumerate(B):
    part = RU[chap[k]]["part"]
    n0 = len(T[part])
    ens = [EN[a]["paragraphs"][c] for a, c in b["en"]]
    T[part] += ens
    AL[part].append({"ru": [c for a, c in b["ru"]], "en": list(range(n0, n0 + len(ens)))})
json.dump(T, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(AL, open("alignment.json", "w"), ensure_ascii=False)
tot = sum(len(p.split()) for v in T.values() for p in v)
print(tot, "English words;", {k: len(v) for k, v in T.items()})
print("separators dropped:", sum(1 for x in EN for p in x["paragraphs"] if p.strip("* ") == "" ), "; ru-only beads:", sum(1 for b in B if not b["en"]), "; en-only beads:", sum(1 for b in B if not b["ru"]))
