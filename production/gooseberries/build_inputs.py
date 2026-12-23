#!/usr/bin/env python3
"""Gooseberries: from source_clean.json (the Russian) and tr/gooseberries.txt (the English, one paragraph a line, speaker marks |I| etc., picture
marks @name) writes translation_en.json, scenes.json, the English and Russian voice scripts and the Gemini voices. The Russian text is cut, never changed."""
import json, re

P = "Gooseberries"
SPK = {"N": "NARRATOR", "I": "IVAN", "B": "BURKIN", "A": "ALYOKHIN", "K": "NIKOLAI"}
# where each further piece of a Russian paragraph with more than one speaker begins (the pieces follow the English ones)
RU_CUTS = {
    ("I", 2): ["— сказал Буркин", "— вы собирались"], ("I", 5): ["— сказал Буркин", "— Пойдёмте к"], ("I", 10): ["— сказал он", "— Я сейчас"],
    ("I", 12): ["— говорил Алёхин", "— Вот не ожидал", "— обратился он", "— дайте гостям"], ("I", 14): ["— говорил он", "— Купальня"],
    ("I", 16): ["— проговорил"], ("I", 17): ["— повторил"], ("I", 19): ["— говорил он", "— Ах, господи"], ("I", 20): ["— крикнул"],
    ("II", 1): ["— начал он", "— я, Иван Иваныч"], ("II", 4): ["— говорил он, бывало", "— Сидишь"], ("II", 7): ["— сказал Буркин"],
    ("II", 8): ["— продолжал", "— брат мой стал"], ("III", 6): ["— говорил он", "— Меня народ"],
    ("IV", 2): ["— продолжал Иван", "— Я тоже за обедом", "— спросил Иван", "— Во имя чего ждать, я вас"],
    ("IV", 7): ["— проговорил он", "— не успокаивайтесь"], ("V", 3): ["— сказал Буркин", "— Позвольте"], ("V", 6): ["— проговорил он"],
}
source = json.load(open("source_clean.json", encoding="utf-8"))
T, rows, scenes, part, art = {}, [], [], None, None
for line in open("tr/gooseberries.txt", encoding="utf-8").read().split("\n"):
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
        if a > 8 and not 0.95 <= b / a <= 1.75:
            print("CHECK length", x["part"], n, a, b, ru[:50], "|", en[:50])

rurows = []
for x in source:
    for n, text in enumerate(x["paragraphs"], 1):
        spk = [r["speaker"] for r in rows if (r["part"], r["paragraph"]) == (x["part"], n)]
        cuts, at = RU_CUTS.get((x["part"], n), []), [0]
        assert len(cuts) == len(spk) - 1, (x["part"], n, spk)
        for c in cuts:
            at.append(text.index(c, at[-1] + 1))
        for s, a, b in zip(spk, at, at[1:] + [len(text)]):
            rurows.append({"id": len(rurows) + 1, "part": x["part"], "paragraph": n, "speaker": s, "text": text[a:b].strip()})
        got = "".join(r["text"] for r in rurows if (r["part"], r["paragraph"]) == (x["part"], n))
        assert "".join(got.split()) == "".join(text.split()), (x["part"], n)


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

V = {"NARRATOR": "Charon", "IVAN": "Algieba", "BURKIN": "Achird", "ALYOKHIN": "Iapetus", "NIKOLAI": "Umbriel"}
assert {r["speaker"] for r in rows} == set(V) == {r["speaker"] for r in rurows}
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
