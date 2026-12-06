#!/usr/bin/env python3
"""Krylov's Fables for Children (23 fables of Ivan Krylov chosen for small children, 4 parts): source_clean.json (the Russian lines of ru.wikisource.org kept as
lines, grouped as the English paragraphs), translation_en.json (our own English verse, paragraph for paragraph), both voice scripts, the scene list, figures.json
and the voices. Reads raw/clean.json (made by clean_src.py) and fables_data.py.
The Russian voice script is made ONLY by cutting the source lines between speakers (fables_data.py: spk and mix); the script asserts that all rows put back together
equal the source (whitespace aside). Fable titles and the spoken part announcements are the only added Russian words."""
import json, re
from fables_data import F, PARTS

raw = json.load(open("raw/clean.json", encoding="utf-8"))
norm = lambda s: "".join(s.split())
KEYS = list(PARTS)
dump = lambda o, f: json.dump(o, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
NA = "NARRATOR"
T, S_, rows, rrows = {k: [] for k in KEYS}, {k: [] for k in KEYS}, [], []
scenes_at, fig_pos, body_src, body_rows = [], [], [], []
tpar = {k: 0 for k in KEYS}      # non-title paragraphs counted per part (for the figures)


def add(lst, part, para, spk, text): lst.append({"id": 0, "part": part, "paragraph": para, "speaker": spk, "text": text})


def pieces(text):
    out = []
    for ln in text.strip("\n").split("\n"):
        m = re.match(r"\[([A-Z0-9]+)\] ?(.*)$", ln)
        if m: out.append([NA if m.group(1) == "N" else m.group(1), m.group(2)])
        else: out[-1][1] += "\n" + ln
    return out


def ru_pieces(lines, a, b, spk, mix):
    """speaker rows for lines a..b: runs of the same speaker; a line may change speaker in the middle (mix)"""
    base = {}
    for x, y, s in spk:
        for i in range(x, y + 1): base[i] = s
    segs = []
    for i in range(a, b + 1):
        s0 = base.get(i, NA)
        parts, line, pos, cur = [], lines[i], 0, s0
        for sub, s in mix.get(i, []):
            j = line.index(sub, pos)
            parts.append((cur, line[pos:j])); pos, cur = j, (NA if s == "N" else s)
        parts.append((cur, line[pos:]))
        for s, t in parts:
            if t.strip(): segs.append((s, t.strip(), i))
    out = []                                   # merge runs of one speaker; inside a line pieces are joined with a space, between lines with a newline
    for s, t, i in segs:
        if out and out[-1][0] == s: out[-1][1] += ("\n" if i != out[-1][2] else " ") + t; out[-1][2] = i
        else: out.append([s, t, i])
    return [(s, t) for s, t, _ in out]


for p in KEYS:
    pe, pr, ne, nr = PARTS[p]
    para = 0
    if p == "I":
        add(rows, p, 0, NA, f"Fables for Children, by Ivan Krylov. Twenty-three little stories about animals, in verse, each with a moral at the end. Make yourself comfortable, and listen. {ne}. {pe}.")
        add(rrows, p, 0, NA, f"Басни для детей. Иван Крылов. {nr}. {pr}.")
    else:
        add(rows, p, 0, NA, f"{ne}. {pe}."); add(rrows, p, 0, NA, f"{nr}. {pr}.")
    first_art = None
    for f in [x for x in F if x["part"] == p]:
        lines = raw[f["key"]]["lines"]
        para += 1
        T[p].append("§ " + f["en"]); S_[p].append("§ " + f["ru"])
        add(rows, p, para, NA, f["en"] + "."); add(rrows, p, para, NA, f["ru"] + ".")
        first_art = first_art or f["art"]
        scenes_at.append((p, para, f["art"]))
        covered = 0
        for k, (a, b, text) in enumerate(f["paras"]):
            assert a == covered, (f["key"], a, covered)
            covered = b + 1
            para += 1; tpar[p] += 1
            pcs = pieces(text)
            T[p].append("\n".join(t for s, t in pcs))
            S_[p].append("\n".join(lines[a:b + 1]))
            for s, t in pcs: add(rows, p, para, s, t.replace("\n", " "))
            for s, t in ru_pieces(lines, a, b, f["spk"], f["mix"]): add(rrows, p, para, s, t); body_rows.append(t)
            if k == 0: fig_pos.append((p, f["key"], tpar[p], f["art"]))
        assert covered == len(lines), (f["key"], covered, len(lines))
        body_src += lines
    scenes_at.append((p, 0, first_art))

for lst in (rows, rrows):
    for i, r in enumerate(lst, 1): r["id"] = i
rows.append({"id": len(rows) + 1, "part": "IV", "paragraph": 999, "speaker": NA, "text": "And that is the end of our fables. Thank you for listening, and sleep well."})
first_row = {}
for r in rows: first_row.setdefault((r["part"], r["paragraph"]), r["id"])
sc = []
for i, a in sorted((first_row[(p, n)], a) for p, n, a in scenes_at):
    if not sc or sc[-1]["art"] != a: sc.append({"id": i, "art": a})
# figures: one picture per fable after its first paragraph; the first fable of every part is the part's opening picture (no extra figure)
figs, seen = [], set()
for p, key, after, art in fig_pos:
    if p not in seen: seen.add(p); continue
    figs.append({"part": p, "after": after, "art": art})
assert norm("".join(body_rows)) == norm("".join(body_src)), "the Russian voice script is not the source text"
assert all(any(c.isalnum() for c in r["text"]) for r in rows + rrows)
assert [len(S_[k]) for k in KEYS] == [len(T[k]) for k in KEYS]
dump(T, "translation_en.json"); dump([{"part": k, "paragraphs": S_[k], "other_blocks": []} for k in KEYS], "source_clean.json")
dump(rows, "Krylov_Fables_voice_script.json"); dump(rrows, "Krylov_Fables_voice_script_ru.json"); dump(sc, "scenes.json"); dump(figs, "figures.json")
with open("Krylov_Fables_voice_script.md", "w", encoding="utf-8") as f:
    cur = None
    for r in rows:
        if r["part"] != cur: cur = r["part"]; f.write(f"\n## {cur} · {PARTS[cur][0]}\n\n")
        f.write(f"**{r['speaker']}**: {r['text']}\n\n")
V = lambda v, s=0.95: {"voice": v, "speed": s, "lang": "en-gb"}
KOK = {NA: V("bm_george", .9), "FOX": V("bf_emma", .95), "FROG": V("bf_lily", 1.02), "PAL": V("bf_alice"), "MONKEY": V("bf_isabella", 1.0), "BEAR": V("bm_lewis", .82),
       "SHAVKA": V("bm_daniel", 1.0), "PUG": V("bf_alice", 1.05), "DRAGONFLY": V("bf_lily", 1.0), "ANT": V("bm_daniel", .92), "DONKEY": V("bm_fable", .86),
       "NIGHTINGALE": V("bf_lily", 1.05), "LEAVES": V("bf_alice", 1.0), "ROOTS": V("bm_lewis", .82), "RAVEN": V("bm_fable", .92), "PIG": V("bf_isabella", .92),
       "OAK": V("bm_lewis", .8), "WOLF": V("bm_lewis", .85), "LAMB": V("bf_lily", 1.0), "MOUSE": V("bf_lily", 1.04), "LION": V("bm_fable", .82), "RAT": V("bm_daniel", .92),
       "DOVE": V("bm_fable", 1.0), "COOK": V("bm_lewis", .9), "BARBOS": V("bm_daniel", .95), "ZHUZHU": V("bf_isabella", 1.0), "FRIEND": V("bm_fable", .95),
       "VISITOR": V("bm_daniel", 1.0), "MECH": V("bm_lewis", .9), "CROWD": V("bm_daniel", 1.0), "KITE": V("bm_fable", 1.0), "BUTTERFLY": V("bf_lily", 1.0)}
GEM = {NA: "Sulafat", "FOX": "Despina", "FROG": "Leda", "PAL": "Zephyr", "MONKEY": "Aoede", "BEAR": "Charon", "SHAVKA": "Fenrir", "PUG": "Autonoe", "DRAGONFLY": "Callirrhoe",
       "ANT": "Orus", "DONKEY": "Algieba", "NIGHTINGALE": "Leda", "LEAVES": "Zephyr", "ROOTS": "Charon", "RAVEN": "Puck", "PIG": "Kore", "OAK": "Umbriel", "WOLF": "Charon",
       "LAMB": "Leda", "MOUSE": "Leda", "LION": "Algieba", "RAT": "Orus", "DOVE": "Puck", "COOK": "Achird", "BARBOS": "Fenrir", "ZHUZHU": "Vindemiatrix", "FRIEND": "Puck",
       "VISITOR": "Iapetus", "MECH": "Sadaltager", "CROWD": "Fenrir", "KITE": "Puck", "BUTTERFLY": "Callirrhoe"}
used = {r["speaker"] for r in rows} | {r["speaker"] for r in rrows}
assert used <= set(KOK), used - set(KOK)
dump({k: v for k, v in KOK.items() if k in used}, "voices_kokoro.json")
dump({k: {"voice": v, "style": ""} for k, v in GEM.items() if k in used}, "voices_gemini.json")
w = sum(len(r["text"].split()) for r in rows); wr = sum(len(r["text"].split()) for r in rrows)
print(len(F), "fables;", len(rows), "EN rows,", w, "English words, about", round(w / 140, 1), "min;", len(rrows), "RU rows,", wr, "Russian words, about", round(wr / 115, 1), "min;", len(sc), "scenes;", len(figs), "figures")
print({k: len(v) for k, v in T.items()}, sorted(used))
