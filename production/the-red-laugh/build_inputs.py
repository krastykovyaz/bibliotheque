#!/usr/bin/env python3
"""The Red Laugh: from source_clean.json (the Russian) and tr/*.txt (the English, one paragraph a line, parts marked '== I') writes
translation_en.json, scenes.json, the English and Russian voice scripts (one row per paragraph; speakers from speakers.py, the same rows in
both languages) and, only if they do not exist yet, the voice tables voices_gemini_en.json and voices_gemini.json (hand-set tables are never overwritten)."""
import glob, json, os, sys
sys.path.insert(0, ".")
from speakers import speaker
from scenes_plan import PLAN

P = "The_Red_Laugh"
KEYS = "I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI XVII XVIII XIX".split()
source = json.load(open("source_clean.json", encoding="utf-8"))
T, part = {}, None
for f in sorted(glob.glob("tr/*.txt")):
    for line in open(f, encoding="utf-8").read().split("\n"):
        if not line.strip():
            continue
        if line.startswith("== "):
            part = line[3:].strip(); T[part] = []; continue
        T[part].append(line.strip())
assert list(T) == KEYS, list(T)
rows, rurows = [], []
for x in source:
    e = T[x["part"]]
    assert len(e) == len(x["paragraphs"]), (x["part"], len(x["paragraphs"]), len(e))
    for n, (r_, e_) in enumerate(zip(x["paragraphs"], e), 1):
        a_, b_ = len(r_.split()), len(e_.split())
        if a_ > 8 and not (0.95 <= b_ / a_ <= 1.9):
            print("CHECK length", x["part"], n, a_, b_, r_[:50], "|", e_[:50])
        sp = speaker(x["part"], n)
        rows.append({"id": len(rows) + 1, "part": x["part"], "paragraph": n, "speaker": sp, "text": e_})
        rurows.append({"id": len(rurows) + 1, "part": x["part"], "paragraph": n, "speaker": sp, "text": r_})

def dump(o, f):
    json.dump(o, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

by = {(r["part"], r["paragraph"]): r["id"] for r in rows}
scenes = [{"id": by[(p, n)], "art": a} for p, n, a in PLAN]
assert [s["id"] for s in scenes] == sorted(s["id"] for s in scenes)
dump(T, "translation_en.json")
dump(scenes, "scenes.json")
dump(rows, f"{P}_voice_script.json")
dump(rurows, f"{P}_voice_script_ru.json")
with open(f"{P}_voice_script.md", "w", encoding="utf-8") as f:
    cur = None
    for r in rows:
        if r["part"] != cur:
            cur = r["part"]; f.write(f"\n## {cur}\n\n")
        f.write(f"**{r['speaker']}**: {r['text']}\n\n")

V = {"NARRATOR": "Charon", "BROTHER": "Orus", "DOCTOR": "Algenib", "STUDENT": "Puck", "SOLDIER": "Fenrir", "OFFICER": "Alnilam", "WOMAN": "Vindemiatrix"}
assert {r["speaker"] for r in rows} <= set(V)
for fn in ("voices_gemini_en.json", "voices_gemini.json"):
    if not os.path.exists(fn):          # hand-set tables stay as they are
        dump({k: {"voice": v, "style": ""} for k, v in V.items()}, fn)
    else:
        have = json.load(open(fn, encoding="utf-8"))
        assert {r["speaker"] for r in rows} <= set(have), (fn, "speaker missing")

we = sum(len(t.split()) for k in KEYS for t in T[k])
wr = sum(len(p.split()) for x in source for p in x["paragraphs"])
print("RU words", wr, "| EN words", we, "| about", round(we / 150), "min | rows", len(rows), len(rurows), "| scenes", len(scenes))
cum, cw, start = {}, 0, {}
for r in rows:
    cum[r["id"]] = cw; start.setdefault(r["part"], cw); cw += len(r["text"].split())
st = list(start.values()) + [cw]
print("cumulative minutes at part ends:", {k: round(st[i + 1] / 150, 1) for i, k in enumerate(KEYS)})
from collections import Counter
print(Counter(r["speaker"] for r in rows))
