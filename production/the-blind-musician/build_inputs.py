#!/usr/bin/env python3
"""The Blind Musician: chapters_ru.json (clean_src.py) and the translation in en/<part>.py ->
translation_en.json, source_clean.json, The_Blind_Musician_voice_script.json/.md, ..._voice_script_ru.json, voices_kokoro.json, voices_gemini.json.
Run in this folder.  Markup in en/: {X:...} Maxim, {A:...} the mother, {B:...} Petrus as a child, {P:...} Pyotr grown, {E:...} Evelina,
{I:...} Iokhim, {Y:...} Yegor, {M:...} another man, {W:...} another woman; outside braces: the narrator.
"§ ..." paragraphs (section numerals) are printed in the PDF and not read aloud.
The Russian voice script is made only by cutting the Russian paragraphs (pipeline/ru_split.py); no character of the text is changed."""
import json, os, re, sys
from collections import Counter
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pipeline"))
import ru_split
P = "The_Blind_Musician"
PARTS = "I II III IV V VI VII VIII".split()
NAMES = {"I": "Born in the Dark", "II": "Iokhim's Pipe", "III": "Evelina", "IV": "The Colours", "V": "By the Old Mill", "VI": "The Bell-Tower and the Road",
         "VII": "The Son", "VIII": "Epilogue: The Debut"}
SPK = {"X": "MAXIM", "A": "ANNA", "B": "BOY", "P": "PYOTR", "E": "EVELINA", "I": "IOKHIM", "Y": "YEGOR", "M": "MAN", "W": "WOMAN"}
ru = json.load(open("chapters_ru.json", encoding="utf-8"))
MARK = re.compile(r"\{(\w):(.*?)\}", re.S)
plain = lambda s: MARK.sub(lambda m: m.group(2), s)
T, S, rows, n = {}, [], [], 0
for part in PARTS:
    ns = {}; exec(open(f"en/{part}.py", encoding="utf-8").read(), ns); EN = ns["EN"]
    keys = [i for i, p in enumerate(ru[part], 1) if not p.startswith("§")]
    assert sorted(EN) == keys, (part, sorted(set(keys) ^ set(EN)))
    T[part] = [plain(EN[i]) if i in EN else p for i, p in enumerate(ru[part], 1)]
    assert not any("{" in t or "}" in t for t in T[part]), part
    S.append({"part": part, "paragraphs": ru[part], "other_blocks": []})
    for i in keys:
        pieces, pos = [], 0
        for m in MARK.finditer(EN[i]):
            if EN[i][pos:m.start()]: pieces.append(("NARRATOR", EN[i][pos:m.start()]))
            pieces.append((SPK[m.group(1)], m.group(2))); pos = m.end()
        if EN[i][pos:]: pieces.append(("NARRATOR", EN[i][pos:]))
        out = []
        for sp, tx in pieces:
            tx = tx.strip()
            if not tx: continue
            if not re.search(r"\w", tx) and out: out[-1][1] += tx; continue
            if out and out[-1][0] == sp: out[-1][1] += " " + tx; continue
            out.append([sp, tx])
        for sp, tx in out:
            n += 1; rows.append({"id": n, "part": part, "paragraph": i, "speaker": sp, "text": tx})
json.dump(T, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(S, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(rows, open(f"{P}_voice_script.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
with open(f"{P}_voice_script.md", "w", encoding="utf-8") as f:
    cur = None
    for r in rows:
        if r["part"] != cur: cur = r["part"]; f.write(f"\n## {cur} · {NAMES[cur]}\n\n")
        f.write(f"**{r['speaker']}**: {r['text']}\n\n")

# ---- Russian voice script: the same parts and paragraph numbers; the English script says who speaks in each paragraph
by = {}
for r in rows: by.setdefault((r["part"], r["paragraph"]), []).append(r["speaker"])
rrows = []
for part in PARTS:
    for i, text in enumerate(ru[part], 1):
        if text.startswith("§"): continue
        who = by[(part, i)]
        chars = [x for x in who if x != "NARRATOR"]
        if not chars: pieces = [("N", text)]
        elif len(chars) == len(who) == 1: pieces = [("Q", text)]
        else: pieces = ru_split.cut(text)
        merged = []
        for k, t in pieces:
            if merged and (not any(c.isalnum() for c in t) or merged[-1][0] == k): merged[-1] = (merged[-1][0], merged[-1][1] + t)
            else: merged.append((k, t))
        q = 0
        for k, t in merged:
            sp = "NARRATOR"
            if k == "Q" and chars: sp = chars[min(q, len(chars) - 1)]; q += 1
            rrows.append({"id": len(rrows) + 1, "part": part, "paragraph": i, "speaker": sp, "text": t.strip()})
        assert ru_split.norm("".join(r["text"] for r in rrows if (r["part"], r["paragraph"]) == (part, i))) == ru_split.norm(text), (part, i)
assert ru_split.norm("".join(r["text"] for r in rrows)) == ru_split.norm("".join(x for s in S for x in s["paragraphs"] if not x.startswith("§")))
json.dump(rrows, open(f"{P}_voice_script_ru.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

v = lambda voice, speed, lang="en-gb": {"voice": voice, "speed": speed, "lang": lang}
json.dump({"NARRATOR": v("bm_george", 0.93), "MAXIM": v("bm_lewis", 0.92), "ANNA": v("bf_emma", 0.95), "BOY": v("bf_alice", 1.0),
           "PYOTR": v("bm_fable", 0.95), "EVELINA": v("bf_isabella", 0.97), "IOKHIM": v("bm_daniel", 0.92), "YEGOR": v("am_onyx", 0.95, "en-us"),
           "MAN": v("bm_daniel", 1.02), "WOMAN": v("bf_lily", 1.0)}, open("voices_kokoro.json", "w"), indent=1)
json.dump({k: {"voice": g, "style": ""} for k, g in {"NARRATOR": "Sulafat", "MAXIM": "Algenib", "ANNA": "Despina", "BOY": "Leda", "PYOTR": "Iapetus",
           "EVELINA": "Aoede", "IOKHIM": "Schedar", "YEGOR": "Enceladus", "MAN": "Achird", "WOMAN": "Kore"}.items()},
          open("voices_gemini.json", "w"), indent=1)

tot = 0
for p in PARTS:
    w = sum(len(x.split()) for x in T[p] if not x.startswith("§")); tot += w; print(p, NAMES[p], w, "words, about", round(w / 175), "min")
print(len(rows), "English segments,", len(rrows), "Russian rows,", tot, "English words, about", round(tot / 175), "min")
print(Counter(r["speaker"] for r in rows))
print("RU", Counter(r["speaker"] for r in rrows))
