#!/usr/bin/env python3
"""The Bishop: from source_clean.json (the Russian) and tr/bishop.txt (the English, one paragraph a line, speaker marks |P| etc., picture marks
@name) writes translation_en.json, scenes.json, the English and Russian voice scripts and (only if they do not exist yet) the Gemini voice tables.
The Russian text is cut, never changed. Text without a mark is the narrator's."""
import json, os, re, sys
sys.path.insert(0, "../pipeline")
sys.dont_write_bytecode = True
import ru_split

P = "The_Bishop"
SPK = {"N": "NARRATOR", "P": "BISHOP PETER", "S": "FATHER SISOY", "M": "MARIA TIMOFEEVNA", "K": "KATYA", "A": "CELL-ATTENDANT", "Y": "YERAKIN", "D": "DOCTOR"}
source = json.load(open("source_clean.json", encoding="utf-8"))
T, rows, scenes, part, art = {}, [], [], None, None
for line in open("tr/bishop.txt", encoding="utf-8").read().split("\n"):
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

assert list(T) == [x["part"] for x in source], list(T)
for x in source:
    assert len(T[x["part"]]) == len(x["paragraphs"]), (x["part"], len(x["paragraphs"]), len(T[x["part"]]))
    for k, (ru, en) in enumerate(zip(x["paragraphs"], T[x["part"]]), 1):
        a, b = len(ru.split()), len(en.split())
        if a > 8 and not 0.95 <= b / a <= 1.9:
            print("CHECK length", x["part"], k, a, b, ru[:50], "|", en[:50])

# paragraphs whose attribution verb ru_split does not know: Q speech, N the author's words
KINDS = {("I", 19): "QN", ("II", 28): "QNQ", ("I", 5): "QN", ("I", 22): "QN", ("I", 29): "QNQ", ("II", 4): "QNQ", ("IV", 26): "QN", ("III", 7): "QNQ"}
rurows = ru_split.build(source, rows, kinds=KINDS)


def seq(rr):
    out = {}
    for r in rr:
        out.setdefault((r["part"], r["paragraph"]), []).append(r["speaker"])
    return out


a, b = seq(rows), seq(rurows)
bad = [(k, a[k], b.get(k), [r["text"][:60] for r in rurows if (r["part"], r["paragraph"]) == k]) for k in a if a[k] != b.get(k)]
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

# voice tables are hand-set once made: only written when missing
V = {"NARRATOR": "Charon", "BISHOP PETER": "Algieba", "FATHER SISOY": "Enceladus", "MARIA TIMOFEEVNA": "Vindemiatrix", "KATYA": "Leda",
     "CELL-ATTENDANT": "Orus", "YERAKIN": "Algenib", "DOCTOR": "Alnilam"}
assert {r["speaker"] for r in rows} == set(V) == {r["speaker"] for r in rurows}, ({r["speaker"] for r in rows} ^ set(V))
for fn in ("voices_gemini_en.json", "voices_gemini.json"):
    if not os.path.exists(fn):
        dump({k: {"voice": v, "style": ""} for k, v in V.items()}, fn)
    else:
        have = json.load(open(fn, encoding="utf-8"))
        assert set(have) == set(V), (fn, "speakers changed: fix the voice table by hand")

W = r"[^\W\d_]+(?:[-’'][^\W\d_]+)*"
we = sum(len(re.findall(W, p)) for k in T for p in T[k])
wr = sum(len(re.findall(W, p)) for x in source for p in x["paragraphs"])
print("RU words", wr, "| EN words", we, "| about", round(we / 150), "min | paragraphs", sum(map(len, T.values())), "| rows", len(rows), len(rurows), "| scenes", len(scenes), "| pictures", len({s["art"] for s in scenes}))
cum, cw = {}, 0
for r in rows:
    cum[r["id"]] = cw; cw += len(r["text"].split())
marks = [cum[s["id"]] for s in scenes] + [cw]
print("scene minutes:", [(s["art"], round((b - a) / 150, 1)) for s, a, b in zip(scenes, marks, marks[1:])])
