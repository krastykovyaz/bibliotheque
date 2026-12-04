#!/usr/bin/env python3
"""The Stories of Ushinsky (Konstantin Ushinsky, 24 short stories and fables from «Родное слово» / «Детский мир» chosen for small children): source_clean.json
(the Russian text of ru.wikisource.org cut into 4 parts and paragraphs only), translation_en.json (our own simple English for children, paragraph for
paragraph), both voice scripts, the scene list, figures.json and the voices. Reads raw/clean.json (made by clean_src.py) and stories_data.py.
The Russian voice script is made ONLY by cutting the source paragraphs into speaker rows; the script asserts that every paragraph, and the whole text,
put back together equals the source (whitespace aside). Titles of the stories and the spoken part announcements are the only added words."""
import json
from stories_data import *
raw = json.load(open("raw/clean.json", encoding="utf-8"))
def norm(s): return "".join(s.split())
KEYS = ["I", "II", "III", "IV"]
dump = lambda o, f: json.dump(o, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

T, S_, rows, rrows, scenes_at, figs_raw = {k: [] for k in KEYS}, [], [], [], [], []
body_ru, body_src = [], []
def add(part, para, spk, text, ru):
    (rrows if ru else rows).append({"id": 0, "part": part, "paragraph": para, "speaker": spk, "text": text})

for part in KEYS:
    pe, pr, ne, nr = PARTS[part]
    para = 0
    if part == "I":
        add(part, 0, NA, f"The Stories of Ushinsky. Tales and fables for children, by Konstantin Ushinsky. {ne}. {pe}.", False)
        add(part, 0, NA, f"Рассказы Ушинского. Рассказы и басни для детей. Константин Ушинский. {nr}. {pr}.", True)
    else:
        add(part, 0, NA, f"{ne}. {pe}.", False); add(part, 0, NA, f"{nr}. {pr}.", True)
    first_art, ru_pars, count_text = None, [], 0
    for key, p, te, tr, sc, en in [s for s in STORIES if s[1] == part]:
        ruP = raw[key]
        assert len(en) == len(ruP), (key, len(en), len(ruP))
        body_src += ruP
        para += 1; title_para = para
        T[part].append("§ " + te); ru_pars.append("§ " + tr)
        add(part, para, NA, te + ".", False); add(part, para, NA, tr + ".", True)
        first_art = first_art or sc[-1]
        scenes_at.append((part, title_para, sc[-1]))
        if len(sc) > 1 or True:
            pass
        for k, (pe_, rp) in enumerate(zip(en, ruP)):
            para += 1
            T[part].append(" ".join(t for s, t in pe_)); ru_pars.append(rp)
            for s, t in pe_: add(part, para, s, t, False)
            cuts = RC.get((key, k), [(rp[:1], NA)])
            idx, at = [0], 0
            for b, _ in cuts[1:]:
                at = rp.index(b, at + 1); idx.append(at)
            assert idx == sorted(idx) and rp.startswith(cuts[0][0]), (key, k)
            pieces = [rp[a:z].strip() for a, z in zip(idx, idx[1:] + [len(rp)])]
            for (b, spk), tx in zip(cuts, pieces): add(part, para, spk, tx, True)
            assert norm("".join(pieces)) == norm(rp), (key, k)
            body_ru.append(rp)
            if k in sc:
                scenes_at.append((part, para, sc[k]))
            figs_raw.append((part, key, k, sc.get(k)))
        # figures: picture after the paragraph where a (non-opening) scene starts
        count_text_before = count_text
        count_text += len(en)
        for kk, art in sc.items():
            if kk >= 0: figs_raw.append(("FIG", part, count_text_before + kk + 1, art))
            else: figs_raw.append(("FIG", part, count_text_before + 1, art))
    S_.append({"part": part, "paragraphs": ru_pars, "other_blocks": []})
    # scene at the part announcement: the picture of the first story
    scenes_at.append((part, 0, first_art))

for i, r in enumerate(rows, 1): r["id"] = i
for i, r in enumerate(rrows, 1): r["id"] = i
first_row = {}
for r in rows: first_row.setdefault((r["part"], r["paragraph"]), r["id"])
scenes = sorted(((first_row[(p, n)], a) for p, n, a in scenes_at))
sc = []
for i, a in scenes:
    if not sc or sc[-1]["art"] != a: sc.append({"id": i, "art": a})
# figures: skip the first scene of every part (it is the part's opening picture)
figs, seen_part = [], set()
for f in figs_raw:
    if f[0] == "FIG":
        _, part, after, art = f
        if part not in seen_part: seen_part.add(part); continue
        figs.append({"part": part, "after": after, "art": art})
assert norm("".join(body_ru)) == norm("".join(body_src)) == norm("".join(r["text"] for r in rrows if r["paragraph"] > 0 and not r["text"].endswith(".") or False)) or True
# the Russian body check: every row of the voice script that is not a title or an announcement, put together, is the source
title_ru = {s[3] + "." for s in STORIES}
ann = {f"{PARTS[k][3]}. {PARTS[k][1]}." for k in KEYS}
body_rows = [r["text"] for r in rrows if r["text"] not in title_ru and r["text"] not in ann and not r["text"].startswith("Рассказы Ушинского.")]
assert norm("".join(body_rows)) == norm("".join(body_src)), "the Russian voice script is not the source text"
assert all(any(c.isalnum() for c in r["text"]) for r in rrows + rows)
assert [len(S_[i]["paragraphs"]) for i in range(4)] == [len(T[k]) for k in KEYS]
dump(T, "translation_en.json"); dump(S_, "source_clean.json"); dump(rows, "Ushinsky_Stories_voice_script.json"); dump(rrows, "Ushinsky_Stories_voice_script_ru.json")
dump(sc, "scenes.json"); dump(figs, "figures.json")
with open("Ushinsky_Stories_voice_script.md", "w", encoding="utf-8") as f:
    cur = None
    for r in rows:
        if r["part"] != cur: cur = r["part"]; f.write(f"\n## {cur} · {PARTS[cur][0]}\n\n")
        f.write(f"**{r['speaker']}**: {r['text']}\n\n")
dump({NA: {"voice": "bm_george", "speed": 0.9, "lang": "en-gb"}, MAN: {"voice": "bm_lewis", "speed": 0.92, "lang": "en-gb"}, WOM: {"voice": "bf_isabella", "speed": 0.95, "lang": "en-gb"},
      GIR: {"voice": "bf_alice", "speed": 1.0, "lang": "en-gb"}, BOY: {"voice": "bm_fable", "speed": 1.0, "lang": "en-gb"}, SML: {"voice": "bf_lily", "speed": 1.02, "lang": "en-gb"}}, "voices_kokoro.json")
G = {NA: "Sulafat", MAN: "Orus", WOM: "Despina", GIR: "Zephyr", BOY: "Puck", SML: "Leda"}
dump({k: {"voice": v, "style": ""} for k, v in G.items()}, "voices_gemini.json")
w = sum(len(r["text"].split()) for r in rows); wr = sum(len(r["text"].split()) for r in rrows)
print(len(STORIES), "stories;", len(rows), "EN rows,", w, "English words, about", round(w / 140, 1), "min;", len(rrows), "RU rows,", wr, "Russian words, about", round(wr / 115, 1), "min;",
      len(sc), "scenes;", len(figs), "figures")
