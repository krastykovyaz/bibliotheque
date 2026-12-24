#!/usr/bin/env python3
"""Voice scripts in both languages, voices and video fields of book.json. The texts are only cut into speaker rows (asserted).
Direct speech is what stands in “ ” (English) or « » (Russian); CAST names the speaker of each such piece in order. Run after make_book_json.py."""
import json, re, os

N, PAV, WIFE, SERP, PET, BOY, SER, YOU, FEV, BOY_, MAN, NOB = "NARRATOR", "PAVEL", "PAVELS_WIFE", "SERPENT", "PETER", "BOY", "SERVANT", "YOUTH", "FEVRONIA", "BOYARS", "BOATMAN", "NOBLES"
# (part, paragraph counted without the subheadings)
CAST = {
    ("I", 7): [PAV, WIFE], ("I", 8): [WIFE, SERP], ("I", 10): [BOY, PET, BOY], ("I", 11): [PET, SER, PET, PAV, PET],
    ("II", 3): [FEV, YOU, FEV], ("II", 4): [YOU], ("II", 5): [FEV], ("II", 6): [YOU, FEV, YOU, FEV, YOU, FEV], ("II", 7): [PET, PET, FEV],
    ("II", 8): [PET, PET, FEV], ("II", 9): [PET, FEV, FEV, FEV, PET, FEV], ("II", 12): [FEV],
    ("III", 3): [SER], ("III", 4): [BOY_, PET], ("III", 5): [BOY_, FEV, BOY_, FEV, BOY_, FEV, BOY_], ("III", 7): [FEV, FEV, FEV, MAN, FEV],
    ("III", 8): [PET, FEV], ("III", 9): [FEV], ("III", 10): [NOB], ("IV", 2): [PET, FEV, PET, PET],
}
EN_CAST = dict(CAST)
EN_CAST[("III", 3)] = [SER, SER]           # the English breaks this speech with "he said"
QUOTED_NARRATION = {("I", 4)}              # the apostle's words in the prologue stay with the narrator
VOICES = {N: "Charon", PAV: "Orus", WIFE: "Despina", SERP: "Algenib", PET: "Iapetus", BOY: "Puck", SER: "Umbriel", YOU: "Fenrir", FEV: "Sulafat", BOY_: "Alnilam", MAN: "Zubenelgenubi", NOB: "Schedar"}
dump = lambda o, f: json.dump(o, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
norm = lambda s: "".join(s.split())
B = json.load(open("book.json", encoding="utf-8"))
P = B["prefix"]


def script(texts, pat, cast, title):
    rows = [{"id": 1, "part": "I", "paragraph": 0, "speaker": N, "text": title}]
    used = set()
    for part in B["parts"]:
        n = 0
        for text in texts[part]:
            if text.startswith("§ "):
                continue
            n += 1
            quotes = [] if (part, n) in QUOTED_NARRATION else list(re.finditer(pat, text))
            who = cast.get((part, n), [])
            assert len(quotes) == len(who), (part, n, len(quotes), len(who))
            used.add((part, n))
            pieces, at = [], 0
            for m, s in zip(quotes, who):
                pieces += [(N, text[at:m.start()]), (s, m.group())]
                at = m.end()
            pieces.append((N, text[at:]))
            assert "".join(t for _, t in pieces) == text
            for s, t in pieces:
                if any(c.isalnum() for c in t):
                    rows.append({"id": len(rows) + 1, "part": part, "paragraph": n, "speaker": s, "text": t.strip()})
            mine = "".join(r["text"] for r in rows if (r["part"], r["paragraph"]) == (part, n))
            assert re.sub(r"\W", "", mine) == re.sub(r"\W", "", text), (part, n)
    assert set(cast) <= used
    return rows


RU = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
EN = json.load(open("translation_en.json", encoding="utf-8"))
ru = script(RU, r"«[^»]*»", CAST, "Повесть о Петре и Февронии Муромских. Ермолай-Еразм.")
en = script(EN, r"“[^”]*”", EN_CAST, "The Tale of Peter and Fevronia of Murom, by Yermolai-Erazm.")
dump(ru, f"{P}_voice_script_ru.json")
dump(en, f"{P}_voice_script.json")
assert {r["speaker"] for r in ru} == {r["speaker"] for r in en} == set(VOICES)
dump({k: {"voice": v, "style": ""} for k, v in VOICES.items()}, "voices_gemini.json")

# scenes are tied to the row ids of the English script
start = lambda part, n: next(r["id"] for r in en if (r["part"], r["paragraph"]) == (part, n))
SCENES = [("I", 1, "1_serpent"), ("I", 10, "2_sword"), ("I", 11, "1_serpent"), ("II", 2, "3_loom"), ("II", 9, "4_flax"), ("III", 3, "5_crumbs"), ("III", 7, "6_trees"), ("IV", 2, "7_veil"), ("IV", 3, "8_coffin")]
B["scenes"] = [{"id": start(p, n), "art": a} for p, n, a in SCENES]
B["focus"] = {a: [[0.3, 0.55], [0.7, 0.6], [0.5, 0.45]] for _, _, a in SCENES}
B["fx"], B["music"] = {}, "calm"
assert all(os.path.exists(f"art/{s['art']}.svg") for s in B["scenes"]), "draw the pictures first"
dump(B["scenes"], "scenes.json")
dump(B, "book.json")
for name, rows in (("RU", ru), ("EN", en)):
    print(name, len(rows), "rows,", sum(len(r["text"].split()) for r in rows), "words,", sum(len(r["text"]) for r in rows), "characters")
