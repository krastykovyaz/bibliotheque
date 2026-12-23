#!/usr/bin/env python3
"""The Cave: from source_clean.json (the Russian) and tr/cave.txt (the English, one paragraph a line, speaker marks |M| etc., picture marks @name)
writes translation_en.json, scenes.json, the English and Russian voice scripts and the Gemini voices. In this story every paragraph of speech is
speech from its first word to its last, so both scripts have one row for one paragraph and the Russian text is not cut anywhere."""
import json, re

P = "The_Cave"
SPK = {"N": "NARRATOR", "M": "MARTIN", "A": "MASHA", "O": "OBERTYSHEV", "S": "SELIKHOV"}
source = json.load(open("source_clean.json", encoding="utf-8"))
T, rows, scenes, part, art = {}, [], [], None, None
for line in open("tr/cave.txt", encoding="utf-8").read().split("\n"):
    if not line.strip():
        continue
    if line.startswith("== "):
        part = line[3:].strip(); T[part] = []; continue
    if line.startswith("@"):
        art = line[1:].strip(); continue
    m = re.match(r"\|([A-Z])\|", line)
    spk, text = (m.group(1), line[m.end():]) if m else ("N", line)
    T[part].append(text.strip())
    rows.append({"id": len(rows) + 1, "part": part, "paragraph": len(T[part]), "speaker": SPK[spk], "text": text.strip()})
    if art:
        scenes.append({"id": rows[-1]["id"], "art": art}); art = None

assert list(T) == [x["part"] for x in source], list(T)
ru_texts = []
for x in source:
    assert len(T[x["part"]]) == len(x["paragraphs"]), (x["part"], len(x["paragraphs"]), len(T[x["part"]]))
    for n, (ru, en) in enumerate(zip(x["paragraphs"], T[x["part"]]), 1):
        speaker = rows[len(ru_texts)]["speaker"]
        assert ru.startswith("—") == (speaker != "NARRATOR") == en.startswith("“"), ("speech", x["part"], n)
        a, b = len(ru.split()), len(en.split())
        if a > 8 and not 0.95 <= b / a <= 1.9:
            print("CHECK length", x["part"], n, a, b, ru[:50], "|", en[:50])
        ru_texts.append(ru)
rurows = [{**r, "text": t} for r, t in zip(rows, ru_texts)]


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

V = {"NARRATOR": "Charon", "MARTIN": "Iapetus", "MASHA": "Vindemiatrix", "OBERTYSHEV": "Algenib", "SELIKHOV": "Sadachbia"}
assert {r["speaker"] for r in rows + rurows} == set(V)
voices = {k: {"voice": v, "style": ""} for k, v in V.items()}
dump(voices, "voices_gemini_en.json")
dump(voices, "voices_gemini.json")

we = sum(len(re.findall(r"[^\W\d_]+(?:[-’'][^\W\d_]+)*", p)) for k in T for p in T[k])
wr = sum(len(re.findall(r"[^\W\d_]+(?:[-’'][^\W\d_]+)*", p)) for p in ru_texts)
print("RU words", wr, "| EN words", we, "| about", round(we / 150), "min | rows", len(rows), "| scenes", len(scenes), "| pictures", len({s["art"] for s in scenes}))
cum, cw = {}, 0
for r in rows:
    cum[r["id"]] = cw; cw += len(r["text"].split())
marks = [cum[s["id"]] for s in scenes] + [cw]
print("scene minutes:", [(s["art"], round((b - a) / 150, 1)) for s, a, b in zip(scenes, marks, marks[1:])])
