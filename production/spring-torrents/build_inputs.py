#!/usr/bin/env python3
"""Spring Torrents: from source_clean.json (the Russian) and tr/0*.txt (the English: one paragraph a line, in the order of the Russian; "== I" opens a chapter (XIII = the Epilogue),
"|X|" switches the speaker, text before the first mark is the narrator's) and scenes_plan.json (make_art.py) writes translation_en.json, scenes.json, the English and the
Russian voice scripts and (only when missing or incomplete) the Gemini voice tables, plus glossary_all.txt (the tr/gloss_*.txt files joined).
The Russian text is only cut into rows, never changed. Hand-set voices in voices_gemini*.json are never overwritten: a speaker already there keeps its entry."""
import glob, json, os, re, sys
sys.path.insert(0, "../pipeline")
sys.dont_write_bytecode = True
import ru_split

P = "Spring_Torrents"
SPK = {"N": "NARRATOR", "S": "SANIN", "G": "GEMMA", "L": "FRAU LENORE", "P": "PANTALEONE", "E": "EMILIO", "K": "KLÜBER", "D": "DÖNHOF", "R": "RICHTER",
       "I": "IPPOLIT SIDOROVICH", "M": "MARIA NIKOLAEVNA", "U": "LUISA", "W": "A MAN", "Y": "A WOMAN"}
VOICES = {"NARRATOR": ("Sulafat", "a warm, unhurried storyteller of a nineteenth-century novel, with a faint ache of memory"),
          "SANIN": ("Alnilam", "an impulsive, warm-hearted, honest young Russian of twenty-two, ardent and a little naive; weary and bitter as an old man in the opening"),
          "GEMMA": ("Leda", "a proud, beautiful, clear-voiced young Italian woman of nineteen, direct, passionate and a little imperious"),
          "FRAU LENORE": ("Vindemiatrix", "a kind, anxious, voluble middle-aged German-Italian shopkeeper's widow, motherly and tearful"),
          "PANTALEONE": ("Zubenelgenubi", "a pompous, comic, quavering old Italian singer, theatrical, with grand gestures and a cracked voice"),
          "EMILIO": ("Puck", "an eager, gentle, enthusiastic boy of sixteen, bright and quick"),
          "KLÜBER": ("Sadaltager", "a stiff, self-satisfied, prim and priggish young German shop manager, correct and cold"),
          "DÖNHOF": ("Algenib", "an arrogant, drawling, insolent young German officer, bored and sneering"),
          "RICHTER": ("Gacrux", "a stiff, formal Prussian officer, curt and correct"),
          "IPPOLIT SIDOROVICH": ("Charon", "a heavy, sleepy, drawling, sulky rich Russian, lazy and peevish"),
          "MARIA NIKOLAEVNA": ("Callirrhoe", "a bold, quick-witted, fascinating young Russian woman, teasing, coarse and sensual, with a ringing laugh"),
          "LUISA": ("Laomedeia", "a young Italian servant girl, simple and quick"),
          "A MAN": ("Achird", "a plain man: waiter, servant, coachman, porter or passer-by"),
          "A WOMAN": ("Kore", "a plain woman of the people")}
# Russian paragraphs the automatic cut cannot place: the strings at which a new piece starts (the speakers come from the English rows)
CUTS = {}
# hand-made cuts live in cuts_manual.json: {"PART:n": ["text where piece 2 starts", "text where piece 3 starts", ...]} (each string occurs once in the paragraph)
if os.path.exists("cuts_manual.json"):
    for _k, _v in json.load(open("cuts_manual.json", encoding="utf-8")).items():
        _p, _n = _k.rsplit(":", 1)
        CUTS[(_p, int(_n))] = _v
source = json.load(open("source_clean.json", encoding="utf-8"))
KEYS = [x["part"] for x in source]

# scenes: (part, paragraph) -> picture
plan = {(s["part"], s["paragraph"]): s["art"] for s in json.load(open("scenes_plan.json"))}
T, rows, scenes, part = {}, [], [], None
for f in sorted(glob.glob("tr/0*.txt")):
    for line in open(f, encoding="utf-8").read().split("\n"):
        if not line.strip():
            continue
        if line.startswith("== "):
            part = line[3:].strip(); T[part] = []; continue
        bits = re.split(r"\|(\w)\|", line)
        segs = ([("N", bits[0])] if bits[0].strip() else []) + [(bits[i], bits[i + 1]) for i in range(1, len(bits) - 1, 2)]
        T[part].append(" ".join(t.strip() for _, t in segs))
        merged = []
        for c, t in segs:
            if merged and merged[-1][0] == c:
                merged[-1][1] += " " + t.strip()
            else:
                merged.append([c, t.strip()])
        first = True
        for c, t in merged:
            rows.append({"id": len(rows) + 1, "part": part, "paragraph": len(T[part]), "speaker": SPK[c], "text": t})
            if first and (part, len(T[part])) in plan:
                scenes.append({"id": rows[-1]["id"], "art": plan.pop((part, len(T[part])))})
            first = False
