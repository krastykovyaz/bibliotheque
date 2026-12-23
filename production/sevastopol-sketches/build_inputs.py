#!/usr/bin/env python3
"""Sevastopol Sketches: from source_clean.json (the Russian) and tr/*.txt (the English: "== KEY | English title | Русское название" opens a part, then one line per Russian
paragraph in the order of the Russian; "@name" before a line starts a picture there, "#ART name | description", "#GLOSS term | text", "#CAST NAME | who";
"|NAME|" switches the speaker, text before the first mark is the narrator's, "|N|" is the narrator again) writes translation_en.json, scenes.json, meta.json,
the English and the Russian voice scripts and (only when missing or incomplete) the Gemini voice tables.
The Russian text is only cut into rows, never changed. Hand-set voices in voices_gemini*.json are never overwritten: a speaker already there keeps its entry."""
import glob, json, os, re, sys
sys.path.insert(0, "../pipeline")
sys.dont_write_bytecode = True
import ru_split

P = "Sevastopol_Sketches"
VOICES = {  # speaker -> Gemini voice
    "NARRATOR": "Charon", "MIKHAILOV": "Orus", "PRASKUKHIN": "Puck", "KALUGIN": "Algenib", "GALTSIN": "Rasalgethi", "PEST": "Fenrir", "ZHVADCHEVSKY": "Sadachbia",
    "NEFERDOV": "Alnilam", "NEPSHITSHETSKY": "Umbriel", "KOZELTSOV": "Iapetus", "VOLODYA": "Achird", "KRAUT": "Sadaltager", "VLANG": "Zephyr", "NIKOLAYEV": "Zubenelgenubi",
    "NIKITA": "Zubenelgenubi", "DYADENKO": "Enceladus", "CHERNOVITSKY": "Algieba", "VASIN": "Schedar", "MELNIKOV": "Orus", "SOLDIER": "Alnilam", "SOLDIERS": "Schedar",
    "SAILOR": "Rasalgethi", "SAILORS": "Schedar", "OLD_SAILOR": "Zubenelgenubi", "OFFICER": "Algenib", "WOMAN": "Gacrux", "GIRL": "Leda", "BOY": "Puck", "SISTER": "Kore",
    "ELDER_SISTER": "Vindemiatrix", "HOSTESS": "Laomedeia", "DOCTOR": "Umbriel", "FRENCH": "Achernar", "NAPOLEON": "Sulafat", "KORNILOV": "Algieba", "MIDSHIPMAN": "Fenrir",
    "SENTRY": "Alnilam", "WOUNDED": "Achird", "ADJUTANT": "Puck", "CAPTAIN": "Iapetus", "COLONEL": "Rasalgethi", "GENERAL": "Algieba", "MAJOR": "Enceladus",
    "ENSIGN": "Achird", "IGNATYEV": "Sadachbia", "LISINKOVSKY": "Fenrir", "ORDERLY": "Zubenelgenubi", "DOLZHNIKOV": "Alnilam", "FEDERSON": "Zephyr", "OLD_SOLDIER": "Schedar",
    "ONE_ARMED": "Orus", "P_OFFICER": "Sadaltager", "SENIOR_OFFICER": "Rasalgethi", "STATIONMASTER": "Umbriel", "TALKATIVE_YOUTH": "Puck", "WALKER": "Alnilam",
    "YOUNG_OFFICER": "Achird", "BATTERY_COMMANDER": "Enceladus", "DEALER": "Fenrir", "DRUMMER": "Sadachbia", "MARTSOV": "Iapetus", "OBANCHUK": "Orus", "OSIP": "Umbriel",
    "READER": "Achird", "SERGEANT": "Schedar", "VASILY": "Enceladus", "ZAKHAR": "Zephyr", "HUSSAR": "Algenib", "OLD_GUNNER": "Zubenelgenubi", "PRIEST": "Sulafat"}
