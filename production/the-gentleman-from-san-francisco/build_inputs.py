#!/usr/bin/env python3
"""From source_clean.json (the Russian) and tr/*.txt (the English, one paragraph a line; speaker marks |G| etc.; picture marks "@name" before a
paragraph) writes translation_en.json, scenes.json, the English and Russian voice scripts and the Gemini voices.
Long paragraphs are cut into several voice units so that the picture can change inside them: "//{first words of the Russian sentence|picture}" in the
English line. In the voice scripts "paragraph" is the number of the unit in its part (the same in both languages, which is what the pipeline needs to
carry the scene starts over to the Russian); translation_en.json and source_clean.json keep the author's own paragraphs."""
import glob, json, re

P = "The_Gentleman_from_San_Francisco"
SPK = {"N": "NARRATOR", "G": "GENTLEMAN", "H": "HEADWAITER", "L": "LUIGI", "D": "DAUGHTER", "P": "PROPRIETOR"}
# the Russian speech: paragraph (counted through the whole story) -> [(speaker, exact beginning of the piece)]
CUTS = {8: [("G", "— Go")], 15: [("H", "— Все")], 17: [("G", "— Я видел"), ("N", "— сказал"), ("G", "— А этот")], 18: [("H", "— Двоюродный"), ("N", "— ответил")],
        21: [("L", "— Ha")], 23: [("G", "— Yes")], 26: [("G", "— О, это"), ("N", "— пробормотал"), ("G", "— Это ужасно")],
        28: [("D", "— Через"), ("N", "— звонко")], 29: [("G", "— Отлично"), ("N", "— сказал")],
        34: [("P", "— О нет"), ("N", "— поспешно"), ("P", "— Это совершенно"), ("N", "— сказал")],
        37: [("L", "— Pronto"), ("N", "— озабоченно"), ("L", "— Partenza"), ("N", "— шепотом")], 39: [("L", "— Ha")], 41: [("L", "— Yes")]}
source = json.load(open("source_clean.json", encoding="utf-8"))
RU = {x["part"]: x["paragraphs"] for x in source}
T, rows, rurows, scenes, part, art, unit, glob_n = {}, [], [], [], None, None, 0, 0
for line in "\n".join(open(f, encoding="utf-8").read() for f in sorted(glob.glob("tr/*.txt"))).split("\n"):
    if not line.strip():
        continue
    if line.startswith("== "):
        part = line[3:].strip(); T[part] = []; unit = 0; continue
    if line.startswith("@"):
        art = line[1:].strip(); continue
    glob_n += 1
    ru = RU[part][len(T[part])]
    bits = re.split(r"\s*//\{([^}]*)\}\s*", line)
    en_units, marks = bits[0::2], [m.split("|") for m in bits[1::2]]
    pos = [0]
    for m in marks:
        assert ru.count(m[0]) == 1, ("anchor", m[0], ru.count(m[0]))
        pos.append(ru.index(m[0]))
    assert pos == sorted(pos), ("anchor order", marks)
    ru_units = [ru[a:b].strip() for a, b in zip(pos, pos[1:] + [len(ru)])]
    arts = [art] + [m[1] if len(m) > 1 else None for m in marks]
    full = []
    for e, r_, a in zip(en_units, ru_units, arts):
        unit += 1
        sp = re.split(r"\|([A-Z])\|", e)
        segs = ([("N", sp[0])] if sp[0].strip() else []) + list(zip(sp[1::2], sp[2::2]))
        segs = [(s, t.strip()) for s, t in segs if t.strip()]
        full.append(" ".join(t for _, t in segs))
        if a:
            scenes.append({"id": len(rows) + 1, "art": a})
        for s, t in segs:
            rows.append({"id": len(rows) + 1, "part": part, "paragraph": unit, "speaker": SPK[s], "text": t})
        if glob_n in CUTS:
            assert len(en_units) == 1
            c = CUTS[glob_n]
            p_ = [r_.index(b) for _, b in c]
            assert p_[0] == 0 and p_ == sorted(p_), glob_n
            rsegs = [(s, r_[i:j].strip()) for (s, _), i, j in zip(c, p_, p_[1:] + [len(r_)])]
        else:
            assert not r_.startswith("—"), ("uncut speech", glob_n)
            rsegs = [("N", r_)]
        assert [s for s, _ in segs] == [s for s, _ in rsegs], ("speakers differ", glob_n, segs, rsegs)
        for s, t in rsegs:
            rurows.append({"id": len(rurows) + 1, "part": part, "paragraph": unit, "speaker": SPK[s], "text": t})
    art = None
    T[part].append(" ".join(full))

assert list(T) == list(RU)
squeeze = lambda s: re.sub(r"\s", "", s)
assert squeeze("".join(r["text"] for r in rurows)) == squeeze("".join(p for x in source for p in x["paragraphs"])), "Russian text changed"
for x in source:
    assert len(T[x["part"]]) == len(x["paragraphs"]), (x["part"], len(x["paragraphs"]), len(T[x["part"]]))
    for n, (a_, b_) in enumerate(zip(x["paragraphs"], T[x["part"]]), 1):
        p, q = len(a_.split()), len(b_.split())
        if p > 8 and not 1.1 <= q / p <= 1.65:
            print("CHECK length", x["part"], n, p, q, a_[:50], "|", b_[:50])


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

V = {"NARRATOR": "Charon", "GENTLEMAN": "Algenib", "HEADWAITER": "Iapetus", "LUIGI": "Puck", "DAUGHTER": "Leda", "PROPRIETOR": "Rasalgethi"}
assert {r["speaker"] for r in rows + rurows} == set(V)
voices = {k: {"voice": v, "style": ""} for k, v in V.items()}
dump(voices, "voices_gemini_en.json")
dump(voices, "voices_gemini.json")

wc = lambda s: len(re.findall(r"[^\W\d_]+(?:[-’'][^\W\d_]+)*", s))
we, wr = sum(wc(p) for k in T for p in T[k]), sum(wc(p) for x in source for p in x["paragraphs"])
print("RU words", wr, "| EN words", we, "| about", round(we / 150), "min | paragraphs", glob_n, "| rows", len(rows), len(rurows),
      "| scenes", len(scenes), "| pictures", len({s["art"] for s in scenes}))
cum, cw = {}, 0
for r in rows:
    cum[r["id"]] = cw; cw += len(r["text"].split())
marks = [cum[s["id"]] for s in scenes] + [cw]
print("scene minutes:", [(s["art"], round((b - a) / 150, 1)) for s, a, b in zip(scenes, marks, marks[1:])])