assert not plan, ("scene positions not found", plan)
assert list(T) == KEYS, list(T)
for x in source:
    assert len(T[x["part"]]) == len(x["paragraphs"]), (x["part"], len(x["paragraphs"]), len(T[x["part"]]))
    for n, (ru, en) in enumerate(zip(x["paragraphs"], T[x["part"]]), 1):
        a, b = len(ru.split()), len(en.split())
        if a > 8 and not 0.8 <= b / a <= 1.7:
            print("CHECK length", x["part"], n, a, b, ru[:50], "|", en[:50])


MISMATCH = []


def dp_cut(fine, want, key, en_len):
    """Groups the fine pieces (kind, text) into len(want) consecutive groups, each as close as possible to the wanted kind (N narrator / Q speech): minimises the characters
    whose kind differs from the wanted one, then the distance between the Russian and the English share of the paragraph. The result is also logged in cuts_auto.json."""
    n, k = len(fine), len(want)
    if n < k:
        print("TOO FEW PIECES", key, want, [(a, t[:30]) for a, t in fine]); return None
    ln = [len(t) for _, t in fine]
    tot = sum(ln); cum = [0]
    for x in ln: cum.append(cum[-1] + x)
    etot = sum(en_len); ecum = [0]
    for x in en_len: ecum.append(ecum[-1] + x)
    INF = 10 ** 9
    best = [[(INF, None)] * (n + 1) for _ in range(k + 1)]
    best[0][0] = (0, None)
    for g_ in range(1, k + 1):
        for j in range(g_, n + 1):
            for i in range(g_ - 1, j):
                if best[g_ - 1][i][0] >= INF:
                    continue
                bad = sum(ln[x] for x in range(i, j) if fine[x][0] != want[g_ - 1])
                dev = abs(cum[j] / tot - ecum[g_] / etot) * 3
                c = best[g_ - 1][i][0] + bad * 100 + dev
                if c < best[g_][j][0]:
                    best[g_][j] = (c, i)
    j, groups = n, []
    for g_ in range(k, 0, -1):
        i = best[g_][j][1]
        groups.append((i, j)); j = i
    groups.reverse()
    pieces = ["".join(t for _, t in fine[i:j]) for i, j in groups]
    bad = [sum(ln[x] for x in range(i, j) if fine[x][0] != want[g_]) for g_, (i, j) in enumerate(groups)]
    if any(bad):
        MISMATCH.append((key, want, bad, [p[:25] for p in pieces]))
    AUTO[f"{key[0]}:{key[1]}"] = [p[:40] for p in pieces]
    return pieces


AUTO = {}

# ---- Russian: cut where the speaker changes; the speakers are those of the English rows of the same paragraph
by, en_len = {}, {}
for r in rows:
    by.setdefault((r["part"], r["paragraph"]), []).append(r["speaker"])
    en_len.setdefault((r["part"], r["paragraph"]), []).append(len(r["text"]) + 1)
norm = ru_split.norm
ru, warn = [], []
for x in source:
    for n, text in enumerate(x["paragraphs"], 1):
        key = (x["part"], n)
        spk = by[key]
        if set(spk) == {"NARRATOR"}:
            pieces = [text]; spk = ["NARRATOR"]
        elif len(spk) == 1:
            pieces = [text]
        elif key in CUTS:
            at = [0] + [text.index(w) for w in CUTS[key]]
            assert all(text.count(w) == 1 for w in CUTS[key]), key
            pieces = [text[a:b] for a, b in zip(at, at[1:] + [len(text)])]
        else:
            pk = ru_split.cut(text)
            fixed = []
            for k, t in pk:                      # a piece without a letter goes to the previous one
                if fixed and not any(c.isalnum() for c in t):
                    fixed[-1] = (fixed[-1][0], fixed[-1][1] + t)
                else:
                    fixed.append((k, t))
            if len(fixed) == len(spk):
                pieces = [t for _, t in fixed]
            else:
                m = []
                for k, t in fixed:
                    if m and m[-1][0] == k:
                        m[-1] = (k, m[-1][1] + t)
                    else:
                        m.append((k, t))
                want = ["N" if s == "NARRATOR" else "Q" for s in spk]
                if [k for k, _ in m] == want:
                    pieces = [t for _, t in m]
                else:
                    pieces = dp_cut(fixed, want, key, en_len[key])
        if pieces is None:
            continue
        assert len(pieces) == len(spk), (key, spk, [p[:30] for p in pieces])
        assert norm("".join(pieces)) == norm(text), key
        for s, p in zip(spk, pieces):
            body = p.lstrip("— ").strip()
            attr = body[:1].islower() and bool(ru_split.ATTR.search(" ".join(body.split()[:6])))
            if len(spk) > 1 and s != "NARRATOR" and attr:
                warn.append((key, s, p[:60]))
            ru.append({"id": len(ru) + 1, "part": x["part"], "paragraph": n, "speaker": s, "text": p.strip()})
