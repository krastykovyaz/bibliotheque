#!/usr/bin/env python3
"""Ruslan and Ludmila: chunks.json (Russian, from clean_src.py + chunk.py) + the English prose rendering in tr/*.py (written by hand,
stanza by stanza) -> source_clean.json (Russian blocks, lines joined with newlines), translation_en.json, the voice script and the voices.
Markup in the English: {PR:..} Prince Vladimir, {RU:..} Ruslan, {LU:..} Ludmila, {FI:..} Finn, {FA:..} Farlaf, {RO:..} Rogdai, {RA:..} Ratmir,
{NA:..} Naina, {CH:..} Chernomor, {HE:..} the Head, {SI:..} the singer of the castle, {PE:..} the people; the rest is the narrator.
Run in this folder: python3 build_inputs.py"""
import json, re, importlib.util
chunks = json.load(open("chunks.json", encoding="utf-8"))
def load(f, n):
    spec = importlib.util.spec_from_file_location("m", "tr/" + f); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return getattr(m, n)
EN = {"I": {**load("I_a.py", "A"), **load("I_b.py", "B")}, "II": load("II.py", "A"), "III": load("III.py", "A"), "IV": load("IV.py", "A"), "V": load("V.py", "A"), "VI": load("VI.py", "A")}
PARTS = ["I", "II", "III", "IV", "V", "VI"]
NAMES = {"I": "The Feast and the Stolen Bride", "II": "The Rivals and the Magic Garden", "III": "The Cap and the Giant Head", "IV": "The Castle of Maidens", "V": "The Beard and the Treachery", "VI": "The Living Water"}
SPK = {"PR": "PRINCE", "RU": "RUSLAN", "LU": "LUDMILA", "FI": "FINN", "FA": "FARLAF", "RO": "ROGDAI", "RA": "RATMIR", "NA": "NAINA", "CH": "CHERNOMOR", "HE": "HEAD", "SI": "SINGER", "PE": "CROWD"}
MARK = re.compile(r"\{(\w+):(.*?)\}", re.S)
plain = lambda s: MARK.sub(lambda m: m.group(2), s)
T, S, rows, n, first_id = {}, [], [], 0, {}
for part in PARTS:
    assert sorted(EN[part]) == list(range(len(chunks[part]))), part
    T[part] = [plain(EN[part][i]) for i in range(len(chunks[part]))]
    S.append({"part": part, "paragraphs": [c["text"] for c in chunks[part]], "other_blocks": []})
    for i in range(len(chunks[part])):
        pieces, pos, t = [], 0, EN[part][i]
        for m in MARK.finditer(t):
            if t[pos:m.start()]: pieces.append(("NARRATOR", t[pos:m.start()]))
            pieces.append((SPK[m.group(1)], m.group(2))); pos = m.end()
        if t[pos:]: pieces.append(("NARRATOR", t[pos:]))
        out = []
        for sp, tx in pieces:
            tx = tx.strip()
            if not tx: continue
            if not re.search(r"\w", tx) and out: out[-1][1] += tx; continue     # a lone closing quote or full stop rejoins the row before it
            if out and out[-1][0] == sp: out[-1][1] += " " + tx; continue
            out.append([sp, tx])
        for sp, tx in out:
            n += 1; rows.append({"id": n, "part": part, "paragraph": i + 1, "speaker": sp, "text": tx})
            first_id.setdefault((part, i), n)
json.dump(T, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(S, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(rows, open("Ruslan_and_Ludmila_voice_script.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump({f"{p}:{i}": v for (p, i), v in first_id.items()}, open("first_row_ids.json", "w"), indent=0)
with open("Ruslan_and_Ludmila_voice_script.md", "w", encoding="utf-8") as f:
    cur = None
    for r in rows:
        if r["part"] != cur: cur = r["part"]; f.write(f"\n## Canto {cur} · {NAMES[cur]}\n\n")
        f.write(f"**{r['speaker']}**: {r['text']}\n\n")
V = lambda v, s: {"voice": v, "speed": s, "lang": "en-gb"}
json.dump({"NARRATOR": V("bm_george", 0.97), "RUSLAN": V("bm_lewis", 0.97), "LUDMILA": V("bf_emma", 1.0), "FINN": V("bm_fable", 0.9),
           "PRINCE": V("bm_fable", 0.84), "FARLAF": V("bm_fable", 1.06), "CHERNOMOR": V("bm_fable", 1.12), "ROGDAI": V("bm_daniel", 1.04),
           "RATMIR": V("bm_daniel", 0.92), "HEAD": V("bm_daniel", 0.78), "NAINA": V("bf_isabella", 0.88), "SINGER": V("bf_isabella", 1.0),
           "CROWD": V("bm_lewis", 1.08)}, open("voices_kokoro.json", "w"), indent=1)
for p in PARTS: print(p, NAMES[p], sum(len(x.split()) for x in T[p]), "words")
tot = sum(len(x.split()) for v in T.values() for x in v)
print(len(rows), "segments,", tot, "English words, about", round(tot / 165 + len(rows) * .0 + sum(len(v) for v in T.values()) * .75 / 60), "min")
from collections import Counter; print(Counter(r["speaker"] for r in rows))
