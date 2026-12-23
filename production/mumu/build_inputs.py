#!/usr/bin/env python3
"""Mumu: from source_clean.json (the Russian) and tr/en_*.txt (the English, one paragraph a line, speaker marks |N| |G| etc., picture marks
@name) writes translation_en.json, scenes.json, the English and Russian voice scripts and the Gemini voices.
A picture mark in the middle of a paragraph starts a new video scene there. The rows from that point carry the paragraph number plus a tenth
(16, 16.1, 16.2 ...), in both scripts, so that the Russian video changes pictures at the same sentence (book.map_scene_ids works by paragraph)."""
import glob, json, re, sys
sys.path.insert(0, "../pipeline")
import ru_split

P = "Mumu"
KEYS = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"]
SPK = {"N": "NARRATOR", "M": "MISTRESS", "G": "GAVRILA", "K": "KAPITON", "T": "TATYANA", "C": "COMPANION", "S": "STEPAN", "V": "SERVANTS"}
# where the Russian sentence starts that goes with a picture mark placed inside an English paragraph
ANCHOR = {"49_chores": "Дела у него было немного", "03_yard": "Зато никогда немой", "02_plough": "Одаренный необычайной силой", "04_geese": "Вообще Герасим был нрава", "05_room": "Ему отвели над кухней",
          "08_gingerbread": "Вот однажды пробиралась", "09_table": "Однажды за обедом", "14_council": "Дворецкий возвратился к себе в комнату",
          "15_gate": "Герасим сидел на тумбочке", "17_alone": "Целые сутки не выходил", "20_milk": "Осторожно откинув армяк",
          "22_watch": "Ночью она не спала", "24_parlour": "Степан принес ее в гостиную", "30_return": "Настала ночь, лунная",
          "31_hidden": "Герасим уже прежде догадался", "32_barking": "Муму навострила уши", "48_drops": "В это самое время барыня",
          "41_water": "Герасим ничего не слыхал", "44_nightfields": "Только что наступившая летняя ночь"}
MAXROW = 1800           # a longer row is cut at a sentence end (easier for the voice)
source = json.load(open("source_clean.json", encoding="utf-8"))


