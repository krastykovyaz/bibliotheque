#!/usr/bin/env python3
"""Twenty-six Men and a Girl: from source_clean.json (the Russian) and tr/26.txt (the English, one paragraph a line, speaker marks |S| etc.,
picture marks @name) writes translation_en.json, scenes.json, the English and Russian voice scripts and the Gemini voices."""
import json, re, sys
sys.path.insert(0, "../pipeline")
sys.dont_write_bytecode = True
import ru_split

P = "Twenty_Six_Men_and_a_Girl"
SPK = {"N": "NARRATOR", "A": "TANYA", "S": "SOLDIER", "B": "BAKER", "W": "WORKER"}
source = json.load(open("source_clean.json", encoding="utf-8"))
T, rows, scenes, part, art = {}, [], [], None, None
for line in open("tr/26.txt", encoding="utf-8").read().split("\n"):
    if not line.strip():
        continue
    if line.startswith("== "):
        part = line[3:].strip(); T[part] = []; continue
    if line.startswith("@"):
        art = line[1:].strip(); continue
    bits = re.split(r"\|([A-Z])\|", line)
    segs = ([("N", bits[0])] if bits[0] else []) + list(zip(bits[1::2], bits[2::2]))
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
        if a > 6 and not 0.95 <= b / a <= 2.0:
            print("CHECK length", x["part"], n, a, b, ru[:50], "|", en[:50])
        assert ru.startswith("—") == en.startswith("“"), ("speech", x["part"], n, ru[:40], en[:40])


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
ru_split.ATTR = re.compile(ru_split.ATTR.pattern[:-1] + "|предупреждаем|объяснил|бросил|предложил|исчезает|повернулся)", re.I)
rurows = ru_split.build(source, rows, kinds={("IV", 10): "QQN"})
dump(rurows, f"{P}_voice_script_ru.json")


def shape(rs, key):
    s = "".join("N" if r["speaker"] == "NARRATOR" else "Q" for r in rs if (r["part"], r["paragraph"]) == key)
    return re.sub(r"(.)\1+", r"\1", s)


for key in dict.fromkeys((r["part"], r["paragraph"]) for r in rows):
    if shape(rows, key) != shape(rurows, key):
        print("SHAPE", key, shape(rows, key), shape(rurows, key), [(r["speaker"][:1], r["text"][:60]) for r in rurows if (r["part"], r["paragraph"]) == key])

# the narrator is one of the twenty-six
V = {"NARRATOR": "Charon", "TANYA": "Leda", "SOLDIER": "Puck", "BAKER": "Algenib", "WORKER": "Umbriel"}
assert {r["speaker"] for r in rows} == set(V) == {r["speaker"] for r in rurows}
voices = {k: {"voice": v, "style": ""} for k, v in V.items()}
dump(voices, "voices_gemini_en.json")
dump(voices, "voices_gemini.json")

count = lambda s: len(re.findall(r"[^\W\d_]+(?:[-’'][^\W\d_]+)*", s))
we = sum(count(p) for k in T for p in T[k])
wr = sum(count(p) for x in source for p in x["paragraphs"])
print("RU words", wr, "| EN words", we, "| about", round(we / 150), "min | paragraphs", sum(map(len, T.values())), "| rows", len(rows), len(rurows), "| scenes", len(scenes))
cw, cum = 0, {}
for r in rows:
    cum[r["id"]] = cw; cw += len(r["text"].split())
cuts = [cum[s["id"]] for s in scenes] + [cw]
print("scene minutes:", [(s["art"], round((b - a) / 150, 1)) for s, a, b in zip(scenes, cuts, cuts[1:])])
