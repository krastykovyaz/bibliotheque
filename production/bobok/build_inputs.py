#!/usr/bin/env python3
"""Bobok: from source_clean.json (the Russian) and tr/*.txt (the English, one paragraph a line, speaker marks |G| etc., picture marks @name) writes
translation_en.json, scenes.json, the English and Russian voice scripts and the Gemini voices. A picture mark before a line starts a scene there."""
import glob, json, re

P = "Bobok"
KEYS = ["I", "II", "III", "IV"]
SPK = {"N": "NARRATOR", "I": "IVAN IVANYCH", "M": "SEMYON ARDALYONOVICH", "F": "ACQUAINTANCE", "G": "GENERAL", "L": "LEBEZYATNIKOV",
       "S": "SHOPKEEPER", "A": "AVDOTYA IGNATYEVNA", "W": "THE SLEEPER", "Y": "YOUNG MAN", "T": "TARASEVICH", "K": "KLINEVICH", "H": "KATISH",
       "E": "ENGINEER", "V": "VOICES", "D": "DISTANT VOICE"}

source = json.load(open("source_clean.json", encoding="utf-8"))
T, rows, scenes, marks, part, art = {}, [], [], {}, None, None
for line in "\n".join(open(f, encoding="utf-8").read() for f in sorted(glob.glob("tr/*.txt"))).split("\n"):
    if not line.strip():
        continue
    if line.startswith("== "):
        part = line[3:].strip(); T[part] = []; continue
    if line.startswith("@"):
        art = line[1:].strip(); continue
    if line.startswith("§ "):
        T[part].append(line); segs = [("N", line[2:])]
    else:
        bits = re.split(r"\|([A-Z])\|", line)
        segs = ([("I", bits[0])] if bits[0] else []) + list(zip(bits[1::2], bits[2::2]))
        segs = [(s, t.strip()) for s, t in segs if t.strip()]
        T[part].append(" ".join(t for _, t in segs))
    marks[(part, len(T[part]))] = [s for s, _ in segs]
    for s, t in segs:
        rows.append({"id": len(rows) + 1, "part": part, "paragraph": len(T[part]), "speaker": SPK[s], "text": t})
        if art:
            scenes.append({"id": rows[-1]["id"], "art": art}); art = None

assert list(T) == KEYS
for x in source:
    e = T[x["part"]]
    assert len(e) == len(x["paragraphs"]), (x["part"], len(x["paragraphs"]), len(e))
    for n, (r_, e_) in enumerate(zip(x["paragraphs"], e), 1):
        assert r_.startswith("§ ") == e_.startswith("§ "), (x["part"], n)
        assert not r_.startswith("—") or e_.startswith("“"), (x["part"], n, e_[:40])
        a_, b_ = len(r_.split()), len(e_.split())
        if a_ > 6 and not (0.95 <= b_ / a_ <= 2.0):
            print("CHECK length", x["part"], n, a_, b_, r_[:60], "|", e_[:60])

