#!/usr/bin/env python3
"""From source_clean.json (the Russian) and tr/dream*.txt (the English) writes translation_en.json, scenes.json, the two voice scripts and the voices.
In tr/: one source paragraph a line; a line "+[first Russian words] text" continues the previous paragraph and starts a new voice block there;
@name = the picture from that block on; |C| ... |N| = the companion's words. The Russian text is cut, never changed.
In the voice scripts "paragraph" numbers the voice blocks inside a part (the long paragraphs are several blocks), the same in both languages, so that
a scene can start in the middle of a long paragraph and still be found in the Russian script (pipeline/book.py map_scene_ids)."""
import json, re

P = "The_Dream_of_a_Ridiculous_Man"
SPK = {"N": "NARRATOR", "C": "COMPANION"}
# the companion's words in the Russian text
RU_C = ["«Нет, это та самая звезда, которую ты видел между облаками, возвращаясь домой»,", "— Увидишь всё,"]
source = json.load(open("source_clean.json", encoding="utf-8"))

parts, art = {}, None          # part -> list of paragraphs -> list of blocks (ru_start, art, english)
for f in ("tr/dream1.txt", "tr/dream2.txt"):
    for line in open(f, encoding="utf-8").read().split("\n"):
        if not line.strip():
            continue
        if line.startswith("== "):
            part = line[3:].strip(); parts[part] = []
        elif line.startswith("@"):
            art = line[1:].strip()
        else:
            m = re.match(r"\+\[(.+?)\] (.*)$", line)
            if m:
                parts[part][-1].append((m.group(1), art, m.group(2)))
            else:
                parts[part].append([(None, art, line)])
            art = None

assert list(parts) == [x["part"] for x in source]
T, rows, rurows, scenes = {}, [], [], []
found_c = 0
for x in source:
    part, block = x["part"], 0
    assert len(parts[part]) == len(x["paragraphs"]), (part, len(parts[part]), len(x["paragraphs"]))
    T[part] = []
    for ru, blocks in zip(x["paragraphs"], parts[part]):
        cuts = [0]
        for start, _, _ in blocks[1:]:
            i = ru.find(start, cuts[-1] + 1)
            assert i > 0 and ru.count(start) >= 1, (part, start)
            cuts.append(i)
        cuts.append(len(ru))
        T[part].append(" ".join(re.sub(r"\s*\|[CN]\|\s*", " ", b[2]).strip() for b in blocks))
        for k, (_, pic, en) in enumerate(blocks):
            block += 1
            rpiece = ru[cuts[k]:cuts[k + 1]].strip()
            a, b = len(rpiece.split()), len(en.split())
            if a > 8 and not 0.95 <= b / a <= 1.8:
                print("CHECK length", part, block, a, b, rpiece[:60])
            first = len(rows) + 1
            bits = re.split(r"\|([A-Z])\|", en)
            segs = ([("N", bits[0])] if bits[0].strip() else []) + list(zip(bits[1::2], bits[2::2]))
            for s, t in segs:
                rows.append({"id": len(rows) + 1, "part": part, "paragraph": block, "speaker": SPK[s], "text": t.strip()})
            if pic:
                scenes.append({"id": first, "art": pic})
            rsegs, rest = [], rpiece
            for q in RU_C:
                if q in rest:
                    before, rest = rest.split(q, 1)
                    rsegs += [("N", before), ("C", q)]
                    found_c += 1
            rsegs.append(("N", rest))
            rsegs = [(s, t.strip()) for s, t in rsegs if t.strip()]
            assert [s for s, _ in rsegs] == [s for s, _ in segs], (part, block, rsegs, segs)
            for s, t in rsegs:
                rurows.append({"id": len(rurows) + 1, "part": part, "paragraph": block, "speaker": SPK[s], "text": t})
        got = "".join(r["text"] for r in rurows if r["part"] == part and r["paragraph"] > block - len(blocks))
        assert "".join(got.split()) == "".join(ru.split()), (part, ru[:40])
assert found_c == len(RU_C)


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

voices = {"NARRATOR": {"voice": "Charon", "style": ""}, "COMPANION": {"voice": "Algieba", "style": ""}}
dump(voices, "voices_gemini_en.json")
dump(voices, "voices_gemini.json")

W = r"[^\W\d_]+(?:[-’'][^\W\d_]+)*"
we = sum(len(re.findall(W, p)) for k in T for p in T[k])
wr = sum(len(re.findall(W, p)) for x in source for p in x["paragraphs"])
print("RU words", wr, "| EN words", we, "| about", round(we / 150), "min EN | paragraphs", sum(map(len, T.values())), "| rows", len(rows), len(rurows), "| scenes", len(scenes), "| pictures", len({s["art"] for s in scenes}))
print("longest row, characters: EN", max(len(r["text"]) for r in rows), "RU", max(len(r["text"]) for r in rurows))
cum, cw = {}, 0
for r in rows:
    cum[r["id"]] = cw; cw += len(r["text"].split())
marks = [cum[s["id"]] for s in scenes] + [cw]
print("scene minutes:", [(s["art"], round((b - a) / 150, 1)) for s, a, b in zip(scenes, marks, marks[1:])])
