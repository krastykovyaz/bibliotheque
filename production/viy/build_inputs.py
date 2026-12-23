#!/usr/bin/env python3
"""Viy: from source_clean.json (the Russian) and tr/*.txt (the English: one paragraph a line, in the order of the Russian; "== I" opens a part,
"@name" before a line starts a picture there, "|X|" marks a speaker change) writes translation_en.json, scenes.json, the English and the Russian voice
scripts and (only when missing or incomplete) the Gemini voice tables. The Russian text is only cut into rows, never changed. Text without a mark
belongs to the narrator. Hand-set voices in voices_gemini*.json are never overwritten: a speaker that is already there keeps its entry."""
import glob, json, os, re, sys
sys.path.insert(0, "../pipeline")
sys.dont_write_bytecode = True
import ru_split

P = "Viy"
SPK = {"N": "NARRATOR", "K": "KHOMA", "H": "KHALYAVA", "G": "TIBERIUS", "M": "MARKET WOMAN", "W": "THE WITCH", "R": "RECTOR", "C": "COSSACK", "U": "THE CONSOLER",
       "D": "DOROSH", "Y": "YAVTUKH", "T": "CENTURION", "S": "SHEPHERD", "P": "SPIRID", "F": "WOMAN", "V": "VIY"}
VOICES = {"NARRATOR": "Charon", "KHOMA": "Puck", "KHALYAVA": "Algenib", "TIBERIUS": "Fenrir", "MARKET WOMAN": "Vindemiatrix", "THE WITCH": "Gacrux",
          "RECTOR": "Alnilam", "COSSACK": "Orus", "THE CONSOLER": "Sadaltager", "DOROSH": "Achird", "YAVTUKH": "Rasalgethi", "CENTURION": "Enceladus",
          "SHEPHERD": "Zephyr", "SPIRID": "Iapetus", "WOMAN": "Sulafat", "VIY": "Umbriel"}
source = json.load(open("source_clean.json", encoding="utf-8"))
KEYS = [x["part"] for x in source]

T, rows, scenes, part, art = {}, [], [], None, None
for f in sorted(glob.glob("tr/*.txt")):
    for line in open(f, encoding="utf-8").read().split("\n"):
        if not line.strip():
            continue
        if line.startswith("== "):
            part = line[3:].strip(); T[part] = []; continue
        if line.startswith("@"):
            art = line[1:].strip(); continue
        bits = re.split(r"\|([A-Z])\|", line)
        segs = ([("N", bits[0])] if bits[0].strip() else []) + list(zip(bits[1::2], bits[2::2]))
        T[part].append(" ".join(t.strip() for _, t in segs))
        merged = []
        for s, t in segs:
            if merged and merged[-1][0] == s:
                merged[-1][1] += " " + t.strip()
            else:
                merged.append([s, t.strip()])
        for s, t in merged:
            rows.append({"id": len(rows) + 1, "part": part, "paragraph": len(T[part]), "speaker": SPK[s], "text": t})
            if art:
                scenes.append({"id": rows[-1]["id"], "art": art}); art = None
assert list(T) == KEYS, list(T)
for x in source:
    assert len(T[x["part"]]) == len(x["paragraphs"]), (x["part"], len(x["paragraphs"]), len(T[x["part"]]))
    for n, (ru, en) in enumerate(zip(x["paragraphs"], T[x["part"]]), 1):
        a, b = len(ru.split()), len(en.split())
        if a > 8 and not 0.8 <= b / a <= 1.9:
            print("CHECK length", x["part"], n, a, b, ru[:50], "|", en[:50])

# paragraphs whose attribution verb ru_split does not know: Q is speech, N the author's words
KINDS = {("IV", 29): "QNQ", ("IV", 30): "QNQ", ("V", 25): "QNQNQ", ("VI", 11): "QNQ", ("VII", 4): "QNQNQ", ("VIII", 4): "QNQ", ("VIII", 9): "QQN",
         ("VIII", 12): "QNQN", ("VIII", 15): "QNQ", ("VIII", 21): "QNQ", ("VIII", 30): "QN", ("IX", 20): "QNN", ("II", 28): "QNQ", ("IX", 18): "QN"}
QSPK = {("III", 4): ["KHOMA", "THE WITCH"], ("IX", 9): ["KHOMA", "COSSACK"]}
rurows = ru_split.build(source, rows, kinds=KINDS, qspk=QSPK)


def seq(rr):
    out = {}
    for r in rr:
        out.setdefault((r["part"], r["paragraph"]), []).append(r["speaker"])
    return out


a, b = seq(rows), seq(rurows)
bad = [(k, a[k], b.get(k), [r["text"][:50] for r in rurows if (r["part"], r["paragraph"]) == k]) for k in a if a[k] != b.get(k)]
for x in bad:
    print("MISMATCH", x)
assert not bad
for x in source:
    for k, t in enumerate(x["paragraphs"], 1):
        got = "".join(r["text"] for r in rurows if (r["part"], r["paragraph"]) == (x["part"], k))
        assert "".join(got.split()) == "".join(t.split()), (x["part"], k)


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

# voice tables: made once, then kept; a new speaker is added, an existing entry is never touched
used = {r["speaker"] for r in rows + rurows}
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
      "| rows", len(rows), len(rurows), "| scenes", len(scenes), "| pictures", len({s["art"] for s in scenes}))
cum = 0
for k in KEYS:
    cum += we[k]
    print(f"  {k:>4}  RU {wr[k]:5}  EN {we[k]:5}  {we[k] / 150:5.1f} min   cumulative {cum / 150:6.1f} min")
cw, cumw = 0, {}
for r in rows:
    cumw[r["id"]] = cw; cw += words(r["text"])
marks = [cumw[s["id"]] for s in scenes] + [cw]
mins = [(s["art"], round((b - a) / 150, 1)) for s, a, b in zip(scenes, marks, marks[1:])]
print("scene minutes:", mins)
print("longest scene:", max(m for _, m in mins), "min; shortest:", min(m for _, m in mins))