# the Russian speakers: where each piece after the first begins in a paragraph with more than one voice (exact pieces of the source, in order);
# the speakers themselves are the ones marked in the English
CUT = {
    ("II", 10): ["— сказал мне"],
    ("II", 21): ["— послышался"], ("II", 23): ["— раздался", "— Наказание"], ("II", 31): ["— презрительно", "— И не смейте"],
    ("II", 40): ["— раздался"], ("II", 44): ["— заметил"], ("II", 47): ["— брезгливо", "— Оба вы"], ("II", 48): ["— сквозь"],
    ("II", 49): ["— возопил", "— барынька"], ("II", 55): ["— заговорил", "— Подождите"], ("II", 59): ["— осведомился"],
    ("II", 67): ["— закряхтел"], ("II", 69): ["— взвизгнула"], ("II", 70): ["— залепетал", "— Мне Шульц"],
    ("II", 71): ["— милостиво", "— надо утешиться"], ("II", 73): ["— мягко"], ("II", 77): ["— заметил"], ("II", 79): ["— поправил"],
    ("II", 81): ["— приятно"], ("II", 82): ["— восторженно", "— Вот если"],
    ("III", 2): ["— возвестил"], ("III", 3): ["— брезгливо"], ("III", 12): ["— с достоинством"], ("III", 14): ["— повторил"],
    ("III", 15): ["— вдруг громко", "— я вас всех"], ("III", 26): ["— плотоядно"], ("III", 28): ["— откликнулся", "— Хи-хи-хи!"],
    ("III", 29): ["— обрывисто"], ("III", 31): ["— залепетал", "— нравилась"], ("III", 32): ["— воскликнула"], ("III", 33): ["— порешил", "— я вижу"],
    ("III", 44): ["— послышались"], ("III", 45): ["— с восторгом"], ("III", 48): ["— пробасил", "— что вы"], ("III", 50): ["— закричали"],
    ("III", 51): ["— взвизгивала"], ("III", 54): ["— хихикала"], ("III", 57): ["— с твердостию"], ("III", 58): ["— в торопливом", "— ваше превосходительство, ведь"],
    ("III", 62): ["— проскандировал"], ("III", 67): ["— заревели"], ("III", 73): ["— провозгласил"], ("III", 74): ["— прокричал"],
    ("III", 75): ["— крикнул"], ("III", 77): ["— раздался"],
}
ru = []
for x in source:
    for n, p in enumerate(x["paragraphs"], 1):
        key = (x["part"], n)
        text = p[2:] if p.startswith("§ ") else p
        spk, cuts = marks[key], CUT.get(key, [])
        assert len(cuts) == len(spk) - 1, (key, spk, cuts)
        pos = [0]
        for c in cuts:
            i = text.find(c, pos[-1] + 1)
            assert i > 0, (key, c)
            pos.append(i)
        segs = [(s, text[a:b].strip()) for s, a, b in zip(spk, pos, pos[1:] + [len(text)])]
        assert re.sub(r"\s", "", "".join(t for _, t in segs)) == re.sub(r"\s", "", text), key
        ru += [{"id": len(ru) + i, "part": x["part"], "paragraph": n, "speaker": SPK[s], "text": t} for i, (s, t) in enumerate(segs, 1)]

assert [(r["part"], r["paragraph"], r["speaker"]) for r in rows] == [(r["part"], r["paragraph"], r["speaker"]) for r in ru]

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

V = {"NARRATOR": "Sulafat", "IVAN IVANYCH": "Iapetus", "SEMYON ARDALYONOVICH": "Umbriel", "ACQUAINTANCE": "Achird", "GENERAL": "Orus",
     "LEBEZYATNIKOV": "Puck", "SHOPKEEPER": "Algenib", "AVDOTYA IGNATYEVNA": "Gacrux", "THE SLEEPER": "Enceladus", "YOUNG MAN": "Zubenelgenubi",
     "TARASEVICH": "Charon", "KLINEVICH": "Algieba", "KATISH": "Leda", "ENGINEER": "Alnilam", "VOICES": "Fenrir", "DISTANT VOICE": "Rasalgethi"}
assert {r["speaker"] for r in rows + ru} == set(V)
voices = {k: {"voice": v, "style": ""} for k, v in V.items()}
dump(voices, "voices_gemini_en.json")
dump(voices, "voices_gemini.json")

we = sum(len(t.split()) for k in KEYS for t in T[k]) - sum(t.startswith("§ ") for k in KEYS for t in T[k])
wr = sum(len(p.split()) for x in source for p in x["paragraphs"]) - sum(p.startswith("§ ") for x in source for p in x["paragraphs"])
print("paragraphs", sum(map(len, T.values())), "| RU words", wr, "| EN words", we, "| about", round(we / 150), "min | rows", len(rows), len(ru), "| scenes", len(scenes))
cum, cw = {}, 0
for r in rows:
    cum[r["id"]] = cw; cw += len(r["text"].split())
cuts = [cum[s["id"]] for s in scenes] + [cw]
print("scene minutes:", [(s["art"][:2], round((b - a) / 150, 1)) for s, a, b in zip(scenes, cuts, cuts[1:])])
