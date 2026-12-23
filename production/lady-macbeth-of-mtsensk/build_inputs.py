#!/usr/bin/env python3
"""Lady Macbeth of the Mtsensk District: from source_clean.json (the Russian) and tr/*.txt (the English, one paragraph a line, with speaker
marks |K| etc. and picture marks @name) writes translation_en.json, scenes.json, the English and Russian voice scripts and the Gemini voices."""
import glob, json, re, sys
sys.path.insert(0, "../pipeline")
import ru_split

P = "Lady_Macbeth_of_Mtsensk"
KEYS = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV", "XV"]
SPK = {"N": "NARRATOR", "K": "KATERINA", "S": "SERGEI", "X": "AKSINYA", "C": "MAN", "M": "MAN", "B": "BORIS", "T": "BORIS",
       "Z": "ZINOVY", "W": "OLD WOMAN", "F": "FEDYA", "O": "SONETKA", "Q": "FIONA"}
NOTE = re.compile(r" ?\[[^\]]*\]")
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
    if text.startswith("§ "):
        segs = [("N", text[2:])]
    for s, t in segs:
        t = NOTE.sub("", t.strip())
        t = t.replace(" / ", "\n") if poem else t
        if not t:
            continue
        rows.append({"id": len(rows) + 1, "part": part, "paragraph": n, "speaker": SPK[s], "text": t})
        if art:
            scenes.append({"id": rows[-1]["id"], "art": art}); art = None

# the author's footnote on «варшлаки» stays in the reading text of both languages
k = next(i for i, t in enumerate(T["XII"]) if "capricious grace notes." in t)
T["XII"][k] = T["XII"][k].replace("capricious grace notes.", "capricious grace notes. [In the Oryol province the singers call grace notes “varshlaks”. (Author's note.)]")

assert list(T) == KEYS
for x in source:
    e = T[x["part"]]
    assert len(e) == len(x["paragraphs"]), (x["part"], len(x["paragraphs"]), len(e))
    for n, (r_, e_) in enumerate(zip(x["paragraphs"], e), 1):
        a_, b_ = len(r_.split()), len(e_.split())
        if a_ > 6 and not (0.9 <= b_ / a_ <= 1.9):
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
ru_split.ATTR = re.compile(ru_split.ATTR.pattern[:-1] + "|вскричал|вскричит|прервал|начал|кричал|восклицал|ответила|отвечает|спрашива|расспрашива|говорит|говорил|вскрикивал|сообразил|рассуждает|рассуждала|понизил|досказал|удивил|порешил|попытал|пытала|позвала|шептала|прошептал|пошутил|заговорила|жаловал|ревновал|успокоивал|оправдывал|перебила|отозвал|окликнул|осведомля|заводил|передразнил|поманил|буркнул|упрашивал|поддержал|заступал|острил|прозвенел|выговорил|проговорил|произнес|договорил|добавил|согласился|объяснял|дернула|смекали|курлычит|мурлычит|кличет|свидетельствовал|спрашивали|трунили|грозился|говорили|выговаривает|ласкался|проронила|сказала|повторила|прозвенела|цыкнули|заметил|относился|удивлял|рассказывал|ругалась|решила|одумал|пустил)", re.I)
src2 = [{"part": x["part"], "paragraphs": ["x" if p == SEP else NOTE.sub("", p[2:] if p.startswith("§ ") else p) for p in x["paragraphs"]]} for x in source]
fake = rows + [{"part": x["part"], "paragraph": n, "speaker": "NARRATOR"} for x in source for n, p in enumerate(x["paragraphs"], 1) if p == SEP]
poems = {(x["part"], n) for x in source for n, t in enumerate(x["paragraphs"], 1) if "\n" in t}
KINDS = {}
QSPK = {}
if __import__("os").path.exists("ru_overrides.py"):
    exec(open("ru_overrides.py", encoding="utf-8").read())
rurows = [r for r in ru_split.build(src2, fake, kinds=KINDS, qspk=QSPK, whole=poems) if r["text"] != "x"]
for n, r in enumerate(rurows, 1):
    r["id"] = n
dump(rurows, f"{P}_voice_script_ru.json")

V = {"NARRATOR": "Sulafat", "KATERINA": "Kore", "SERGEI": "Puck", "AKSINYA": "Aoede", "MAN": "Zubenelgenubi", "BORIS": "Algenib",
     "ZINOVY": "Orus", "OLD WOMAN": "Gacrux", "FEDYA": "Leda", "SONETKA": "Zephyr", "FIONA": "Callirrhoe"}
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
print("longest scenes, min:", sorted(gaps, reverse=True)[:6])
print("part minutes:", {k: round((list(start.values())[i + 1] if i < 14 else cw) / 150 - start[k] / 150, 1) for i, k in enumerate(KEYS)})
