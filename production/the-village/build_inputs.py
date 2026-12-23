#!/usr/bin/env python3
"""The Village: from source_clean.json (the Russian) and tr/*.txt (the English, one paragraph a line, speaker marks |T| etc., picture marks @name,
verse lines "~ first line / second line") writes translation_en.json, scenes.json, the English and Russian voice scripts and the Gemini voices."""
import glob, json, os, re, sys
sys.path.insert(0, "../pipeline")
import ru_split

P = "The_Village"
KEYS = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII", "XVIII"]
SPK = {"N": "NARRATOR", "T": "TIKHON", "K": "KUZMA", "B": "BALASHKIN", "M": "BRIDE", "S": "GREY", "D": "DENISKA", "Y": "YAKOV",
       "R": "RODKA", "H": "NASTASYA", "P": "PEASANT", "W": "WOMAN", "O": "OLD MAN", "C": "CHILD", "G": "MAN"}
ALIAS = {}                                      # picture name used in tr/ -> picture that is shown instead
if os.path.exists("art_alias.json"):
    ALIAS = json.load(open("art_alias.json"))

# more changes of picture inside long scenes, "part.paragraph picture" (a picture about every 2-4 minutes)
EXTRA = dict(x.split() for x in """II.7 03_peddlers, II.23 07_monastery, III.22 11_dry_village, IV.8 40_stars_yard, IV.36 20_town, IV.53 19_tavern, V.15 29_lamp_letter,
VI.37 05_room, VI.47 25_photos, VII.5 04_inn, VII.34 31_suburb_old, VII.48 09_road, VIII.18 04_inn, VIII.48 24_farmyard, VIII.71 32_station_halt, VIII.136 05_room,
X.23 31_suburb, XI.7 32_station_halt, XI.31 09_road, XI.49 11_dry_village, XI.55 15_manor, XII.40 40_stars_orchard, XII.44 18_candle_talk, XII.57 39_shanty,
XIV.9 45_odnodvorka, XIV.21 54_dusk_snow, XIV.47 13_barns, XIV.58 48_grey_hut, XV.22 49_winter_room, XV.33 54_dusk_snow, XVI.7 53_frost_road, XVI.15 52_ivanushka,
XVII.39 59_newspaper, XVII.52 05_room, XVII.67 54_dusk_snow, XVIII.25 18_kitchen_tale""".split(","))

source = json.load(open("source_clean.json", encoding="utf-8"))
T, rows, scenes, part, art, last = {}, [], [], None, None, None
for line in "\n".join(open(f, encoding="utf-8").read() for f in sorted(glob.glob("tr/*.txt"))).split("\n"):
    if not line.strip():
        continue
    if line.startswith("== "):
        part = line[3:].strip(); T[part] = []; continue
    if line.startswith("@"):
        art = ALIAS.get(line[1:].strip(), line[1:].strip()); continue
    if line.startswith("~ "):
        verse = [v.strip() for v in re.split(r" /(?: |$)", line[2:].strip()) if v.strip()]
        text = "\n".join(verse) + ("\n" if len(verse) == 1 else "")
        segs = [("N", text)]
    else:
        bits = re.split(r"\|([A-Z])\|", line)
        segs = ([("N", bits[0])] if bits[0].strip() else []) + list(zip(bits[1::2], bits[2::2]))
        text = " ".join(t.strip() for _, t in segs if t.strip())
    T[part].append(text)
    art = EXTRA.get(f"{part}.{len(T[part])}", art)
    for s, t in segs:
        if not t.strip():
            continue
        rows.append({"id": len(rows) + 1, "part": part, "paragraph": len(T[part]), "speaker": SPK[s], "text": t.strip()})
        if art:
            if art != last:
                scenes.append({"id": rows[-1]["id"], "art": art}); last = art
            art = None

assert list(T) == KEYS, list(T)
for x in source:
    e = T[x["part"]]
    assert len(e) == len(x["paragraphs"]), (x["part"], len(x["paragraphs"]), len(e))
    for n, (r_, e_) in enumerate(zip(x["paragraphs"], e), 1):
        assert ("\n" in r_) == ("\n" in e_), ("verse", x["part"], n)
        a_, b_ = len(r_.split()), len(e_.split())
        if a_ > 8 and not (0.95 <= b_ / a_ <= 1.9):
            print("CHECK length", x["part"], n, a_, b_, r_[:50], "|", e_[:50])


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


# ---------- Russian rows: the same speakers, the Russian text cut without changing a letter (ru_split asserts it) ----------
END = ".,!?…:;»"
SPEECH, NARR = {"\0"}, {"\0"}                  # filled by ru_overrides.py


def cut_dash(text):
    """Speech and author's words by punctuation: the author's words are a piece after "[,.!?…] —" that starts with a small letter; speech starts
    again after a piece of the author's words that ends with punctuation."""
    idx = [m.start() for m in re.finditer("—", text) if m.start() > 0]
    bounds = [0] + idx + [len(text)]
    out = []
    for i, (a, b) in enumerate(zip(bounds, bounds[1:])):
        p = text[a:b]
        if i == 0:
            kind = "Q"
        else:
            prev_kind, prev = out[-1]
            ends = prev.rstrip()[-1:] in END
            if prev_kind == "Q":
                body = p.lstrip("— ")
                kind = "N" if ends and body[:1].islower() else "Q"
            else:
                kind = "Q" if ends else "N"
        if p.startswith(tuple(SPEECH)):
            kind = "Q"
        elif p.startswith(tuple(NARR)):
            kind = "N"
        out.append((kind, p))
    return out


