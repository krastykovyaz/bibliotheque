#!/usr/bin/env python3
"""Diary of a Madman: from source_clean.json (the Russian) and tr/*.txt (the English, one paragraph a line, speaker marks |M| etc., picture marks
@name) writes translation_en.json, scenes.json, the English and Russian voice scripts and the Gemini voices. The dates ("§ " paragraphs) are read by
NARRATOR, the diary by POPRISHCHIN, the dog's letters and speech by MEDJI. A picture mark before a line starts a scene at that line."""
import glob, json, re

P = "Diary_of_a_Madman"
KEYS = ["I", "II", "III", "IV", "V", "VI"]
SPK = {"P": "POPRISHCHIN", "M": "MEDJI", "F": "FIDELE", "S": "SECTION CHIEF", "D": "DIRECTOR", "O": "SOPHIE", "L": "FOOTMAN",
       "G": "MAID", "C": "CHANCELLOR"}

source = json.load(open("source_clean.json", encoding="utf-8"))
T, rows, scenes, part, art = {}, [], [], None, None
# pictures that start in the middle of a paragraph, at the first row of that speaker (a speaker's row maps to the same place in the Russian script)
EXTRA = {("I", 3, "FIDELE"): "02b_two_dogs", ("I", 7, "SOPHIE"): "04b_handkerchief", ("VI", 2, "CHANCELLOR"): "28b_moon_window"}
for line in "\n".join(open(f, encoding="utf-8").read() for f in sorted(glob.glob("tr/*.txt"))).split("\n"):
    if not line.strip():
        continue
    if line.startswith("== "):
        part = line[3:].strip(); T[part] = []; continue
    if line.startswith("@"):
        art = line[1:].strip(); continue
    if line.startswith("§ "):
        T[part].append(line); segs = [("NARRATOR", line[2:])]
    else:
        bits = re.split(r"\|([A-Z])\|", line)
        segs = ([("P", bits[0])] if bits[0] else []) + list(zip(bits[1::2], bits[2::2]))
        segs = [(SPK[s], t.strip()) for s, t in segs if t.strip()]
        T[part].append(" ".join(t for _, t in segs))
    for s, t in segs:
        rows.append({"id": len(rows) + 1, "part": part, "paragraph": len(T[part]), "speaker": s, "text": t})
        art = EXTRA.pop((part, len(T[part]), s), art)
        if art:
            scenes.append({"id": rows[-1]["id"], "art": art}); art = None

assert list(T) == KEYS
for x in source:
    e = T[x["part"]]
    assert len(e) == len(x["paragraphs"]), (x["part"], len(x["paragraphs"]), len(e))
    for n, (r_, e_) in enumerate(zip(x["paragraphs"], e), 1):
        assert r_.startswith("§ ") == e_.startswith("§ "), (x["part"], n)
        a_, b_ = len(r_.split()), len(e_.split())
        if a_ > 6 and not (0.95 <= b_ / a_ <= 2.0):
            print("CHECK length", x["part"], n, a_, b_, r_[:60], "|", e_[:60])

