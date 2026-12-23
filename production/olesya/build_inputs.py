#!/usr/bin/env python3
"""Olesya (Kuprin, 1898): chapters_ru.json + segs_ru.json (clean_src.py, segment.py) and the hand-written translation in en/<chapter>.py
-> translation_en.json, source_clean.json, Olesya_voice_script.json/.md, voices_kokoro.json.  Run in this folder: python3 build_inputs.py
Markup in EN: {Y:...} Yarmola, {O:...} Olesya, {M:...} Manuilikha, {E:...} the constable Yevpsikhy Afrikanovich, {X:...} another man, {W:...} a peasant woman;
everything outside braces is the narrator (Ivan Timofeyevich himself, telling it in the first person)."""
import json, re
PARTS = "I II III IV V VI VII VIII IX X XI XII XIII XIV".split()
NAMES = {"I": "The Forester's Lessons", "II": "The Witch of the Marsh", "III": "The Cabin on Hen's Legs", "IV": "The Cards", "V": "The Charm",
         "VI": "Evenings in the Forest", "VII": "Notice to Quit", "VIII": "The Constable and the Gun", "IX": "The Fever", "X": "The Moonlit Clearing",
         "XI": "A Proposal", "XII": "Trinity Day", "XIII": "The Hare and the Wolf", "XIV": "The Hail"}
# lines of verse or a sentence broken by the source: (first, last) of the pieces joined into one paragraph (numbers as printed by show.py)
MERGE = {"III": [(52, 55, " / ")], "IV": [(49, 50, " ")], "VI": [(38, 39, " ")], "XII": [(7, 10, " / "), (12, 15, " / "), (16, 20, " / ")], "XIII": [(2, 3, " / ")]}
SPK = {"Y": "YARMOLA", "O": "OLESYA", "M": "MANUILIKHA", "E": "YEVPSIKHY", "X": "MAN", "W": "WOMAN"}
segs = {r["part"]: r["paragraphs"] for r in json.load(open("segs_ru.json", encoding="utf-8"))}
MARK = re.compile(r"\{(\w+):(.*?)\}", re.S)
plain = lambda s: MARK.sub(lambda m: m.group(2), s)
T, S, rows, n = {}, [], [], 0
for part in PARTS:
    ns = {}; exec(open(f"en/{part}.py", encoding="utf-8").read(), ns); EN = ns["EN"]
    ru, absorbed = {}, set()
    for i, p in enumerate(segs[part], 1): ru[i] = p
    for a, b, sep in MERGE.get(part, []):
        ru[a] = sep.join(ru[k] for k in range(a, b + 1)); absorbed |= set(range(a + 1, b + 1))
    keys = [i for i in range(1, len(segs[part]) + 1) if i not in absorbed]
    assert sorted(EN) == keys, (part, sorted(set(keys) ^ set(EN)))
    T[part] = [plain(EN[i]) for i in keys]
    S.append({"part": part, "paragraphs": [ru[i] for i in keys], "other_blocks": []})
    for k, i in enumerate(keys, 1):
        pieces, pos = [], 0
        for m in MARK.finditer(EN[i]):
            if EN[i][pos:m.start()]: pieces.append(("NARRATOR", EN[i][pos:m.start()]))
            pieces.append((SPK[m.group(1)], m.group(2))); pos = m.end()
        if EN[i][pos:]: pieces.append(("NARRATOR", EN[i][pos:]))
        out = []
        for sp, tx in pieces:
            tx = tx.strip()
            if not tx: continue
            if not re.search(r"\w", tx) and out: out[-1][1] += tx; continue      # a lone full stop or comma rejoins the row before it
            if out and out[-1][0] == sp: out[-1][1] += " " + tx; continue
            out.append([sp, tx])
        for sp, tx in out:
            n += 1; rows.append({"id": n, "part": part, "paragraph": k, "speaker": sp, "text": tx})
json.dump(T, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(S, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(rows, open("Olesya_voice_script.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
with open("Olesya_voice_script.md", "w", encoding="utf-8") as f:
    cur = None
    for r in rows:
        if r["part"] != cur: cur = r["part"]; f.write(f"\n## {cur} · {NAMES[cur]}\n\n")
        f.write(f"**{r['speaker']}**: {r['text']}\n\n")
json.dump({"NARRATOR": {"voice": "bm_george", "speed": 0.95, "lang": "en-gb"},
           "OLESYA": {"voice": "bf_isabella", "speed": 0.97, "lang": "en-gb"},
           "MANUILIKHA": {"voice": "bf_emma", "speed": 0.86, "lang": "en-gb"},
           "YARMOLA": {"voice": "bm_fable", "speed": 0.93, "lang": "en-gb"},
           "YEVPSIKHY": {"voice": "bm_lewis", "speed": 0.9, "lang": "en-gb"},
           "MAN": {"voice": "bm_daniel", "speed": 1.05, "lang": "en-gb"},
           "WOMAN": {"voice": "bf_emma", "speed": 1.05, "lang": "en-gb"}}, open("voices_kokoro.json", "w"), indent=1)
tot = 0
for p in PARTS:
    w = sum(len(x.split()) for x in T[p]); tot += w; print(p, NAMES[p], w, "words", round(w / 150, 1), "min")
print(len(rows), "segments,", tot, "English words,", round(tot / 150), "min at 150 wpm")
from collections import Counter; print(Counter(r["speaker"] for r in rows))
