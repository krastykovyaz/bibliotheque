#!/usr/bin/env python3
"""What Men Live By: from source_clean.json (the Russian) and tr/en_*.txt (the English, one paragraph a line, speaker marks |S| etc.,
picture marks @name) writes translation_en.json, scenes.json, the English and Russian voice scripts and the Gemini voices."""
import glob, json, re, sys
sys.path.insert(0, "../pipeline")
import ru_split

P = "What_Men_Live_By"
KEYS = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII"]
SPK = {"N": "NARRATOR", "S": "SEMYON", "T": "MATRYONA", "M": "MIKHAIL", "G": "GENTLEMAN", "L": "LAD", "B": "BOY", "W": "MARYA", "D": "DEALER"}
source = json.load(open("source_clean.json", encoding="utf-8"))


def dump(o, f):
    json.dump(o, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


T, rows, scenes, part, art = {}, [], [], None, None
for line in "\n".join(open(f, encoding="utf-8").read() for f in sorted(glob.glob("tr/en_*.txt"))).split("\n"):
    if not line.strip():
        continue
    if line.startswith("== "):
        part = line[3:].strip(); T[part] = []; continue
    if re.fullmatch(r"@\d\d_[a-z]+", line):
        art = line[1:]; continue
    bits = re.split(r"(\|[NSTMGLBWD]\|)", line)
    spk, segs = "N", []
    for b in bits:
        if re.fullmatch(r"\|[NSTMGLBWD]\|", b):
            spk = b[1]
        elif b.strip():
            segs.append((spk, b.strip()))
    T[part].append(" ".join(t for s, t in segs))
    for s, t in segs:
        rows.append({"id": len(rows) + 1, "part": part, "paragraph": len(T[part]), "speaker": SPK[s], "text": t})
        if art:
            scenes.append({"id": rows[-1]["id"], "art": art}); art = None

assert list(T) == KEYS, list(T)
for x in source:
    e = T[x["part"]]
    assert len(e) == len(x["paragraphs"]), (x["part"], len(x["paragraphs"]), len(e))
    for n, (r_, e_) in enumerate(zip(x["paragraphs"], e), 1):
        a_, b_ = len(r_.split()), len(e_.split())
        if a_ > 8 and not (0.95 <= b_ / a_ <= 1.9):
            print("CHECK length", x["part"], n, a_, b_, r_[:50], "|", e_[:50])
dump(T, "translation_en.json")
dump(scenes, "scenes.json")
dump(rows, f"{P}_voice_script.json")
with open(f"{P}_voice_script.md", "w", encoding="utf-8") as f:
    cur = None
    for r in rows:
        if r["part"] != cur:
            cur = r["part"]; f.write(f"\n## {cur}\n\n")
        f.write(f"**{r['speaker']}**: {r['text']}\n\n")

# Russian rows: the same speakers, the Russian text cut without changing a letter (ru_split asserts it). Long speeches without
# the author's words are kept as one row of their speaker.
whole = {("III", 5), ("VII", 18), ("IX", 3), ("X", 10), ("X", 11), ("X", 12)} | {("XI", n) for n in range(3, 8)} | {("XII", n) for n in range(2, 8)}
rurows = ru_split.build(source, rows, whole=whole, kinds={("I", 16): "QNQQQQQQ"})
dump(rurows, f"{P}_voice_script_ru.json")

V = {"NARRATOR": "Sulafat", "SEMYON": "Achird", "MATRYONA": "Kore", "MIKHAIL": "Iapetus", "GENTLEMAN": "Algenib", "LAD": "Puck",
     "BOY": "Leda", "MARYA": "Vindemiatrix", "DEALER": "Charon"}
assert {r["speaker"] for r in rows} == set(V) == {r["speaker"] for r in rurows}
voices = {k: {"voice": v, "style": ""} for k, v in V.items()}
dump(voices, "voices_gemini_en.json")
dump(voices, "voices_gemini.json")

we = sum(len(t.split()) for k in KEYS for t in T[k])
print("RU words", sum(len(t.split()) for x in source for t in x["paragraphs"]), "| EN words", we, "| about", round(we / 150), "min | rows", len(rows), len(rurows), "| scenes", len(scenes))
print({k: (len(T[k]), sum(len(t.split()) for t in T[k])) for k in KEYS})
cum, cw = {}, 0
for r in rows:
    cum[r["id"]] = cw; cw += len(r["text"].split())
cuts = [cum[s["id"]] for s in scenes] + [cw]
print("longest scene, min:", round(max(b - a for a, b in zip(cuts, cuts[1:])) / 150, 1))
