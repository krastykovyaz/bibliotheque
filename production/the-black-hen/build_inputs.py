#!/usr/bin/env python3
"""The Black Hen: from raw/clean.json (the Russian) and translation_marked.txt (the English, paragraph for paragraph, with speaker marks
|A| etc. and picture marks @name) writes source_clean.json, translation_en.json, scenes.json, the English and Russian voice scripts and the
Gemini voices."""
import json, re, sys
sys.path.insert(0, "../pipeline")
import ru_split

P = "The_Black_Hen"
KEYS = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII"]
SPK = {"N": "NARRATOR", "A": "ALYOSHA", "B": "BLACKIE", "K": "KING", "T": "TEACHER", "W": "TEACHER'S WIFE", "C": "COOK", "S": "PUPILS"}
ru = json.load(open("raw/clean.json", encoding="utf-8"))
# the editor's gloss on the cook's Finnish words stays in the book text but is not read aloud
NOTE = re.compile(r" ?\[[^\]]*\]")

T, rows, scenes, part = {}, [], [], None
art = None
for line in open("translation_marked.txt", encoding="utf-8").read().split("\n"):
    if not line.strip():
        continue
    if line.startswith("== "):
        part = line[3:].strip(); T[part] = []; continue
    if line.startswith("@"):
        art = line[1:].strip(); continue
    poem = " / " in line
    bits = re.split(r"\|([NABKTWCS]|@\w+)\|", line)
    segs = ([("N", bits[0])] if bits[0] else []) + list(zip(bits[1::2], bits[2::2]))
    T[part].append(" ".join((t.strip().replace(" / ", "\n") if poem else t.strip()) for s, t in segs if t.strip()))
    n, here = len(T[part]), None
    for s, t in segs:
        if s.startswith("@"):
            art = s[1:]; continue
        t = NOTE.sub("", t.strip())
        if poem:
            t = t.replace(" / ", "\n")
        if not t:
            continue
        if here and here["speaker"] == SPK[s] and not art:
            here["text"] += " " + t; continue
        here = {"id": len(rows) + 1, "part": part, "paragraph": n, "speaker": SPK[s], "text": t}
        rows.append(here)
        if art:
            scenes.append({"id": here["id"], "art": art}); art = None
SIZES = [len(T[k]) for k in KEYS]
assert list(T) == KEYS and sum(SIZES) == len(ru), (SIZES, sum(SIZES), len(ru))

source, pos = [], 0
for k, n in zip(KEYS, SIZES):
    source.append({"part": k, "paragraphs": ru[pos:pos + n], "other_blocks": []}); pos += n

# paragraph for paragraph: a misplaced break would show as an odd length ratio
for x in source:
    for n, (r_, e_) in enumerate(zip(x["paragraphs"], T[x["part"]]), 1):
        a_, b_ = len(r_.split()), len(e_.split())
        if not (0.8 <= b_ / a_ <= 2.0) and a_ > 6:
            print("CHECK length", x["part"], n, a_, b_, r_[:50], "|", e_[:50])

def dump(o, f):
    json.dump(o, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

dump(source, "source_clean.json")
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
ru_split.ATTR = re.compile(ru_split.ATTR.pattern[:-1] + "|вскричал|прервал|начал|мыслил|кричал|был ему)", re.I)
poems = {(x["part"], n) for x in source for n, t in enumerate(x["paragraphs"], 1) if "\n" in t}
def find(start):
    return next((x["part"], n) for x in source for n, t in enumerate(x["paragraphs"], 1) if t.startswith(start))
rurows = ru_split.build(source, rows, kinds={find("— Побудь здесь немного"): "QNQN"}, whole=poems)
# the thought «Увидим, — подумал он, сдержит ли ...» has no second dash in the source, so it is cut by hand
i = next(i for i, r in enumerate(rurows) if r["text"].startswith("— подумал он, сдержит"))
head, tail = "— подумал он,", rurows[i]["text"][len("— подумал он,"):].strip()
rurows[i]["text"] = head
rurows.insert(i + 1, dict(rurows[i], speaker="ALYOSHA", text=tail))
for r in rurows:
    r["text"] = NOTE.sub("", r["text"])
for n, r in enumerate(rurows, 1):
    r["id"] = n
dump(rurows, f"{P}_voice_script_ru.json")

V = {"NARRATOR": "Sulafat", "ALYOSHA": "Puck", "BLACKIE": "Achird", "KING": "Algieba", "TEACHER": "Orus", "TEACHER'S WIFE": "Gacrux", "COOK": "Aoede", "PUPILS": "Zephyr"}
assert {r["speaker"] for r in rows + rurows} <= set(V)
voices = {k: {"voice": v, "style": ""} for k, v in V.items()}
dump(voices, "voices_gemini_en.json")
dump(voices, "voices_gemini.json")

we = sum(len(r["text"].split()) for r in rows)
print("RU words", sum(len(t.split()) for t in ru), "| EN words", we, "| about", round(we / 150), "min | rows", len(rows), len(rurows), "| scenes", len(scenes))
print({k: sum(len(t.split()) for t in T[k]) for k in KEYS})
cum, cw = {}, 0
for r in rows:
    cum[r["id"]] = cw; cw += len(r["text"].split())
cuts = [cum[s["id"]] for s in scenes] + [cw]
print("longest scene, min:", round(max(b - a for a, b in zip(cuts, cuts[1:])) / 150, 1))
