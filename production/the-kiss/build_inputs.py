#!/usr/bin/env python3
"""The Kiss: from source_clean.json (the Russian) and tr/kiss.txt (the English, one paragraph a line, speaker marks |R| etc., picture marks @name)
writes translation_en.json, scenes.json, the English and Russian voice scripts and the Gemini voices. The Russian text is cut, never changed."""
import json, re, sys
sys.path.insert(0, "../pipeline")
import ru_split

P = "The_Kiss"
SPK = {"N": "NARRATOR", "M": "MESSENGER", "O": "OFFICER", "S": "SECOND OFFICER", "L": "LOBYTKO", "G": "VON RABBEK", "R": "RYABOVICH",
       "Z": "MERZLYAKOV", "K": "LEBEDETSKY", "F": "SERGEANT MAJOR", "C": "COMMAND", "B": "BRIGADE GENERAL"}
source = json.load(open("source_clean.json", encoding="utf-8"))
T, rows, scenes, part, art = {}, [], [], None, None
for line in open("tr/kiss.txt", encoding="utf-8").read().split("\n"):
    if not line.strip():
        continue
    if line.startswith("== "):
        part = line[3:].strip(); T[part] = []; continue
    if line.startswith("@"):
        art = line[1:].strip(); continue
    bits = re.split(r"\|([A-Z])\|", line)
    segs = ([("N", bits[0])] if bits[0].strip() else []) + list(zip(bits[1::2], bits[2::2]))
    T[part].append(" ".join(t.strip() for _, t in segs))
    for s, t in segs:
        rows.append({"id": len(rows) + 1, "part": part, "paragraph": len(T[part]), "speaker": SPK[s], "text": t.strip()})
        if art:
            scenes.append({"id": rows[-1]["id"], "art": art}); art = None

assert list(T) == [x["part"] for x in source], list(T)
for x in source:
    assert len(T[x["part"]]) == len(x["paragraphs"]), (x["part"], len(x["paragraphs"]), len(T[x["part"]]))
    for n, (ru, en) in enumerate(zip(x["paragraphs"], T[x["part"]]), 1):
        a, b = len(ru.split()), len(en.split())
        if a > 8 and not 0.95 <= b / a <= 1.9:
            print("CHECK length", x["part"], n, a, b, ru[:50], "|", en[:50])


def where(start):
    for x in source:
        for n, t in enumerate(x["paragraphs"], 1):
            if t.startswith(start):
                return (x["part"], n)
    raise SystemExit("no paragraph " + start)


# paragraphs whose author's words after the dash have a verb that ru_split does not know
KINDS = {where(s): k for s, k in [("— Да? Вы так думаете?", "QNQ"), ("— Раббек, Граббек", "QNQ"), ("— Н-да-с", "QN"),
                                  ("— К валькам!", "QN"), ("— Странный случился", "QNQ"),
                                  ("— Чёрт знает", "QNQ"), ("— Какой же это", "QNQ"), ("— Каков?", "QNQ"), ("— А еще что?", "QN"), ("— Да, должно быть", "QN")]}
QSPK = {}
rurows = ru_split.build(source, rows, kinds=KINDS, qspk=QSPK)


def seq(rr):
    out = {}
    for r in rr:
        out.setdefault((r["part"], r["paragraph"]), []).append(r["speaker"])
    return out


a, b = seq(rows), seq(rurows)
bad = [(k, a[k], b[k]) for k in a if a[k] != b[k]]
assert not bad, bad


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

V = {"NARRATOR": "Sulafat", "RYABOVICH": "Iapetus", "LOBYTKO": "Puck", "MERZLYAKOV": "Umbriel", "VON RABBEK": "Charon", "MESSENGER": "Achird",
     "OFFICER": "Orus", "SECOND OFFICER": "Zubenelgenubi", "LEBEDETSKY": "Fenrir", "SERGEANT MAJOR": "Algenib", "COMMAND": "Alnilam", "BRIGADE GENERAL": "Gacrux"}
assert {r["speaker"] for r in rows + rurows} == set(V), set(V) ^ {r["speaker"] for r in rows}
voices = {k: {"voice": v, "style": ""} for k, v in V.items()}
dump(voices, "voices_gemini_en.json")
dump(voices, "voices_gemini.json")

W = r"[^\W\d_]+(?:[-’'][^\W\d_]+)*"
we = sum(len(re.findall(W, p)) for k in T for p in T[k])
wr = sum(len(re.findall(W, p.replace("́", ""))) for x in source for p in x["paragraphs"])
print("RU words", wr, "| EN words", we, "| about", round(we / 150), "min | rows", len(rows), len(rurows), "| scenes", len(scenes), "| pictures", len({s["art"] for s in scenes}))
cum, cw = {}, 0
for r in rows:
    cum[r["id"]] = cw; cw += len(r["text"].split())
marks = [cum[s["id"]] for s in scenes] + [cw]
print("scene minutes:", [(s["art"], round((b - a) / 150, 1)) for s, a, b in zip(scenes, marks, marks[1:])])