# Russian paragraphs the automatic cut cannot place: the strings at which a new piece starts (the speakers come from the English rows)
CUTS = {("I", 32): ["— прибавляет она", "— Я его нынче"],
        ("I", 49): ["— отвечает молоденький", "«Пройти на батарею", "— скажет он, показывая", "«А у меня нынче", "— скажет другой.", "«Кого это?", "«Нет… Да что", "— прибавит он к трактирному", "— Не Митюхина, а"],
        ("II.4", 4): ["— проворчал Никита", "— День-деньской"], ("II.4", 12): ["«Прощайте, барин!»", "— всхлипывая, говорил он"],
        ("II.5", 31): ["— сказал барон Пест", "«Прощайте, господа».", "— «До свиданья", "— прокричал Калугин"],
        ("II.5", 41): ["В это время в том направлении"], ("II.5", 42): ["— сказал Калугин", "— Этого звука", "— прибавил он, прислушиваясь"],
        ("II.6", 5): ["— сказал Никита нараспев", "— Уж как я люблю", "— заключил Никита"],
        ("II.7", 2): ["— говорил басом", "— как подскочили", "[Наши солдаты", "так-так друг"],
        ("II.7", 15): ["— сказал Гальцин", "— Как вам не стыдно!", "— повторил он"], ("II.9", 28): ["Капитан нахмурился"], ("II.10", 14): ["— сказал, подшучивая"],
        ("II.13", 21): ["— сказал он не слишком громко"], ("II.15", 13): ["— сказал Гальцин"], ("II.16", 19): ["que j", "— говорит французский", "— c’est un de ces"],
        ("III.1", 15): ["— Как же! очень буду", "— пробормотал поручик", "— Смешная эта Москва", "— прибавил он несколько"],
        ("III.6", 10): ["— сказал старший", "— Пойдем на крыльцо"], ("III.9", 37): ["— сказал старший Козельцов", "— Еще вам бы не жизнь", "Комиссионер посмотрел"],
        ("III.9", 38): ["(«про какую", ", лишения", "— продолжал он", "— И что вам"], ("III.9", 42): ["— И Козельцов стал"],
        ("III.10", 18): ["— сказал первый", "— Намеднись"], ("III.13", 8): ["— отвечал фельдфебель", "— А еще фуражир"],
        ("III.17", 17): ["— пробормотал майор", "— Я прислал"], ("III.17", 19): ["— закричал майор", "— Я играю с вами", "Потный офицер"],
        ("III.17", 24): ["— вдруг запищал он", "— Подлец!"], ("III.19", 19): ["— начал более серьезным", "— Вы знаете ли"], ("III.27", 8): ["— заключил он"]}
source = json.load(open("source_clean.json", encoding="utf-8"))
KEYS = [x["part"] for x in source]

T, rows, scenes, meta = {}, [], [], {"names": {}, "names_ru": {}, "art_desc": {}, "glossary": [], "cast": {}}
part, art = None, None
for f in sorted(glob.glob("tr/*.txt")):
    for line in open(f, encoding="utf-8").read().split("\n"):
        if not line.strip():
            continue
        if line.startswith("== "):
            bits = [b.strip() for b in line[3:].split("|")]
            part = bits[0]; T[part] = []; meta["names"][part] = bits[1]; meta["names_ru"][part] = bits[2]; continue
        if line.startswith("@"):
            art = line[1:].strip(); continue
        if line.startswith("#ART "):
            n, d = [b.strip() for b in line[5:].split("|", 1)]; meta["art_desc"][n] = d; continue
        if line.startswith("#GLOSS "):
            n, d = [b.strip() for b in line[7:].split("|", 1)]
            if n.lower() not in [g[0].lower() for g in meta["glossary"]]:
                meta["glossary"].append([n, d])
            continue
        if line.startswith("#CAST "):
            n, d = [b.strip() for b in line[6:].split("|", 1)]
            meta["cast"].setdefault(n, []).append(d); continue
        if line.startswith("#"):
            continue
        bits = re.split(r"\|([A-Z][A-Z_0-9]*)\|", line)
        segs = ([("N", bits[0])] if bits[0].strip() else []) + [(bits[i], bits[i + 1]) for i in range(1, len(bits) - 1, 2)]
        segs = [("NARRATOR" if c == "N" else c, t) for c, t in segs if t.strip()]
        T[part].append(" ".join(t.strip() for _, t in segs))
        merged = []
        for c, t in segs:
            if merged and merged[-1][0] == c:
                merged[-1][1] += " " + t.strip()
            else:
                merged.append([c, t.strip()])
        for c, t in merged:
            rows.append({"id": len(rows) + 1, "part": part, "paragraph": len(T[part]), "speaker": c, "text": t})
            if art:
                scenes.append({"id": rows[-1]["id"], "art": art}); art = None
assert list(T) == KEYS, [k for k in KEYS if k not in T]
for x in source:
    assert len(T[x["part"]]) == len(x["paragraphs"]), (x["part"], len(x["paragraphs"]), len(T[x["part"]]))
    for n, (ru, en) in enumerate(zip(x["paragraphs"], T[x["part"]]), 1):
        a, b = len(ru.split()), len(en.split())
        if a > 8 and not 0.8 <= b / a <= 1.7:
            print("CHECK length", x["part"], n, a, b, ru[:50], "|", en[:50])
assert {s["art"] for s in scenes} <= set(meta["art_desc"]), {s["art"] for s in scenes} - set(meta["art_desc"])
assert set(meta["art_desc"]) <= {s["art"] for s in scenes}, set(meta["art_desc"]) - {s["art"] for s in scenes}

# ---- Russian: cut where the speaker changes; the speakers are those of the English rows of the same paragraph
by = {}
for r in rows:
    by.setdefault((r["part"], r["paragraph"]), []).append(r["speaker"])
