#!/usr/bin/env python3
"""The Islanders (Zamyatin, 1917): chapters_ru.json (clean_src.py, from ru.wikisource) + en/chNN.py (the translation, written paragraph for
paragraph) -> translation_en.json, source_clean.json, The_Islanders_voice_script.json/.md and voices_kokoro.json.  Run in this folder.
Markup in EN: {D:} Dooley, {M:} Mrs Dooley, {C:} Campbell, {O:} O'Kelly, {L:} Lady Campbell, {X:} Macintosh, {T:} Didi,
{W:} a woman (Mrs Taylor, Nancy, Cecily, the Salvation Army officer), {V:}/{Y:}/{J:} other voices (crowd, doctor, referee); the rest is the narrator.
Section breaks (a paragraph '* * *') are left out of the audio and the text."""
import json, re
ch = json.load(open("chapters_ru.json", encoding="utf-8"))
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV", "XV", "XVI"]
NAMES = {"I": "The Foreign Body", "II": "The Pince-nez", "III": "Sunday Gentlemen", "IV": "The Highest Breed of Intellect", "V": "On the Porcelain Pug",
         "VI": "The Face of a Cultured Man", "VII": "The Steering Is Spoiled", "VIII": "Blue and Pink", "IX": "Very Well, Sir!", "X": "The Electric Iron",
         "XI": "Too Hot", "XII": "The Birth of Campbell", "XIII": "Foggy Adventures", "XIV": "The Waterman Pen", "XV": "The Grey-White Scales", "XVI": "The Triumphant Sun"}
RU_NAMES = {"I": "Инородное тело", "II": "Пенсне", "III": "Воскресные джентльмены", "IV": "Высшая порода интеллекта", "V": "О фарфоровом мопсе",
            "VI": "Лицо культурного человека", "VII": "Руль испорчен", "VIII": "Голубые и розовые", "IX": "Хорошо-с", "X": "Электрический утюг",
            "XI": "Слишком жарко", "XII": "Рождение Кембла", "XIII": "Туманные приключения", "XIV": "Перо системы Уотермана", "XV": "Серо-белая чешуя", "XVI": "Торжествующее солнце"}
SPK = {"D": "DOOLEY", "M": "MRS DOOLEY", "C": "CAMPBELL", "O": "OKELLY", "L": "LADY CAMPBELL", "X": "MACINTOSH", "T": "DIDI", "W": "WOMAN", "V": "VOICE", "Y": "VOICE", "J": "VOICE"}
MARK = re.compile(r"\{(\w+):(.*?)\}", re.S)
plain = lambda s: MARK.sub(lambda m: m.group(2), s)
T, S, rows, n = {}, [], [], 0
for c in ch:
    part = ROMAN[c["n"] - 1]
    ns = {}; exec(open(f"en/ch{c['n']:02d}.py", encoding="utf-8").read(), ns); en = ns["EN"]
    assert len(en) == len(c["paras"]), (c["n"], len(en), len(c["paras"]))
    keep = [i for i, p in enumerate(c["paras"]) if p != "* * *"]
    T[part] = [plain(en[i]) for i in keep]
    S.append({"part": part, "paragraphs": [c["paras"][i] for i in keep], "other_blocks": []})
    for k, i in enumerate(keep, 1):
        pieces, pos = [], 0
        for m in MARK.finditer(en[i]):
            if en[i][pos:m.start()]: pieces.append(("NARRATOR", en[i][pos:m.start()]))
            pieces.append((SPK[m.group(1)], m.group(2))); pos = m.end()
        if en[i][pos:]: pieces.append(("NARRATOR", en[i][pos:]))
        out = []
        for sp, tx in pieces:
            tx = tx.strip()
            if not tx: continue
            if not re.search(r"\w", tx) and out: out[-1][1] += tx; continue
            if out and out[-1][0] == sp: out[-1][1] += " " + tx; continue
            out.append([sp, tx])
        for sp, tx in out:
            n += 1; rows.append({"id": n, "part": part, "paragraph": k, "speaker": sp, "text": tx})
json.dump(T, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(S, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(rows, open("The_Islanders_voice_script.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
with open("The_Islanders_voice_script.md", "w", encoding="utf-8") as f:
    cur = None
    for r in rows:
        if r["part"] != cur: cur = r["part"]; f.write(f"\n## {cur} · {NAMES[cur]}\n\n")
        f.write(f"**{r['speaker']}**: {r['text']}\n\n")
json.dump({"NARRATOR": {"voice": "bm_george", "speed": 0.95, "lang": "en-gb"},
           "DOOLEY": {"voice": "bm_fable", "speed": 0.98, "lang": "en-gb"},
           "MRS DOOLEY": {"voice": "bf_emma", "speed": 1.0, "lang": "en-gb"},
           "CAMPBELL": {"voice": "bm_lewis", "speed": 0.85, "lang": "en-gb"},
           "OKELLY": {"voice": "bm_daniel", "speed": 1.1, "lang": "en-gb"},
           "LADY CAMPBELL": {"voice": "bf_isabella", "speed": 0.8, "lang": "en-gb"},
           "DIDI": {"voice": "bf_isabella", "speed": 1.1, "lang": "en-gb"},
           "MACINTOSH": {"voice": "bm_george", "speed": 1.15, "lang": "en-gb"},
           "WOMAN": {"voice": "bf_emma", "speed": 1.2, "lang": "en-gb"},
           "VOICE": {"voice": "bm_daniel", "speed": 0.9, "lang": "en-gb"}}, open("voices_kokoro.json", "w"), indent=1)
tot = 0
for p in T:
    w = sum(len(x.split()) for x in T[p]); tot += w; print(p, NAMES[p], w, "words")
print(len(rows), "segments,", tot, "English words, ~%.0f min at 150 wpm" % (tot / 150))
from collections import Counter; print(Counter(r["speaker"] for r in rows))
print("longest row:", max(len(r["text"].split()) for r in rows), "words")
if __name__ == "__main__":
    json.dump(RU_NAMES, open("ru_names.json", "w", encoding="utf-8"), ensure_ascii=False)
