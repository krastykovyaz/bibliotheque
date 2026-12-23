#!/usr/bin/env python3
"""Lefty: from source_clean.json (the Russian) and tr/*.txt (the English, one paragraph a line, with speaker marks |P| etc. and picture
marks @name) writes translation_en.json, scenes.json, the English and Russian voice scripts and the Gemini voices."""
import glob, json, os, re, sys
sys.path.insert(0, "../pipeline")
import ru_split

P = "Lefty"
KEYS = "I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI XVII XVIII XIX XX".split()
SPK = {"N": "NARRATOR", "P": "PLATOV", "A": "ALEXANDER", "K": "NICHOLAS", "L": "LEFTY", "E": "ENGLISHMEN", "G": "GUNSMITHS",
       "S": "ORDERLIES", "H": "CHEMIST", "M": "EMPRESS", "U": "COURIER", "W": "HALF-SKIPPER", "F": "POLICEMAN", "B": "SKOBELEV",
       "R": "CHERNYSHEV", "D": "DOCTOR"}
NOTE = re.compile(r" ?\[[^\]]*\]")

source = json.load(open("source_clean.json", encoding="utf-8"))
T, rows, scenes, part, art = {}, [], [], None, None
for line in "\n".join(open(f, encoding="utf-8").read() for f in sorted(glob.glob("tr/*.txt"))).split("\n"):
    if not line.strip():
        continue
    if line.startswith("== "):
        part = line[3:].strip(); T[part] = []; continue
    if line.startswith("@"):
        art = line[1:].strip(); continue
    bits = re.split(r"\|([A-Z])\|", line)
    segs = ([("N", bits[0])] if bits[0] else []) + list(zip(bits[1::2], bits[2::2]))
    T[part].append(" ".join(t.strip() for _, t in segs if t.strip()))
    n = len(T[part])
    for s, t in segs:
        t = NOTE.sub("", t.strip())
        if not t:
            continue
        rows.append({"id": len(rows) + 1, "part": part, "paragraph": n, "speaker": SPK[s], "text": t})
        if art:
            scenes.append({"id": rows[-1]["id"], "art": art}); art = None

assert list(T) == KEYS
for x in source:
    e = T[x["part"]]
    assert len(e) == len(x["paragraphs"]), (x["part"], len(x["paragraphs"]), len(e))
    for n, (r_, e_) in enumerate(zip(x["paragraphs"], e), 1):
        a_, b_ = len(r_.split()), len(e_.split())
        if a_ > 6 and not (0.95 <= b_ / a_ <= 2.0):
            print("CHECK length", x["part"], n, a_, b_, r_[:60], "|", e_[:60])

def dump(o, f):
    json.dump(o, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

dump(T, "translation_en.json")
dump(scenes, "scenes.json")
dump(rows, f"{P}_voice_script.json")
with open(f"{P}_voice_script.md", "w", encoding="utf-8") as f:
    cur = None
    for r in rows:
        if r["part"] != cur:
            cur = r["part"]; f.write(f"\n## {cur}\n\n")
        f.write(f"**{r['speaker']}**: {r['text']}\n\n")

# Russian rows: the same speakers, the Russian text cut without changing a letter (ru_split asserts it)
ru_split.ATTR = re.compile(ru_split.ATTR.pattern[:-1] + "|отвечает|отвечают|говорят|спрашивает|спрашивают|спрашивал|спросили|вопросил|ответили|отвечали|сказывают|объявил|кричал|крикнул)", re.I)
src2 = [{"part": x["part"], "paragraphs": [NOTE.sub("", p) for p in x["paragraphs"]]} for x in source]
KINDS, QSPK = {}, {}
if os.path.exists("ru_overrides.py"):
    exec(open("ru_overrides.py", encoding="utf-8").read())
rurows = ru_split.build(src2, rows, kinds=KINDS, qspk=QSPK)
# III 7: the author's words follow Platov's question without a dash, so that one row is cut by hand
k = next(i for i, r in enumerate(rurows) if (r["part"], r["paragraph"]) == ("III", 7))
q, mark, rest = rurows[k]["text"].partition("сахар молво?")
assert mark and rest
rurows[k:k + 1] = [{**rurows[k], "text": q + mark}, {**rurows[k], "speaker": "NARRATOR", "text": rest.strip()}]
for n, r in enumerate(rurows, 1):
    r["id"] = n
assert ru_split.norm("".join(r["text"] for r in rurows)) == ru_split.norm("".join(p for x in src2 for p in x["paragraphs"]))
dump(rurows, f"{P}_voice_script_ru.json")

V = {"NARRATOR": "Charon", "PLATOV": "Algenib", "ALEXANDER": "Iapetus", "NICHOLAS": "Orus", "LEFTY": "Puck", "ENGLISHMEN": "Rasalgethi",
     "GUNSMITHS": "Zubenelgenubi", "ORDERLIES": "Fenrir", "CHEMIST": "Sadaltager", "EMPRESS": "Vindemiatrix", "COURIER": "Umbriel",
     "HALF-SKIPPER": "Sadachbia", "POLICEMAN": "Alnilam", "SKOBELEV": "Schedar", "CHERNYSHEV": "Algieba", "DOCTOR": "Achird"}
assert {r["speaker"] for r in rows + rurows} <= set(V)
voices = {k: {"voice": v, "style": ""} for k, v in V.items()}
dump(voices, "voices_gemini_en.json")
dump(voices, "voices_gemini.json")

we = sum(len(t.split()) for k in KEYS for t in T[k])
wr = sum(len(p.split()) for x in source for p in x["paragraphs"])
print("RU words", wr, "| EN words", we, "| about", round(we / 150), "min | rows", len(rows), len(rurows), "| scenes", len(scenes))
cum, cw, start = {}, 0, {}
for r in rows:
    cum[r["id"]] = cw; start.setdefault(r["part"], cw); cw += len(r["text"].split())
cuts = [cum[s["id"]] for s in scenes] + [cw]
gaps = [(round((b - a) / 150, 1), s["art"]) for s, a, b in zip(scenes, cuts, cuts[1:])]
print("longest scenes, min:", sorted(gaps, reverse=True)[:8])
st = list(start.values()) + [cw]
print("part minutes:", {k: round((st[i + 1] - st[i]) / 150, 1) for i, k in enumerate(KEYS)})
print("cumulative:", {k: round(st[i + 1] / 150, 1) for i, k in enumerate(KEYS)})
