#!/usr/bin/env python3
"""About Love: from source_clean.json (the Russian) and tr/about_love.txt (the English, one paragraph a line, speaker marks |A| etc., picture marks @name)
writes translation_en.json, scenes.json, the English and Russian voice scripts and the Gemini voices. The Russian text is cut, never changed."""
import json, re

P = "About_Love"
SPK = {"N": "NARRATOR", "A": "ALYOKHIN", "B": "BURKIN", "M": "ANNA", "L": "LUGANOVICH", "H": "MAID"}
source = json.load(open("source_clean.json", encoding="utf-8"))
T, rows, scenes, part, art = {}, [], [], None, None
for line in open("tr/about_love.txt", encoding="utf-8").read().split("\n"):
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

# Russian: paragraphs with more than one voice are cut before the marked words (first words of the paragraph -> first words of each next piece)
CUTS = {
    "— Как зарождается": ["— сказал Алехин,", "— почему Пелагея"],
    "— Совершенно верно": ["— согласился"],
    "— Я живу в Софьине": ["— начал Алехин,", "— с тех пор"],
    "— Мы с вами не поджигали": ["— говорил он мягко,", "— и вот нас"],
    "— Вы похудели": ["— сказала она.", "— Вы были больны"],
    "— Но сегодня": ["— повторила она.", "— Это вас старит"],
    "— Кто там": ["— слышался"],
    "— Это Павел": ["— отвечала"],
}
used, rurows = set(), []
for x in source:
    for n, text in enumerate(x["paragraphs"], 1):
        spk = [r["speaker"] for r in rows if (r["part"], r["paragraph"]) == (x["part"], n)]
        key = next((k for k in CUTS if text.startswith(k)), None)
        at = [0]
        if key:
            used.add(key)
            for w in CUTS[key]:
                assert text.count(w) == 1, (key, w)
                at.append(text.index(w))
        pieces = [text[a:b].strip() for a, b in zip(at, at[1:] + [len(text)])]
        assert len(pieces) == len(spk), (x["part"], n, spk, pieces)
        assert "".join("".join(pieces).split()) == "".join(text.split())
        for s, t in zip(spk, pieces):
            rurows.append({"id": len(rurows) + 1, "part": x["part"], "paragraph": n, "speaker": s, "text": t})
assert used == set(CUTS) and len(rows) == len(rurows)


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

V = {"NARRATOR": "Charon", "ALYOKHIN": "Iapetus", "BURKIN": "Achird", "ANNA": "Aoede", "LUGANOVICH": "Schedar", "MAID": "Zephyr"}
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
