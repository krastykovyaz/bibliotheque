#!/usr/bin/env python3
"""The Carriage: from source_clean.json (the Russian) and tr/carriage.txt (the English) writes translation_en.json, scenes.json, the English and
Russian voice scripts and the Gemini voices.
tr/carriage.txt: one paragraph a line. |X| or |X^anchor| starts a row of speaker X; "anchor" is the first words of the same row in the Russian
paragraph. |N!^anchor| cuts a long paragraph into another voice unit (the paragraphs stay whole in the books). @name starts a picture at the next row.
The "paragraph" number of the voice scripts counts voice units, the same in both languages, so that book.map_scene_ids finds the right row."""
import json, re

P = "The_Carriage"
SPK = {"N": "NARRATOR", "G": "GENERAL", "C": "CHERTOKUTSKY", "K": "COLONEL", "W": "WIFE", "O": "OFFICER", "F": "FOOTMAN", "R": "GROOM", "S": "SOLDIER"}
MARK = re.compile(r"\|([A-Z])(!?)(?:\^([^|]*))?\|(\{@\w+\})?")
source = json.load(open("source_clean.json", encoding="utf-8"))
src = re.sub(r"\|@(\w+)\n", r"|{@\1}", open("tr/carriage.txt", encoding="utf-8").read())

T, rows, rurows, scenes, part, art, k, unit = {}, [], [], [], None, None, 0, 0
paras = {x["part"]: x["paragraphs"] for x in source}
for line in src.split("\n"):
    if not line.strip():
        continue
    if line.startswith("== "):
        part = line[3:].strip(); T[part] = []; k = unit = 0; continue
    if line.startswith("@"):
        art = line[1:].strip(); continue
    ru = paras[part][k]; k += 1
    first = MARK.match(line)
    segs = [] if first else [["N", False, None, None, line[:MARK.search(line).start() if MARK.search(line) else len(line)]]]
    found = list(MARK.finditer(line))
    for i, m in enumerate(found):
        segs.append([m[1], bool(m[2]), m[3], m[4], line[m.end():found[i + 1].start() if i + 1 < len(found) else len(line)]])
    cuts = [0]
    for s in segs[1:]:
        assert s[2], ("no anchor", part, k, s[4][:30])
        at = ru.find(s[2], cuts[-1] + 1)
        assert at > 0, ("anchor not found", part, k, s[2])
        cuts.append(at)
    rutexts = [ru[a:b].strip() for a, b in zip(cuts, cuts[1:] + [len(ru)])]
    assert " ".join(rutexts) == ru, ("Russian changed", part, k)
    en = " ".join(s[4].strip() for s in segs)
    T[part].append(en)
    unit += 1
    for i, ((spk, newunit, _, pic, text), rt) in enumerate(zip(segs, rutexts)):
        if newunit and i:
            unit += 1
        pic = pic[2:-1] if pic else (art if i == 0 else None)
        row = {"id": len(rows) + 1, "part": part, "paragraph": unit, "speaker": SPK[spk], "text": text.strip()}
        rows.append(row); rurows.append({**row, "text": rt})
        if pic:
            assert i == 0 or newunit, ("a picture inside a unit", pic)
            scenes.append({"id": row["id"], "art": pic})
    art = None
    a, b = len(ru.split()), len(en.split())
    if a > 8 and not 1.0 <= b / a <= 1.8:
        print("CHECK length", part, k, a, b, ru[:50], "|", en[:50])

assert list(T) == list(paras)
for p in paras:
    assert len(T[p]) == len(paras[p]), (p, len(paras[p]), len(T[p]))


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

V = {"NARRATOR": "Charon", "CHERTOKUTSKY": "Puck", "GENERAL": "Algenib", "COLONEL": "Orus", "WIFE": "Leda", "OFFICER": "Achird",
     "FOOTMAN": "Umbriel", "GROOM": "Zubenelgenubi", "SOLDIER": "Fenrir"}
assert {r["speaker"] for r in rows} == set(V)
voices = {k: {"voice": v, "style": ""} for k, v in V.items()}
dump(voices, "voices_gemini_en.json")
dump(voices, "voices_gemini.json")

W = r"[^\W\d_]+(?:[-’'́][^\W\d_]+)*"
we = sum(len(re.findall(W, p)) for k in T for p in T[k])
wr = sum(len(re.findall(W, p)) for k in paras for p in paras[k])
print("RU words", wr, "| EN words", we, "| paragraphs", {p: len(T[p]) for p in T}, "| about", round(we / 150), "min | rows", len(rows), "| scenes", len(scenes), "| pictures", len({s["art"] for s in scenes}))
cum, cw = {}, 0
for r in rows:
    cum[r["id"]] = cw; cw += len(r["text"].split())
marks = [cum[s["id"]] for s in scenes] + [cw]
print("scene minutes:", [(s["art"], round((b - a) / 150, 1)) for s, a, b in zip(scenes, marks, marks[1:])])
print("longest row:", max(len(r["text"]) for r in rows), max(len(r["text"]) for r in rurows))