def cut(text):
    if text.startswith("—"):
        return cut_dash(text)
    m = re.search(r":\s*(?=—)", text)
    if m:                                       # "He said: — Speech"
        return ru_split.cut_guillemets(text[:m.end()]) + cut_dash(text[m.end():])
    return ru_split.cut_guillemets(text)


ru_split.cut_dash, ru_split.cut = cut_dash, cut
KINDS, QSPK, FORCE = {}, {}, {}
if os.path.exists("ru_overrides.py"):
    exec(open("ru_overrides.py", encoding="utf-8").read())

by = {}
for r in rows:
    by.setdefault((r["part"], r["paragraph"]), []).append(r["speaker"])
poems = {(x["part"], n) for x in source for n, t in enumerate(x["paragraphs"], 1) if "\n" in t}
problems = []
for x in source:
    for n, text in enumerate(x["paragraphs"], 1):
        key = (x["part"], n)
        seq = [s for s in by[key] if s != "NARRATOR"]
        if key in FORCE or key in poems:
            continue
        if not seq:
            if text.startswith("—"):
                problems.append((key, "dash speech but narrator only in EN", text[:80]))
            continue
        pieces = cut(text)
        if key in KINDS:
            pieces = [(k, t) for k, (_, t) in zip(KINDS[key], pieces)]
        merged = []
        for k, t in pieces:
            if merged and (not any(c.isalnum() for c in t) or (merged[-1][0] == k and key not in QSPK)):
                merged[-1] = (merged[-1][0], merged[-1][1] + t)
            else:
                merged.append((k, t))
        nq = sum(k == "Q" for k, _ in merged)
        if key in QSPK:
            continue
        if nq != len(seq):
            if len(set(seq)) > 1 or nq == 0:
                problems.append((key, f"{nq} RU speech pieces, EN {seq}", " | ".join(k + ":" + t for k, t in merged)))
                FORCE[key] = None
        elif len(set(seq)) > 1:
            QSPK[key] = seq
for p in problems:
    print("RU", p)

# FORCE[(part, n)] = [(speaker, exact beginning of the piece), ...]: a hand cut; None = not yet decided (the narrator reads it)
src2 = [{"part": x["part"], "paragraphs": list(x["paragraphs"])} for x in source]
fake = [r for r in rows if (r["part"], r["paragraph"]) not in FORCE] + [{"part": k[0], "paragraph": k[1], "speaker": "NARRATOR"} for k in FORCE]
rurows = ru_split.build(src2, fake, kinds=KINDS, qspk=QSPK, whole=poems)
text_of = {(x["part"], n): t for x in source for n, t in enumerate(x["paragraphs"], 1)}
for key, cuts_ in FORCE.items():
    if not cuts_:
        continue
    t = text_of[key]
    pos = [t.index(b) for _, b in cuts_]
    assert pos[0] == 0 and pos == sorted(pos), key
    new = [{"part": key[0], "paragraph": key[1], "speaker": s, "text": t[a:b].strip()}
           for (s, _), a, b in zip(cuts_, pos, pos[1:] + [len(t)])]
    i = next(i for i, r in enumerate(rurows) if (r["part"], r["paragraph"]) == key)
    rurows = rurows[:i] + new + [r for r in rurows[i:] if (r["part"], r["paragraph"]) != key]
for n, r in enumerate(rurows, 1):
    r["id"] = n
rurows = [{"id": r["id"], "part": r["part"], "paragraph": r["paragraph"], "speaker": r["speaker"], "text": r["text"]} for r in rurows]
assert ru_split.norm("".join(r["text"] for r in rurows)) == ru_split.norm("".join(text_of.values()))
dump(rurows, f"{P}_voice_script_ru.json")

V = {"NARRATOR": "Sulafat", "TIKHON": "Algenib", "KUZMA": "Orus", "BALASHKIN": "Zubenelgenubi", "BRIDE": "Aoede", "GREY": "Charon",
     "DENISKA": "Puck", "YAKOV": "Fenrir", "RODKA": "Iapetus", "NASTASYA": "Kore", "PEASANT": "Umbriel", "WOMAN": "Callirrhoe",
     "OLD MAN": "Gacrux", "CHILD": "Leda", "MAN": "Achird"}
assert {r["speaker"] for r in rows + rurows} <= set(V)
voices = {k: {"voice": v, "style": ""} for k, v in V.items()}
dump(voices, "voices_gemini_en.json")
dump(voices, "voices_gemini.json")

we = sum(len(t.split()) for k in KEYS for t in T[k])
wr = sum(len(re.findall(r"[^\W\d_]+(?:[-’'][^\W\d_]+)*", p.replace("́", ""))) for x in source for p in x["paragraphs"])
print("RU words", wr, "| EN words", we, "| about", round(we / 150), "min | rows", len(rows), len(rurows), "| scenes", len(scenes),
      "| pictures used", len({s["art"] for s in scenes}))
cum, cw, start = {}, 0, {}
for r in rows:
    cum[r["id"]] = cw; start.setdefault(r["part"], cw); cw += len(r["text"].split())
marks = [cum[s["id"]] for s in scenes] + [cw]
gaps = [(round((b - a) / 150, 1), s["art"]) for s, a, b in zip(scenes, marks, marks[1:])]
print("longest scenes, min:", sorted(gaps, reverse=True)[:10])
ends = list(start.values())[1:] + [cw]
mins = {k: round((e - start[k]) / 150, 1) for k, e in zip(KEYS, ends)}
print("part minutes:", mins)
print("episode minutes:", [round(sum(mins[k] for k in KEYS[i:i + 3]), 1) for i in range(0, 18, 3)])
