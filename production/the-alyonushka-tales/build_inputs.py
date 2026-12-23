#!/usr/bin/env python3
"""en/*.txt (our English, one source paragraph per line, "n| SPEAKER: text ~ narration", "@picture[! caption / подпись]" lines) +
source_clean.json -> translation_en.json, the English and Russian voice scripts, the two Gemini voice files, scenes.json, figures.json.
The Russian voice script only cuts the source paragraphs into speaker rows (asserted)."""
import glob, json, os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
PREFIX = "The_Alyonushka_Tales"
dump = lambda o, f: json.dump(o, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
SRC = json.load(open("source_clean.json", encoding="utf-8"))
PARTS = [s["part"] for s in SRC]
NAMES = dict(zip(PARTS, ["Prelude", "The Brave Hare", "The Little Bug", "Mosquito and Bear", "Vanka's Name Day", "Sparrow and Ruff",
                         "The Last Fly", "Crow and Canary", "Cleverest of All", "Milk and Porridge", "Time to Sleep"]))
NAMES_RU = dict(zip(PARTS, ["Присказка", "Храбрый Заяц", "Козявочка", "Комар и Медведь", "Ванькины именины", "Воробей и Ёрш",
                            "Последняя Муха", "Ворона и Канарейка", "Умнее всех", "Молочко и Кашка", "Пора спать"]))
FULL = {"II": "The Tale of the Brave Hare with Long Ears, Squint Eyes and a Short Tail", "III": "A Little Tale about the Little Bug",
        "IV": "The Tale of Mosquito Mosquitovich Long-Nose and Shaggy Misha Short-Tail",
        "VI": "The Tale of Sparrow Sparrowich, Ruff Ruffovich and Yasha the Jolly Chimney Sweep", "VII": "The Tale of How the Last Fly Lived",
        "VIII": "A Little Tale about the Black-Headed Crow and the Little Yellow Canary", "X": "A Parable of Milk, Oat Porridge and Murka the Grey Cat"}
# a handful of voices for all the characters (fewer speakers = fewer speech requests); no two who talk to each other share one
CAST = {"BOY": "HARE KOMAR VANKA SPARROW MURKA DANDELION HEDGEHOG PETRUSHKA",
        "LAD": "RUFF CATERPILLAR CLOWN SHOE TOP MILK STARLING ROOSTER SPIDER VASKA LITTLE GARDENER COCKROACH LEVERET CORNFLOWER",
        "MAN": "YASHA TURKEY PAPA", "DEEP": "BEAR WOLF BUMBLEBEE GANDER FROST KARL",
        "WOMAN": "CROW COOK MATRYONA TURKEYHEN AUNT OLDFLY PORRIDGE ROSE FROG",
        "GIRL": "ALYONUSHKA FLY BUG KATYA LADYBIRD PINK",
        "SMALL": "CANARY ANYA SNIPE SPOON FRIEND NEWFLY FLOWER BROOM TIT BELLS FORGETMENOT VIOLET LILY HYACINTH NARCISSUS EGYPTLILY FIR PULLET DUCK",
        "CROWD": "HARES BUGS MOSQUITOES ALL SPARROWS FLIES HENS CHILDREN BIRDS", "NARRATOR": "NARRATOR"}
WHO = {c: v for v, cs in CAST.items() for c in cs.split()}
GEMINI = {"NARRATOR": "Sulafat", "BOY": "Puck", "LAD": "Achird", "MAN": "Orus", "DEEP": "Charon", "WOMAN": "Despina", "GIRL": "Zephyr", "SMALL": "Leda", "CROWD": "Fenrir"}

# ---- read the English
EN = []                                          # per tale: [(source number, [(speaker, text)], [markers])]
for t in range(11):
    files = sorted(glob.glob(f"en/{t:02d}.txt") + glob.glob(f"en/{t:02d}[ab].txt"))
    items, marks = [], []
    for line in "".join(open(f, encoding="utf-8").read() for f in files).split("\n"):
        if not line.strip():
            continue
        if line.startswith("@"):
            m = re.match(r"@(\w+)(?:! (.+?) / (.+))?$", line); assert m, line
            marks.append((m[1], m[2], m[3])); continue
        n, body = line.split("| ", 1)
        segs = []
        for s in body.split(" ~ "):
            m = re.match(r"([A-Z]{2,}): (.*)$", s)
            segs.append((WHO[m[1]], m[2]) if m else ("NARRATOR", s))
        items.append((int(n), segs, marks)); marks = []
    assert not marks, (t, marks)
    EN.append(items)


def cut_ru(ru, segs, where):
    """Cut a Russian paragraph into the same speakers as the English one: at the dashes around the author's words."""
    spk = []
    for s, _ in segs:
        if not spk or spk[-1] != s:
            spk.append(s)
    if len(spk) == 1:
        return [(spk[0], ru)]
    cands = [m for m in re.finditer(r"(?<=[,!?…\.:»])\s+(?=—\s)", ru)]
    cuts, pos = [], 0
    for i in range(1, len(spk)):
        if spk[i] == "NARRATOR":      # the author's words begin: dash + small letter
            ok = [m for m in cands if m.start() > pos and re.match(r"—\s+[а-яё]", ru[m.end():]) and not ru[m.end():].startswith("— что же мне")]
        else:                          # speech resumes
            ok = [m for m in cands if m.start() > pos]
        if not ok:
            print("  RU not cut:", where, spk, ru[:90]); return [(spk[0], ru)]
        pos = ok[0].end(); cuts.append(pos)
    idx = [0] + cuts + [len(ru)]
    out = [(s, ru[a:z].strip()) for s, a, z in zip(spk, idx, idx[1:])]
    assert "".join("".join(x.split()) for _, x in out) == "".join(ru.split())
    return out


T, rows, rrows, scenes, figs, arts = {}, [], [], [], [], {}
def add(lst, part, para, spk, text):
    lst.append({"id": len(lst) + 1, "part": part, "paragraph": para, "speaker": spk, "text": text})


for t, part in enumerate(PARTS):
    src, items = SRC[t]["paragraphs"], iter(EN[t])
    T[part] = []
    first_row, plain = len(rows) + 1, 0
    if part == "I":
        add(rows, part, 0, "NARRATOR", "The Alyonushka Tales, by Dmitry Mamin-Sibiryak. Before the tales.")
        add(rrows, part, 0, "NARRATOR", "Дмитрий Мамин-Сибиряк. Алёнушкины сказки. Присказка.")
    elif part not in FULL:
        add(rows, part, 0, "NARRATOR", NAMES[part] + ".")
        add(rrows, part, 0, "NARRATOR", NAMES_RU[part] + ".")
    pending = []
    for para, ru in enumerate(src, 1):
        if ru.startswith("§ "):
            if para == 1 and part in FULL:
                T[part].append("§ " + FULL[part])
                add(rows, part, para, "NARRATOR", FULL[part] + "."); add(rrows, part, para, "NARRATOR", ru[2:] + ".")
            else:
                T[part].append(ru)
            continue
        n, segs, marks = next(items)
        # source numbers in en/ count the section lines but not the full-title line added by clean_source.py
        assert n == para - (1 if part in FULL else 0), (part, n, para, ru[:60])
        plain += 1
        T[part].append(" ".join(x for _, x in segs))
        row = len(rows) + 1
        for s, x in segs:
            add(rows, part, para, s, x)
        for s, x in cut_ru(ru, segs, (part, para)):
            add(rrows, part, para, s, x)
        for art, cap, cap_ru in marks:
            opening = part not in arts
            if opening:
                arts[part] = art
            elif cap:
                figs.append({"part": part, "after": plain, "art": art, "caption": cap, "caption_ru": cap_ru})
            scenes.append({"id": first_row if opening else row, "art": art})
    assert next(items, None) is None, part
    assert len(T[part]) == len(src)

dump(T, "translation_en.json")
dump(rows, f"{PREFIX}_voice_script.json"); dump(rrows, f"{PREFIX}_voice_script_ru.json")
dump(scenes, "scenes.json"); dump({"figures": figs, "art": arts, "names": NAMES, "names_ru": NAMES_RU}, "figures.json")
used = sorted({r["speaker"] for r in rows}, key=list(GEMINI).index)
for f in ("voices_gemini.json", "voices_gemini_en.json"):
    dump({s: {"voice": GEMINI[s], "style": ""} for s in used}, f)
with open(f"{PREFIX}_voice_script.md", "w", encoding="utf-8") as f:
    cur = None
    for r in rows:
        if r["part"] != cur:
            cur = r["part"]; f.write(f"\n## {cur} · {NAMES[cur]}\n\n")
        f.write(f"**{r['speaker']}**: {r['text']}\n\n")
count = lambda ps: sum(len(p.split()) for p in ps if not p.startswith("§ "))
for t, p in enumerate(PARTS):
    print(p, NAMES[p], "paragraphs RU/EN", len(SRC[t]["paragraphs"]), len(T[p]), "words RU/EN", count(SRC[t]["paragraphs"]), count(T[p]),
          "pictures PDF", 1 + sum(f["part"] == p for f in figs))
print("words RU", sum(count(s["paragraphs"]) for s in SRC), "EN", sum(count(v) for v in T.values()), "| rows", len(rows), len(rrows),
      "| scenes", len(scenes), "distinct", len({s['art'] for s in scenes}), "| PDF figures", len(figs), "+", len(arts), "openings")
