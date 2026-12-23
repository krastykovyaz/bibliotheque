#!/usr/bin/env python3
"""Chelkash: from source_clean.json (the Russian) and tr/*.txt (the English, one paragraph a line, speaker marks |C| etc., picture marks @name)
writes translation_en.json, scenes.json, the English and Russian voice scripts and the Gemini voices."""
import glob, json, os, re, sys
sys.path.insert(0, "../pipeline")
import ru_split

P = "Chelkash"
KEYS = ["I", "II", "III"]
SPK = {"N": "NARRATOR", "C": "CHELKASH", "G": "GAVRILA", "S": "SEMYONYCH", "M": "DOCKER", "D": "DOCKER", "W": "GUARD", "K": "GREEK SAILOR"}
SEP = "§ ⁂"

source = json.load(open("source_clean.json", encoding="utf-8"))
T, rows, scenes, part, art = {}, [], [], None, None
for line in "\n".join(open(f, encoding="utf-8").read() for f in sorted(glob.glob("tr/*.txt"))).split("\n"):
    if not line.strip():
        continue
    if line.startswith("== "):
        part = line[3:].strip(); T[part] = []; continue
    if line.startswith("@"):
        art = line[1:].strip(); continue
    poem = " / " in line
    bits = re.split(r"\|([A-Z])\|", line)
    segs = ([("N", bits[0])] if bits[0] else []) + list(zip(bits[1::2], bits[2::2]))
    text = " ".join(t.strip() for _, t in segs if t.strip())
    text = text.replace(" / ", "\n") if poem else text
    T[part].append(text)
    n = len(T[part])
    if text == SEP:
        continue
    for s, t in segs:
        t = t.strip()
        if poem:
            t = t.replace(" / ", "\n")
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
ru_split.ATTR = re.compile(ru_split.ATTR.pattern[:-1] + "|перевалился|кричал|кричит|ответила|поздоровался|стоял на своем|махнул|переспросил|заработ|протянул|вздохнул|спрашива|говорит|говорил|молвил|"
                           "начал|лепетал|шипел|шептал|прошептал|шепнул|донеслось|раздал|проворчал|выдохнул|усмехаясь|улыбаясь|скомандовал|взревел|рявкнул|визжал|хрипел|процедил|подтвердил|"
                           "кивнул|прервал|оборвал|остановил|обратился|толкнул|улыбнулся|продолжал|сознался|добавил|крикнул|хрипло|ворчал|вскрикнул|плюнул|оробел|сурово|насмешливо|презрительно|"
                           "уверенно|робко|скорбно|слезливо|холодно|ласково|тихо|спокойно|грозно|чуть слышно|внушительно|кратко|коротко|заговорил|закончил)", re.I)
sepl = [{"part": x["part"], "paragraph": n, "speaker": "NARRATOR"} for x in source for n, p in enumerate(x["paragraphs"], 1) if p == SEP]
src2 = [{"part": x["part"], "paragraphs": ["x" if p == SEP else p for p in x["paragraphs"]]} for x in source]
poems = {(x["part"], n) for x in source for n, t in enumerate(x["paragraphs"], 1) if "\n" in t}
KINDS, QSPK = {}, {}
if os.path.exists("ru_overrides.py"):
    exec(open("ru_overrides.py", encoding="utf-8").read())
rurows = [r for r in ru_split.build(src2, rows + sepl, kinds=KINDS, qspk=QSPK, whole=poems) if r["text"] != "x"]
# III.74: the author's words follow Gavrila's speech without a dash
k = next(i for i, r in enumerate(rurows) if (r["part"], r["paragraph"]) == ("III", 74))
said, told = rurows[k]["text"].split(" Челкаш сунул ")
rurows[k:k + 1] = [dict(rurows[k], text=said), dict(rurows[k], speaker="NARRATOR", text="Челкаш сунул " + told)]
for n, r in enumerate(rurows, 1):
    r["id"] = n
dump(rurows, f"{P}_voice_script_ru.json")


def shape(rs, key):
    """The order of narrator (N) and character (Q) pieces of a paragraph, repeats joined."""
    s = "".join("N" if r["speaker"] == "NARRATOR" else "Q" for r in rs if (r["part"], r["paragraph"]) == key)
    return re.sub(r"(.)\1+", r"\1", s)


for key in dict.fromkeys((r["part"], r["paragraph"]) for r in rows):
    if shape(rows, key) != shape(rurows, key):
        print("SHAPE", key, shape(rows, key), shape(rurows, key), [(r["speaker"][:1], r["text"][:50]) for r in rurows if (r["part"], r["paragraph"]) == key])

V = {"NARRATOR": "Sulafat", "CHELKASH": "Algenib", "GAVRILA": "Puck", "SEMYONYCH": "Orus", "DOCKER": "Zubenelgenubi", "GUARD": "Alnilam",
     "GREEK SAILOR": "Umbriel"}
assert {r["speaker"] for r in rows + rurows} == set(V)
voices = {k: {"voice": v, "style": ""} for k, v in V.items()}
dump(voices, "voices_gemini_en.json")
dump(voices, "voices_gemini.json")

we = sum(len(t.split()) for k in KEYS for t in T[k] if t != SEP)
wr = sum(len(p.split()) for x in source for p in x["paragraphs"] if p != SEP)
print("RU words", wr, "| EN words", we, "| about", round(we / 150), "min | rows", len(rows), len(rurows), "| scenes", len(scenes))
cw, cum = 0, {}
for r in rows:
    cum[r["id"]] = cw; cw += len(r["text"].split())
cuts = [cum[s["id"]] for s in scenes] + [cw]
gaps = [(round((b - a) / 150, 1), s["art"]) for s, a, b in zip(scenes, cuts, cuts[1:])]
print("scene minutes:", gaps)
pm = {}
for r in rows:
    pm[r["part"]] = pm.get(r["part"], 0) + len(r["text"].split()) / 150
print("part minutes:", {k: round(v, 1) for k, v in pm.items()})
cut = next(r["id"] for r in rows if (r["part"], r["paragraph"]) == ("II", 56))
print("episode 1 minutes:", round(cum[cut] / 150, 1), "episode 2:", round((cw - cum[cut]) / 150, 1))
