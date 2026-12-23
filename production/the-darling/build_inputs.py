#!/usr/bin/env python3
"""The Darling: from source_clean.json (the Russian) and tr/darling.txt (the English, one paragraph a line, speaker marks |S| etc., picture marks @name)
writes translation_en.json, scenes.json, the English and Russian voice scripts and the Gemini voices. The Russian text is cut, never changed."""
import json, re, sys
sys.path.insert(0, "../pipeline")
sys.dont_write_bytecode = True
import ru_split

P = "The_Darling"
SPK = {"N": "NARRATOR", "O": "OLENKA", "K": "KUKIN", "P": "PUSTOVALOV", "S": "SMIRNIN", "B": "SASHA", "G": "NEIGHBOUR", "M": "MESSENGER"}
source = json.load(open("source_clean.json", encoding="utf-8"))
T, rows, scenes, part, art = {}, [], [], None, None
for line in open("tr/darling.txt", encoding="utf-8").read().split("\n"):
    if not line.strip():
        continue
    if line.startswith("== "):
        part = line[3:].strip(); T[part] = []; continue
    if line.startswith("@"):
        art = line[1:].strip(); continue
    bits = re.split(r"\|([A-Z])\|", line)
    segs = ([("N", bits[0])] if bits[0].strip() else []) + list(zip(bits[1::2], bits[2::2]))
    T[part].append(" ".join(t.strip() for _, t in segs))
    for s, t in segs:
        rows.append({"id": len(rows) + 1, "part": part, "paragraph": len(T[part]), "speaker": SPK[s], "text": t.strip()})
        if art:
            scenes.append({"id": rows[-1]["id"], "art": art}); art = None

assert list(T) == [x["part"] for x in source], list(T)
for x in source:
    assert len(T[x["part"]]) == len(x["paragraphs"]), (x["part"], len(x["paragraphs"]), len(T[x["part"]]))
    for n, (ru, en) in enumerate(zip(x["paragraphs"], T[x["part"]]), 1):
        a, b = len(ru.split()), len(en.split())
        if a > 8 and not 0.95 <= b / a <= 1.9:
            print("CHECK length", x["part"], n, a, b, ru[:50], "|", en[:50])

# attributions that ru_split does not know (зарыдала, бормотала, рассказывал ...)
KINDS = {k: "QNQ" for k in [("I", 26), ("II", 19), ("IV", 2), ("IV", 3), ("IV", 6), ("IV", 11), ("IV", 27)]}
KINDS.update({("IV", 12): "QN", ("IV", 21): "QN"})
rurows = ru_split.build(source, rows, kinds=KINDS)


def seq(rr):
    out = {}
    for r in rr:
        out.setdefault((r["part"], r["paragraph"]), []).append(r["speaker"])
    return out


a, b = seq(rows), seq(rurows)
assert a == b, [(k, a[k], b.get(k)) for k in a if a[k] != b.get(k)]
for x in source:
    for n, t in enumerate(x["paragraphs"], 1):
        got = "".join(r["text"] for r in rurows if (r["part"], r["paragraph"]) == (x["part"], n))
        assert "".join(got.split()) == "".join(t.split()), (x["part"], n)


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

V = {"NARRATOR": "Charon", "OLENKA": "Sulafat", "KUKIN": "Puck", "PUSTOVALOV": "Orus", "SMIRNIN": "Iapetus", "SASHA": "Leda", "NEIGHBOUR": "Vindemiatrix", "MESSENGER": "Algenib"}
assert {r["speaker"] for r in rows + rurows} == set(V)
voices = {k: {"voice": v, "style": ""} for k, v in V.items()}
dump(voices, "voices_gemini_en.json")
dump(voices, "voices_gemini.json")

W = r"[^\W\d_]+(?:[-’'][^\W\d_]+)*"
we = sum(len(re.findall(W, p)) for k in T for p in T[k])
wr = sum(len(re.findall(W, p)) for x in source for p in x["paragraphs"])
print("RU words", wr, "| EN words", we, "| about", round(we / 150), "min | paragraphs", sum(map(len, T.values())), "| rows", len(rows), len(rurows), "| scenes", len(scenes), "| pictures", len({s["art"] for s in scenes}))
cum, cw = {}, 0
for r in rows:
    cum[r["id"]] = cw; cw += len(r["text"].split())
marks = [cum[s["id"]] for s in scenes] + [cw]
print("scene minutes:", [(s["art"], round((b - a) / 150, 1)) for s, a, b in zip(scenes, marks, marks[1:])])