# the Russian speakers: the speech that is not the paragraph's own voice, as exact pieces of the source, in order
RU = {
    ("I", 2): [("SECTION CHIEF", "«Что это у тебя, братец, в голове всегда ералаш такой? Ты иной раз метаешься как угорелый, дело подчас так спутаешь, что сам сатана не разберет, в титуле поставишь маленькую букву, не выставишь ни числа, ни номера».")],
    ("I", 3): [("FIDELE", "«Здравствуй, Меджи!»"), ("FIDELE", "«Грех тебе, Меджи!»"), ("MEDJI", "«Нет, Фидель, ты напрасно думаешь,"),
               ("MEDJI", "я была, ав! ав! я была, ав, ав, ав! очень больна»."), ("MEDJI", "«Я писала к тебе, Фидель; верно, Полкан не принес письма моего!»")],
    ("I", 7): [("DIRECTOR", "«Каково на дворе?»"), ("SOPHIE", "«Папа́ здесь не было?»"), ("FOOTMAN", "«Ступайте, Аксентий Иванович, домой, барин уже уехал из дому».")],
    ("II", 2): [("SECTION CHIEF", "«Ну, скажи, пожалуйста, что ты делаешь?»"),
                ("SECTION CHIEF", "«Ну, размысли хорошенько! ведь тебе уже за сорок лет — пора бы ума набраться. Что ты воображаешь себе? Ты думаешь, я не знаю всех твоих проказ? Ведь ты волочишься за директорскою дочерью! Ну, посмотри на себя, подумай только, что ты? ведь ты нуль, более ничего. Ведь у тебя нет ни гроша за душою. Взгляни хоть в зеркало на свое лицо, куды тебе думать о том!»")],
    ("II", 11): [("MAID", "«Что вам угодно?»")],
    ("VI", 2): [("CHANCELLOR", "«Сиди тут, и если ты будешь называть себя королем Фердинандом, то я из тебя выбью эту охоту».")],
    ("VI", 6): [("CHANCELLOR", "«Поприщин!»"), ("CHANCELLOR", "«Аксентий Иванов! титулярный советник! дворянин!»"), ("CHANCELLOR", "«Фердинанд VIII, король испанский!»")],
}
letters = {tuple(x) for x in json.load(open("letters.json"))}
ru = []
for x in source:
    for n, p in enumerate(x["paragraphs"], 1):
        key = (x["part"], n)
        base = "NARRATOR" if p.startswith("§ ") else "MEDJI" if key in letters else "POPRISHCHIN"
        text = p[2:] if p.startswith("§ ") else p
        segs, rest = [], text
        for s, q in RU.get(key, []):
            assert q in rest, (key, q)
            before, rest = rest.split(q, 1)
            segs += [(base, before), (s, q)]
        segs.append((base, rest))
        segs = [(s, t.strip()) for s, t in segs if re.search(r"\w", t)]
        assert re.sub(r"\s", "", "".join(t for _, t in segs)) == re.sub(r"\s", "", text), key
        ru += [{"id": len(ru) + i, "part": x["part"], "paragraph": n, "speaker": s, "text": t} for i, (s, t) in enumerate(segs, 1)]

# the same speakers in the same order in both languages
for x in source:
    for n in range(1, len(x["paragraphs"]) + 1):
        a = [r["speaker"] for r in rows if (r["part"], r["paragraph"]) == (x["part"], n)]
        b = [r["speaker"] for r in ru if (r["part"], r["paragraph"]) == (x["part"], n)]
        assert a == b, (x["part"], n, a, b)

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

V = {"NARRATOR": "Sulafat", "POPRISHCHIN": "Iapetus", "MEDJI": "Leda", "FIDELE": "Zephyr", "SECTION CHIEF": "Algenib", "DIRECTOR": "Orus",
     "SOPHIE": "Aoede", "FOOTMAN": "Zubenelgenubi", "MAID": "Callirrhoe", "CHANCELLOR": "Alnilam"}
assert {r["speaker"] for r in rows + ru} == set(V)
voices = {k: {"voice": v, "style": ""} for k, v in V.items()}
dump(voices, "voices_gemini_en.json")
dump(voices, "voices_gemini.json")

we = sum(len(t.split()) for k in KEYS for t in T[k] ) - sum(t.count("§ ") for k in KEYS for t in T[k])
wr = sum(len(p.split()) for x in source for p in x["paragraphs"]) - sum(p.startswith("§ ") for x in source for p in x["paragraphs"])
print("paragraphs", sum(map(len, T.values())), "| RU words", wr, "| EN words", we, "| about", round(we / 150), "min | rows", len(rows), len(ru), "| scenes", len(scenes))
cum, cw = {}, 0
for r in rows:
    cum[r["id"]] = cw; cw += len(r["text"].split())
cuts = [cum[s["id"]] for s in scenes] + [cw]
print("scene minutes:", [(s["art"][:2], round((b - a) / 150, 1)) for s, a, b in zip(scenes, cuts, cuts[1:])])