json.dump(AUTO, open("cuts_auto.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
for w in warn:
    print("CHECK cut", w)
for mm in MISMATCH:
    print("MISMATCH", mm)
if len(ru) != len(rows) or [(r["part"], r["paragraph"], r["speaker"]) for r in ru] != [(r["part"], r["paragraph"], r["speaker"]) for r in rows]:
    print("RUSSIAN ROWS DO NOT YET MATCH THE ENGLISH ROWS:", len(ru), len(rows)); sys.exit(1)


def dump(o, f):
    json.dump(o, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


dump(T, "translation_en.json")
dump(scenes, "scenes.json")
dump(rows, f"{P}_voice_script.json")
dump(ru, f"{P}_voice_script_ru.json")
with open(f"{P}_voice_script.md", "w", encoding="utf-8") as f:
    cur = None
    for r in rows:
        if r["part"] != cur:
            cur = r["part"]; f.write(f"\n## {cur}\n\n")
        f.write(f"**{r['speaker']}**: {r['text']}\n\n")

# voice tables: made once, then kept; a new speaker is added, an existing entry is never touched
used = {r["speaker"] for r in rows + ru}
assert used <= set(VOICES), used - set(VOICES)
for fn in ("voices_gemini_en.json", "voices_gemini.json"):
    have = json.load(open(fn, encoding="utf-8")) if os.path.exists(fn) else {}
    new = {k: {"voice": VOICES[k][0], "style": VOICES[k][1]} for k in VOICES if k in used and k not in have}
    if new or not have:
        dump({**have, **new}, fn)
        print(fn, "written" if not have else f"added {list(new)}")
    else:
        print(fn, "kept as it is")

# glossary lines of the translators, joined (phrase | meaning), sorted, doubles dropped
seen, lines = set(), []
for f in sorted(glob.glob("tr/gloss_*.txt")):
    for l in open(f, encoding="utf-8").read().split("\n"):
        if "|" in l and l.split("|")[0].strip().lower() not in seen:
            seen.add(l.split("|")[0].strip().lower()); lines.append(l.strip())
open("glossary_all.txt", "w", encoding="utf-8").write("\n".join(lines) + "\n")

W = r"[^\W\d_]+(?:[-’'][^\W\d_]+)*"
words = lambda s: len(re.findall(W, s))
we = {k: sum(words(p) for p in T[k]) for k in KEYS}
wr = {x["part"]: sum(words(p) for p in x["paragraphs"]) for x in source}
print("RU words", sum(wr.values()), "| EN words", sum(we.values()), "| about", round(sum(we.values()) / 150), "min at 150 wpm | paragraphs", sum(map(len, T.values())),
      "| rows", len(rows), len(ru), "| scenes", len(scenes), "| pictures", len({s["art"] for s in scenes}), "| gloss", len(lines))
cum = 0
for k in KEYS:
    cum += we[k]
    print(f"  {k:>5}  RU {wr[k]:5}  EN {we[k]:5}  {we[k] / 150:5.1f} min   cumulative {cum / 150:6.1f} min")
cw, cumw = 0, {}
for r in rows:
    cumw[r["id"]] = cw; cw += words(r["text"])
marks = [cumw[s["id"]] for s in scenes] + [cw]
mins = [(s["art"], round((b - a) / 150, 1)) for s, a, b in zip(scenes, marks, marks[1:])]
print("longest scenes:", sorted(mins, key=lambda m: -m[1])[:8], "; shortest:", sorted(mins, key=lambda m: m[1])[:4], "; average", round(sum(m for _, m in mins) / len(mins), 2))
