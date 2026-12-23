#!/usr/bin/env python3
"""Old Izergil: from source_clean.json (the Russian) and tr/izergil.txt (the English, one paragraph a line; speaker marks |I| etc., where one
paragraph has several; picture marks @name; " // " cuts a very long paragraph into two voice rows so that the picture can change there)
writes translation_en.json, scenes.json, the English and Russian voice scripts and the Gemini voices. The Russian text is only cut, never changed.
The rows' "paragraph" numbers count voice paragraphs (a cut paragraph counts twice), the same in both scripts."""
import json, re

P = "Old_Izergil"
SPK = {"N": "NARRATOR", "I": "IZERGIL", "P": "PEOPLE", "S": "WISE MAN", "L": "LARRA", "D": "DANKO"}
# where the Russian paragraph is cut: the first words of every piece after the first one, per (part, paragraph of source_clean.json)
CUTS = {("I", 6): ["— кивнув"], ("I", 36): ["— спросил так"], ("I", 37): ["— сказал мудрец"], ("I", 41): ["— сказали ему"],
        ("I", 50): ["— с радостью"], ("II", 1): ["— спросила Изергиль"], ("II", 8): ["В то время гуцулы"], ("II", 23): ["Я тогда любила"],
        ("II", 28): ["Тогда я бросилась к амбару", "Но вот мы вышли на луг"], ("II", 33): ["— спросила меня"], ("III", 6): ["— сказали они"],
        ("III", 12): ["— сказали они", "— ничтожный"], ("III", 13): ["— крикнул Данко", "— Во мне"], ("III", 15): ["— ревели"],
        ("III", 18): ["— сильнее грома"], ("III", 21): ["— крикнул Данко"]}

source = json.load(open("source_clean.json", encoding="utf-8"))
T, rows, scenes, part, art, voicepar = {}, [], [], None, None, 0
rurows = []
SRC = {x["part"]: x["paragraphs"] for x in source}


def row(part, par, speaker, text):
    return {"id": 0, "part": part, "paragraph": par, "speaker": speaker, "text": text}


for line in open("tr/izergil.txt", encoding="utf-8").read().split("\n"):
    if not line.strip():
        continue
    if line.startswith("== "):
        part = line[3:].strip(); T[part] = []; voicepar = 0; continue
    if line.startswith("@"):
        art = line[1:].strip(); continue
    n = len(T[part]) + 1
    en, speakers, joined = [], [], []
    for chunk in line.split(" // "):
        voicepar += 1
        m = re.match(r"@(\S+) ", chunk)
        if m:
            art, chunk = m.group(1), chunk[m.end():]
        if not chunk.startswith("|"):
            chunk = "|N|" + chunk
        bits = re.split(r"\|([A-Z])\|", chunk)[1:]
        for k, t in zip(bits[::2], bits[1::2]):
            en.append(row(part, voicepar, SPK[k], t.strip()))
            speakers.append(SPK[k]); joined.append(t.strip())
            if art:
                scenes.append({"id": len(rows) + len(en), "art": art}); art = None
    T[part].append(" ".join(joined))
    ru = SRC[part][n - 1]
    marks = CUTS.get((part, n), [])
    assert len(marks) == len(en) - 1, ("cuts", part, n, len(en), ru[:60])
    pos = [0]
    for mk in marks:
        p = ru.find(mk, pos[-1] + 1)
        assert p > 0, ("not found", part, n, mk)
        pos.append(p)
    pieces = [ru[a:b].strip() for a, b in zip(pos, pos[1:] + [len(ru)])]
    assert "".join("".join(pieces).split()) == "".join(ru.split())
    for r, t in zip(en, pieces):
        rows.append(r); rurows.append({**r, "text": t})
    a, b = len(ru.split()), len(T[part][-1].split())
    if a > 8 and not 1.0 <= b / a <= 1.75:
        print("CHECK length", part, n, a, b, ru[:50])

for i, (a, b) in enumerate(zip(rows, rurows), 1):
    a["id"] = b["id"] = i
assert list(T) == [x["part"] for x in source], list(T)
for x in source:
    assert len(T[x["part"]]) == len(x["paragraphs"]), (x["part"], len(x["paragraphs"]), len(T[x["part"]]))


def dump(o, f):
    json.dump(o, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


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

V = {"NARRATOR": "Iapetus", "IZERGIL": "Gacrux", "PEOPLE": "Algenib", "WISE MAN": "Charon", "LARRA": "Alnilam", "DANKO": "Orus"}
assert {r["speaker"] for r in rows + rurows} == set(V)
voices = {k: {"voice": v, "style": ""} for k, v in V.items()}
dump(voices, "voices_gemini_en.json")
dump(voices, "voices_gemini.json")

W = r"[^\W\d_]+(?:[-’'][^\W\d_]+)*"
we = sum(len(re.findall(W, p)) for k in T for p in T[k])
wr = sum(len(re.findall(W, p)) for x in source for p in x["paragraphs"])
print("RU words", wr, "| EN words", we, "| about", round(we / 150), "min | rows", len(rows), "| scenes", len(scenes), "| pictures", len({s["art"] for s in scenes}))
print("paragraphs", {k: len(v) for k, v in T.items()}, "| speakers", {s: sum(r["speaker"] == s for r in rows) for s in V})
cum, cw = {}, 0
for r in rows:
    cum[r["id"]] = cw; cw += len(r["text"].split())
marks = [cum[s["id"]] for s in scenes] + [cw]
print("scene minutes:", [(s["art"], round((b - a) / 150, 1)) for s, a, b in zip(scenes, marks, marks[1:])])
