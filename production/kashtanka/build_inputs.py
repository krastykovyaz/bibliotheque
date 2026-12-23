#!/usr/bin/env python3
"""Kashtanka: from source_clean.json (the Russian) and tr/en_*.txt (the English, one paragraph a line, speaker marks |S| etc., picture marks
@name) writes translation_en.json, scenes.json, the English and Russian voice scripts and the Gemini voices."""
import glob, json, re, sys
sys.path.insert(0, "../pipeline")
import ru_split

P = "Kashtanka"
KEYS = ["I", "II", "III", "IV", "V", "VI", "VII"]
SPK = {"N": "NARRATOR", "S": "STRANGER", "L": "LUKA", "F": "FEDYUSHKA", "M": "CIRCUS MAN"}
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
    bits = re.split(r"(\|[NSLFM]\||@\d\d_[a-z]+)", line)
    spk, segs = "N", []
    for b in bits:
        if re.fullmatch(r"\|[NSLFM]\|", b):
            spk = b[1]
        elif b.startswith("@"):
            segs.append(("@", b[1:]))
        elif b.strip():
            segs.append((spk, b.strip()))
    T[part].append(" ".join(t for s, t in segs if s != "@"))
    here = None
    for s, t in segs:
        if s == "@":
            art, here = t, None; continue
        if here and here["speaker"] == SPK[s]:
            here["text"] += " " + t; continue
        here = {"id": len(rows) + 1, "part": part, "paragraph": len(T[part]), "speaker": SPK[s], "text": t}
        rows.append(here)
        if art:
            scenes.append({"id": here["id"], "art": art}); art = None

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

# Russian rows: the same speakers, the Russian text cut without changing a letter (ru_split asserts it)
ru_split.ATTR = re.compile(ru_split.ATTR.pattern[:-1] + "|крикнул|позвал|вскрикнул|начал|бормотал)", re.I)
rurows = ru_split.build(source, rows, kinds={("III", 4): "QNQ", ("III", 10): "QNQNQ"})
dump(rurows, f"{P}_voice_script_ru.json")

V = {"NARRATOR": "Sulafat", "STRANGER": "Puck", "LUKA": "Algenib", "FEDYUSHKA": "Leda", "CIRCUS MAN": "Iapetus"}
assert {r["speaker"] for r in rows + rurows} == set(V)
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
