#!/usr/bin/env python3
"""The Stationmaster: from source_clean.json (the Russian) and tr/stationmaster.txt (the English, one paragraph a line, speaker marks |V| etc.,
picture marks @name) writes translation_en.json, scenes.json, the English and Russian voice scripts and, only when they do not exist yet, the Gemini
voice tables (hand-set voices are never overwritten; a speaker that is missing is added). The Russian text is cut, never changed.
Text without a mark belongs to the narrator (Titular Counsellor A. G. N.). A mark @name in the middle of a line starts a new row (same speaker) and a
new scene; the Russian rows are cut at the places listed in CUTS so that both scripts have the same rows."""
import json, os, re, sys
sys.path.insert(0, "../pipeline")
sys.dont_write_bytecode = True
import ru_split

P = "The_Stationmaster"
SPK = {"N": "NARRATOR", "V": "SAMSON VYRIN", "D": "DUNYA", "M": "MINSKY", "W": "THE MAID", "C": "COACHMAN", "R": "DRIVER", "Y": "YOUNG MAN",
       "B": "BREWER'S WIFE", "K": "VANKA"}
source = json.load(open("source_clean.json", encoding="utf-8"))

# ---- Russian: who says each quoted piece (in order; N = the narrator himself in quotation marks)
QSPK = {("I", 6): "VVNVV", ("II", 2): "NNVVNVN", ("II", 4): "VV", ("II", 6): "VV", ("II", 7): "R", ("II", 8): "VV", ("II", 9): "MVVVMM",
        ("II", 10): "Y", ("II", 11): "VVCCVCVV", ("II", 12): "VWWWWDMM", ("II", 13): "VV", ("III", 2): "NBNBNB", ("III", 9): "KKDKDK",
        ("III", 10): "K", ("III", 12): "KK", ("III", 5): "K", ("III", 7): "K"}
NEST = {("III", 9)}                                   # the lady's words inside the boy's quotation („...“) are Dunya's
SPLIT_Q = {("II", 13): "заключил он,"}               # an attribution inside a quotation: the narrator says it
CUTS = {("I", 6): ["Они изображали историю", "В другой яркими", "Далее, промотавшийся", "Наконец представлено", "в перспективе повар", "Под каждой картинкой"],
        ("II", 4): ["Три года тому назад", "Между тем лошади пришли"], ("II", 8): ["Едва оправясь от болезни"], ("II", 12): ["В комнате прекрасно-убранной"]}


def merge(segs):
    """[(spk, text, brk)] -> rows: adjacent pieces of one speaker are joined unless the second begins a forced new row."""
    out = []
    for s, t, brk in segs:
        t = t.strip()
        if not t:
            continue
        if out and out[-1][0] == s and not brk:
            out[-1][1] += " " + t
        else:
            out.append([s, t, brk])
    return out


# ---- English
T, en_segs, part, pending, scenes_by_key = {}, {}, None, None, {}
for line in open("tr/stationmaster.txt", encoding="utf-8").read().split("\n"):
    if not line.strip():
        continue
    if line.startswith("== "):
        part = line[3:].strip(); T[part] = []; continue
    if re.fullmatch(r"@\w+", line.strip()):
        pending = line.strip()[1:]; continue
    n = len(T[part]) + 1
    spk, cur, art, segs = "N", "", pending, []
    pending = None
    for tok in re.split(r"(\|[A-Z]\||@\w+)", line):
        if re.fullmatch(r"\|[A-Z]\|", tok):
            if cur.strip():
                segs.append((spk, cur, art)); art = None
            spk, cur = tok[1], ""
        elif re.fullmatch(r"@\w+", tok):
            if cur.strip():
                segs.append((spk, cur, art))
            cur, art = "", tok[1:]
        else:
            cur += tok
    if cur.strip():
        segs.append((spk, cur, art))
    T[part].append(" ".join(c.strip() for _, c, _ in segs))
    en_segs[(part, n)] = [(SPK[s], c, a is not None, a) for s, c, a in segs]

assert list(T) == [x["part"] for x in source], list(T)
for x in source:
    assert len(T[x["part"]]) == len(x["paragraphs"]), (x["part"], len(x["paragraphs"]), len(T[x["part"]]))
    for k, (ru, en) in enumerate(zip(x["paragraphs"], T[x["part"]]), 1):
        a, b = len(ru.split()), len(en.split())
        if a > 8 and not 0.95 <= b / a <= 1.9:
            print("CHECK length", x["part"], k, a, b, ru[:50], "|", en[:50])