norm = ru_split.norm
ru, warn = [], []
for x in source:
    for n, text in enumerate(x["paragraphs"], 1):
        key = (x["part"], n)
        spk = by[key]
        if set(spk) == {"NARRATOR"}:
            pieces = [text]; spk = ["NARRATOR"]
        elif len(spk) == 1:
            pieces = [text]
        elif key in CUTS:
            at = [0] + [text.index(w) for w in CUTS[key]]
            assert all(text.count(w) == 1 for w in CUTS[key]), key
            pieces = [text[a:b] for a, b in zip(at, at[1:] + [len(text)])]
        else:
            pk = ru_split.cut(text)
            fixed = []
            for k, t in pk:                      # a piece without a letter goes to the previous one
                if fixed and not any(c.isalnum() for c in t):
                    fixed[-1] = (fixed[-1][0], fixed[-1][1] + t)
                else:
                    fixed.append((k, t))
            if len(fixed) == len(spk):
                pieces = [t for _, t in fixed]
            else:
                m = []
                for k, t in fixed:
                    if m and m[-1][0] == k:
                        m[-1] = (k, m[-1][1] + t)
                    else:
                        m.append((k, t))
                want = ["N" if s == "NARRATOR" else "Q" for s in spk]
                if [k for k, _ in m] != want:
                    print("ADD CUTS", key, spk, [t[:40] for _, t in fixed]); pieces = None
                else:
                    pieces = [t for _, t in m]
        if pieces is None:
            ru.append(None); continue
        assert len(pieces) == len(spk), (key, spk, [p[:30] for p in pieces])
        assert norm("".join(pieces)) == norm(text), key
        for s, p in zip(spk, pieces):
            body = p.lstrip("— ").strip()
            attr = body[:1].islower() and bool(ru_split.ATTR.search(" ".join(body.split()[:6])))
            if len(spk) > 1 and s != "NARRATOR" and attr:
                warn.append((key, s, p[:60]))
            ru.append({"id": len(ru) + 1, "part": x["part"], "paragraph": n, "speaker": s, "text": p.strip()})
for w in warn:
    print("CHECK cut", w)
if None in ru:
    json.dump(rows, open("/private/tmp/claude-1275727263/s/253382981052/scratchpad/sev/rows_en.json", "w"), ensure_ascii=False)
    sys.exit("unresolved Russian cuts: add CUTS entries")
for i, r in enumerate(ru, 1):
    r["id"] = i
assert len(ru) == len(rows)
assert [(r["part"], r["paragraph"], r["speaker"]) for r in ru] == [(r["part"], r["paragraph"], r["speaker"]) for r in rows]


def dump(o, f):
    json.dump(o, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


dump(T, "translation_en.json")
dump(scenes, "scenes.json")
dump(meta, "meta.json")
dump(rows, f"{P}_voice_script.json")
dump(ru, f"{P}_voice_script_ru.json")
with open(f"{P}_voice_script.md", "w", encoding="utf-8") as f:
    cur = None
    for r in rows:
        if r["part"] != cur:
            cur = r["part"]; f.write(f"\n## {cur}\n\n")
        f.write(f"**{r['speaker']}**: {r['text']}\n\n")

# voice tables: made once, then kept; a new speaker is added, an existing entry is never touched
used = {r["speaker"] for r in rows + ru}
assert used <= set(VOICES), used - set(VOICES)
for fn in ("voices_gemini_en.json", "voices_gemini.json"):
    have = json.load(open(fn, encoding="utf-8")) if os.path.exists(fn) else {}
    new = {k: {"voice": VOICES[k], "style": ""} for k in VOICES if k in used and k not in have}
    if new or not have:
        dump({**have, **new}, fn)
        print(fn, "written" if not have else f"added {list(new)}")
    else:
        print(fn, "kept as it is")

W = r"[^\W\d_]+(?:[-’'][^\W\d_]+)*"
words = lambda s: len(re.findall(W, s))
we = {k: sum(words(p) for p in T[k]) for k in KEYS}
wr = {x["part"]: sum(words(p) for p in x["paragraphs"]) for x in source}
print("RU words", sum(wr.values()), "| EN words", sum(we.values()), "| about", round(sum(we.values()) / 150), "min at 150 wpm | paragraphs", sum(map(len, T.values())),
      "| rows", len(rows), len(ru), "| scenes", len(scenes), "| pictures", len({s["art"] for s in scenes}))
cum = 0
for k in KEYS:
    cum += we[k]
    print(f"  {k:>6}  RU {wr[k]:5}  EN {we[k]:5}  {we[k] / 150:5.1f} min   cumulative {cum / 150:6.1f} min")
cw, cumw = 0, {}
for r in rows:
    cumw[r["id"]] = cw; cw += words(r["text"])
marks = [cumw[s["id"]] for s in scenes] + [cw]
mins = [(s["art"], round((b - a) / 150, 1)) for s, a, b in zip(scenes, marks, marks[1:])]
print("longest scenes:", sorted(mins, key=lambda m: -m[1])[:8], "; shortest:", sorted(mins, key=lambda m: m[1])[:5])
