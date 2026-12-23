#!/usr/bin/env python3
"""The Nose: from source_clean.json (the Russian) and tr/*.txt (the English, one paragraph a line, speaker marks |K| etc., picture marks @name)
writes translation_en.json, scenes.json, the English and Russian voice scripts and the Gemini voices. A picture mark before a line starts a scene
at that line. RU says which exact pieces of each Russian paragraph are spoken: "K start~end" (from start to end inclusive), "K text", "K *" (all)."""
import glob, json, re

P = "The_Nose"
KEYS = ["I", "II", "III"]
SPK = {"N": "NARRATOR", "K": "KOVALYOV", "B": "BARBER", "W": "PRASKOVYA", "O": "POLICE OFFICER", "S": "THE NOSE", "C": "NEWSPAPER CLERK",
       "D": "DOCTOR", "A": "MADAME PODTOCHINA", "L": "SERVANT"}

source = json.load(open("source_clean.json", encoding="utf-8"))
T, rows, scenes, part, art = {}, [], [], None, None
for line in "\n".join(open(f, encoding="utf-8").read() for f in sorted(glob.glob("tr/*.txt"))).split("\n"):
    if not line.strip():
        continue
    if line.startswith("== "):
        part = line[3:].strip(); T.setdefault(part, []); continue
    if line.startswith("@"):
        art = line[1:].strip(); continue
    bits = re.split(r"\|([A-Z])\|", line)
    segs = [("N", bits[0])] + list(zip(bits[1::2], bits[2::2]))
    segs = [(SPK[s], t.strip()) for s, t in segs if t.strip()]
    T[part].append(" ".join(t for _, t in segs))
    for s, t in segs:
        if not re.search(r"\w", t):
            continue
        rows.append({"id": len(rows) + 1, "part": part, "paragraph": len(T[part]), "speaker": s, "text": t})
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

RU = {}
for l in open("ru_speakers.txt", encoding="utf-8").read().split("\n"):
    if l.strip():
        key, rest = l.split(" ", 1)
        part, n = key.split(".")
        RU[(part, int(n))] = [(SPK[s[0]], s[2:]) for s in rest.split(" || ")]
ru = []
for x in source:
    for n, text in enumerate(x["paragraphs"], 1):
        key = (x["part"], n)
        segs, rest = [], text
        for s, q in RU.pop(key, []):
            if q == "*":
                segs.append((s, rest)); rest = ""; continue
            a, _, b = q.partition("~")
            i = rest.index(a)
            j = rest.index(b, i) + len(b) if b else i + len(a)
            segs += [("NARRATOR", rest[:i]), (s, rest[i:j])]
            rest = rest[j:]
        segs.append(("NARRATOR", rest))
        segs = [(s, t.strip()) for s, t in segs if re.search(r"\w", t)]
        assert re.sub(r"[\s—]", "", "".join(t for _, t in segs)) == re.sub(r"[\s—]", "", text), key
        ru += [{"id": len(ru) + i, "part": x["part"], "paragraph": n, "speaker": s, "text": t} for i, (s, t) in enumerate(segs, 1)]
assert not RU, RU

# the same speakers in the same order in both languages
for x in source:
    for n in range(1, len(x["paragraphs"]) + 1):
        a = [r["speaker"] for r in rows if (r["part"], r["paragraph"]) == (x["part"], n)]
        b = [r["speaker"] for r in ru if (r["part"], r["paragraph"]) == (x["part"], n)]
        if a != b:
            print("SPEAKERS DIFFER", x["part"], n, a, b)

def dump(o, f):
    json.dump(o, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

dump(T, "translation_en.json")
dump(scenes, "scenes.json")
dump(rows, f"{P}_voice_script.json")
dump(ru, f"{P}_voice_script_ru.json")
with open(f"{P}_voice_script.md", "w", encoding="utf-8") as f:
    cur = None
    for r in rows:
        if r["part"] != cur:
            cur = r["part"]; f.write(f"\n## {cur}\n\n")
        f.write(f"**{r['speaker']}**: {r['text']}\n\n")

V = {"NARRATOR": "Sulafat", "KOVALYOV": "Puck", "BARBER": "Algenib", "PRASKOVYA": "Kore", "POLICE OFFICER": "Alnilam", "THE NOSE": "Orus",
     "NEWSPAPER CLERK": "Umbriel", "DOCTOR": "Algieba", "MADAME PODTOCHINA": "Vindemiatrix", "SERVANT": "Zubenelgenubi"}
assert {r["speaker"] for r in rows + ru} == set(V)
voices = {k: {"voice": v, "style": ""} for k, v in V.items()}
dump(voices, "voices_gemini_en.json")
dump(voices, "voices_gemini.json")

we = sum(len(t.split()) for k in KEYS for t in T[k])
wr = sum(len(p.split()) for x in source for p in x["paragraphs"])
print("paragraphs", {k: len(v) for k, v in T.items()}, "| RU words", wr, "| EN words", we, "| about", round(we / 150), "min | rows", len(rows), len(ru), "| scenes", len(scenes))
cum, cw = {}, 0
for r in rows:
    cum[r["id"]] = cw; cw += len(r["text"].split())
cuts = [cum[s["id"]] for s in scenes] + [cw]
print("scene minutes:", [(s["art"][:2], round((b - a) / 150, 1)) for s, a, b in zip(scenes, cuts, cuts[1:])])