rows, scenes = [], []
for x in source:
    for n in range(1, len(x["paragraphs"]) + 1):
        # merge with the art attached to the first piece of each row
        out = []
        for s, c, brk, a in en_segs[(x["part"], n)]:
            c = c.strip()
            if out and out[-1]["speaker"] == s and not brk:
                out[-1]["text"] += " " + c
            else:
                out.append({"speaker": s, "text": c, "art": a})
        for r in out:
            rows.append({"id": len(rows) + 1, "part": x["part"], "paragraph": n, "speaker": r["speaker"], "text": r["text"]})
            if r["art"]:
                scenes.append({"id": rows[-1]["id"], "art": r["art"]})

# ---- Russian rows
rurows = []
for x in source:
    for n, text in enumerate(x["paragraphs"], 1):
        key = (x["part"], n)
        if key not in QSPK:
            pieces = [("N", text)]
        else:
            raw = ru_split.cut_guillemets(text)
            pieces = []
            for k, t in raw:
                if pieces and not any(c.isalnum() for c in t):
                    pieces[-1] = (pieces[-1][0], pieces[-1][1] + t)
                else:
                    pieces.append((k, t))
            if key in NEST:
                new = []
                for k, t in pieces:
                    if k == "Q" and "„" in t:
                        for i, bit in enumerate(re.split(r"(„[^“]*“[.,!?…;:]*)", t)):
                            if bit.strip():
                                new.append(("Q", bit))
                    else:
                        new.append((k, t))
                pieces = new
            if key in SPLIT_Q:
                new = []
                for k, t in pieces:
                    if k == "Q" and SPLIT_Q[key] in t:
                        i = t.index(SPLIT_Q[key])
                        new += [("Q", t[:i]), ("N", SPLIT_Q[key]), ("Q", t[i + len(SPLIT_Q[key]):])]
                    else:
                        new.append((k, t))
                pieces = new
        qs = list(QSPK.get(key, ""))
        segs = []
        for k, t in pieces:
            segs.append(("NARRATOR" if k == "N" else SPK[qs.pop(0)], t, False))
        assert not qs, (key, "speakers left", [t[:25] for _, t, _ in segs])
        for sub in CUTS.get(key, []):
            for i, (s, t, b) in enumerate(segs):
                if sub in t:
                    j = t.index(sub)
                    assert j > 0
                    segs[i:i + 1] = [(s, t[:j], b), (s, t[j:], True)]
                    break
            else:
                sys.exit(f"cut {sub!r} not found in {key}")
        for s, t, b in merge(segs):
            rurows.append({"id": len(rurows) + 1, "part": x["part"], "paragraph": n, "speaker": s, "text": t})
        got = "".join(r["text"] for r in rurows if (r["part"], r["paragraph"]) == key)
        assert "".join(got.split()) == "".join(text.split()), key


def seq(rr):
    d = {}
    for r in rr:
        d.setdefault((r["part"], r["paragraph"]), []).append(r["speaker"])
    return d


a, b = seq(rows), seq(rurows)
bad = [(k, a[k], b.get(k)) for k in a if a[k] != b.get(k)]
for x in bad:
    print("MISMATCH", x)
assert not bad and len(rows) == len(rurows)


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

V = {"NARRATOR": "Sadaltager", "SAMSON VYRIN": "Zubenelgenubi", "DUNYA": "Aoede", "MINSKY": "Orus", "THE MAID": "Despina", "COACHMAN": "Alnilam",
     "DRIVER": "Algenib", "YOUNG MAN": "Fenrir", "BREWER'S WIFE": "Gacrux", "VANKA": "Puck"}
assert {r["speaker"] for r in rows} == set(V) == {r["speaker"] for r in rurows}, {r["speaker"] for r in rows} ^ set(V)
for f in ("voices_gemini_en.json", "voices_gemini.json"):
    have = json.load(open(f, encoding="utf-8")) if os.path.exists(f) else {}
    for k, v in V.items():
        have.setdefault(k, {"voice": v, "style": ""})
    dump(have, f)

W = r"[^\W\d_]+(?:[-’'][^\W\d_]+)*"
we = sum(len(re.findall(W, p)) for k in T for p in T[k])
wr = sum(len(re.findall(W, p)) for x in source for p in x["paragraphs"])
print("RU words", wr, "| EN words", we, "| about", round(we / 150, 1), "min | paragraphs", sum(map(len, T.values())), "| rows", len(rows), len(rurows), "| scenes", len(scenes), "| pictures", len({s["art"] for s in scenes}))
cum, cw = {}, 0
for r in rows:
    cum[r["id"]] = cw; cw += len(r["text"].split())
marks = [cum[s["id"]] for s in scenes] + [cw]
print("scene seconds:", [(s["art"], round((b - a) / 150 * 60)) for s, a, b in zip(scenes, marks, marks[1:])])