def dump(o, f):
    json.dump(o, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


T, rows, scenes, part, art = {}, [], [], None, None
splits = {}      # (part, n) -> [picture names of the marks inside the paragraph]
for line in "\n".join(open(f, encoding="utf-8").read() for f in sorted(glob.glob("tr/en_*.txt"))).split("\n"):
    if not line.strip():
        continue
    if line.startswith("== "):
        part = line[3:].strip(); T[part] = []; continue
    if re.fullmatch(r"@\d\d_[a-z]+", line):
        art = line[1:]; continue
    bits = re.split(r"(\|[NMGKTCSV]\||@\d\d_[a-z]+)", line)
    spk, segs = "N", []
    for b in bits:
        if re.fullmatch(r"\|[NMGKTCSV]\|", b):
            spk = b[1]
        elif b.startswith("@"):
            segs.append(("@", b[1:]))
        elif b.strip():
            segs.append((spk, b.strip()))
    T[part].append(" ".join(t for s, t in segs if s != "@"))
    n, sub, here, said = len(T[part]), 0, None, False
    for s, t in segs:
        if s == "@":
            art, here = t, None
            if said:
                sub += 1
                splits.setdefault((part, n), []).append(t)
            continue
        said = True
        if here and here["speaker"] == SPK[s]:
            here["text"] += " " + t; continue
        here = {"id": 0, "part": part, "paragraph": n + sub / 10 if sub else n, "speaker": SPK[s], "text": t}
        rows.append(here)
        if art:
            scenes.append({"row": here, "art": art}); art = None

assert list(T) == KEYS, list(T)
for x in source:
    e = T[x["part"]]
    assert len(e) == len(x["paragraphs"]), (x["part"], len(x["paragraphs"]), len(e))
    for n, (r_, e_) in enumerate(zip(x["paragraphs"], e), 1):
        a_, b_ = len(r_.split()), len(e_.split())
        if a_ > 8 and not (1.0 <= b_ / a_ <= 1.95):
            print("CHECK length", x["part"], n, a_, b_, r_[:50], "|", e_[:50])

# ---- the Russian, cut into the same pieces (not a letter changed: ru_split asserts it)
pseudo, keymap = [], {}
for x in source:
    ps = []
    for n, text in enumerate(x["paragraphs"], 1):
        cuts = [0]
        for name in splits.get((x["part"], n), []):
            assert text.count(ANCHOR[name]) == 1, (name, text.count(ANCHOR[name]))
            cuts.append(text.index(ANCHOR[name]))
        assert cuts == sorted(cuts)
        for k, (a, b) in enumerate(zip(cuts, cuts[1:] + [len(text)])):
            ps.append(text[a:b].strip())
            keymap[(x["part"], len(ps))] = n + k / 10 if k else n
    pseudo.append({"part": x["part"], "paragraphs": ps})
back = {(p, v): m for (p, m), v in keymap.items()}
en_pseudo = [{**r, "paragraph": back[(r["part"], r["paragraph"])]} for r in rows]


def ps_key(part, n, sub=0):
    return (part, back[(part, n + sub / 10 if sub else n)])


ru_split.ATTR = re.compile(ru_split.ATTR.pattern[:-1] + "|крикнул|начал|прервал|заговорила|решила|произнес|прибавила|простонала|пролепетала|пробормотала|кричал|заметили|повторили|пропищала|воскликнула|твердили|закричала|промолвила|отвечал|замахал|толкуют|повторил)", re.I)
KINDS, QSPK = {}, {}
exec(open("ru_overrides.py", encoding="utf-8").read())
rurows = ru_split.build(pseudo, en_pseudo, kinds=KINDS, qspk=QSPK)
# author's words that ru_split leaves inside a speech piece (or speech inside the author's words): cut again by hand, the letters untouched
for key, speaker, marks in RECUT:
    i, text = next((i, r["text"]) for i, r in enumerate(rurows) if (r["part"], r["paragraph"]) == key and marks[0][1] in r["text"])
    assert all(m in text for _, m in marks), (key, text, marks)
    at = [text.index(m) for _, m in marks]
    head = [(speaker, text[:at[0]])] if at[0] else []
    pieces = head + [(sp, text[a:b]) for (sp, _), a, b in zip(marks, at, at[1:] + [len(text)])]
    rurows[i:i + 1] = [dict(rurows[i], speaker=sp, text=t.strip()) for sp, t in pieces if t.strip()]
for r in rurows:
    r["paragraph"] = keymap[(r["part"], r["paragraph"])]


def shape(rs, key):
    s = "".join("N" if r["speaker"] == "NARRATOR" else "Q" for r in rs if (r["part"], r["paragraph"]) == key)
    return re.sub(r"(.)\1+", r"\1", s)


for key in dict.fromkeys((r["part"], r["paragraph"]) for r in rows):
    if shape(rows, key) != shape(rurows, key):
        print("SHAPE", key, "pseudo", back[key], "en", shape(rows, key), "ru", shape(rurows, key),
              [r["speaker"][:2] + ":" + r["text"][:25] for r in rurows if (r["part"], r["paragraph"]) == key])


def cut_long(rs):
    out = []
    for r in rs:
        text, bits = r["text"], []
        while len(text) > MAXROW:
            ends = [m.end() for m in re.finditer(r"[.!?…][”»\"]?\s+(?=[A-ZА-ЯЁ“«(])", text[:MAXROW])]
            if not ends:
                break
            bits.append(text[:ends[-1]].strip()); text = text[ends[-1]:]
        bits.append(text)
        for i, b in enumerate(bits):
            out.append(r if i == 0 else dict(r, text=b))
            if i == 0:
                first = r
        if len(bits) > 1:
            first["text"] = bits[0]
    for i, r in enumerate(out, 1):
        r["id"] = i
    return out


rows = cut_long(rows)
rurows = cut_long(rurows)
squash = lambda s: "".join(s.split())
assert squash("".join(r["text"] for r in rows)) == squash("".join(t for k in KEYS for t in T[k]))
assert squash("".join(r["text"] for r in rurows)) == squash("".join(p for x in source for p in x["paragraphs"]))
scenes = [{"id": s["row"]["id"], "art": s["art"]} for s in scenes]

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

V = {"NARRATOR": "Sulafat", "MISTRESS": "Gacrux", "GAVRILA": "Charon", "KAPITON": "Puck", "TATYANA": "Leda", "COMPANION": "Despina",
     "STEPAN": "Fenrir", "SERVANTS": "Umbriel"}
assert {r["speaker"] for r in rows} == set(V) == {r["speaker"] for r in rurows}
voices = {k: {"voice": v, "style": ""} for k, v in V.items()}
dump(voices, "voices_gemini_en.json")
dump(voices, "voices_gemini.json")

# every scene must start on its own Russian row too
sys.path.insert(0, "../pipeline")
import book
mapped = book.map_scene_ids(scenes, rows, rurows)
assert len({m["id"] for m in mapped}) == len(mapped), "two scenes on one Russian row"

we = sum(len(t.split()) for k in KEYS for t in T[k])
print("RU words", sum(len(t.split()) for x in source for t in x["paragraphs"]), "| EN words", we, "| about", round(we / 150), "min | rows", len(rows), len(rurows), "| scenes", len(scenes))
print({k: (len(T[k]), sum(len(t.split()) for t in T[k])) for k in KEYS})
cum, cw = {}, 0
for r in rows:
    cum[r["id"]] = cw; cw += len(r["text"].split())
cuts = [cum[s["id"]] for s in scenes] + [cw]
for s, a, b in zip(scenes, cuts, cuts[1:]):
    if b - a > 280:
        print("long scene", s["art"], s["id"], round((b - a) / 150, 1), "min")
print("longest row", max(len(r["text"]) for r in rows), max(len(r["text"]) for r in rurows))
