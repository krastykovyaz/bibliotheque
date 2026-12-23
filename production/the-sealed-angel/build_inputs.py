#!/usr/bin/env python3
"""A Hero of Our Time: from source_clean.json (the Russian) and tr/A1..A4.txt (the English: one paragraph a line, in the order of the Russian; "== KEY" opens a part,
"@name" before a line starts a picture there, "# SCENE: ..." under it describes it, "|X|" switches the speaker, "§ " marks a heading line, "# GLOSS term | text" is a glossary entry)
writes translation_en.json, scenes.json, scene_briefs.json, glossary_raw.json, the English and the Russian voice scripts and (only when missing or incomplete) the Gemini voice tables.
The Russian text is only cut into rows, never changed. Hand-set voices in voices_gemini*.json are never overwritten: a speaker already there keeps its entry.
The translators marked a picture about every 350-450 words; neighbouring pictures are merged so that a scene is at most MAXW English words (about 4 minutes): the first marker stays."""
import json, os, re, sys
sys.path.insert(0, "../pipeline")
sys.dont_write_bytecode = True
import ru_split

P = "The_Sealed_Angel"
MAXW = 600
SPK = {"N": "NARRATOR", "M": "MARK", "H": "INNKEEPER", "L": "LUKA", "I": "MIKHAILITSA", "P": "PIMEN", "R": "MARAI", "V": "PAMVA", "Y": "YAKOV", "E": "ENGLISH_LADY", "X": "MAN", "Z": "WOMAN"}
VOICES = {"NARRATOR": "Charon", "MARK": "Algenib", "INNKEEPER": "Rasalgethi", "LUKA": "Fenrir", "MIKHAILITSA": "Sulafat", "PIMEN": "Puck", "MARAI": "Sadaltager",
          "PAMVA": "Iapetus", "YAKOV": "Umbriel", "ENGLISH_LADY": "Vindemiatrix", "MAN": "Zubenelgenubi", "WOMAN": "Gacrux"}
FILES = ["tr/T1.txt", "tr/T2.txt", "tr/T3.txt", "tr/T4.txt"]
# Russian paragraphs the automatic cut cannot place: the strings at which a new piece starts (the speakers come from the English rows). Filled in after the first run.
CUTS, DASHALL = {}, set()
try:
    exec(open("cuts.py", encoding="utf-8").read())
except FileNotFoundError:
    pass

def align(fixed, spk, opens):
    """The Russian pieces [(kind, text)] (kind N = the author's words, Q = speech) grouped into len(spk) consecutive runs, one per English segment; a boundary should fall
    where the kind changes (cost 0), a boundary between two pieces of the same kind costs 1 (N|N 2); a segment of another speaker than the narrating voice may only hold speech.
    Returns the texts, or None if there is no grouping."""
    n, m = len(fixed), len(spk)
    if n < m:
        return None
    kinds = [k for k, _ in fixed]
    INF = 10 ** 6
    best = {}
    def go(i, j):          # segment i starts at piece j
        if i == m:
            return (0, []) if j == n else (INF, None)
        if (i, j) in best:
            return best[(i, j)]
        res = (INF, None)
        for e in range(j + 1, n - (m - i - 1) + 1):          # segment i = pieces j..e-1
            if kinds[j] != opens[i]:
                continue          # the English segment opens with a quotation mark exactly when its first Russian piece is speech
            c = 0
            if i + 1 < m:
                a, b = kinds[e - 1], kinds[e]
                c = 0 if a != b else (2 if a == "N" else 1)
            sub = go(i + 1, e)
            if sub[0] + c < res[0]:
                res = (sub[0] + c, [e] + sub[1])
        best[(i, j)] = res
        return res
    cost, ends = go(0, 0)
    if ends is None:
        return None
    out, a = [], 0
    for e in ends:
        out.append("".join(t for _, t in fixed[a:e])); a = e
    return out


source = json.load(open("source_clean.json", encoding="utf-8"))
KEYS = [x["part"] for x in source]

INL = re.compile(r"\{\{@([a-z0-9_]+)\|([^}]*)\}\}")
T, rows, markers, gloss = {}, [], [], []
pending, notes = None, {}
part = None
for f in FILES:
    for line in open(f, encoding="utf-8").read().split("\n"):
        if not line.strip():
            continue
        if line.startswith("# GLOSS"):
            a, _, b = line[len("# GLOSS"):].partition("|"); gloss.append([a.strip(), b.strip()]); continue
        if line.startswith("# SCENE:"):
            notes[pending] = line[8:].strip(); continue
        if line.startswith("#"):
            continue
        if line.startswith("== "):
            part = line[3:].strip(); T.setdefault(part, []); continue
        if line.startswith("@"):
            pending = line[1:].strip(); markers.append([pending, part, len(T[part]) + 1]); continue
        if line.startswith("§ "):
            T[part].append(line); segs = [("N", line[2:])]
        else:
            bits = re.split(r"\|(\w)\|", line)
            assert not bits[0].strip(), line[:60]
            segs = [(bits[i], bits[i + 1]) for i in range(1, len(bits) - 1, 2)]
            T[part].append(" ".join(INL.sub("", t).strip() for _, t in segs))
        merged = []
        for c, t in segs:
            pieces = INL.split(t)             # text, name, note, text, name, note, text ...
            lst = [(pieces[0], None)] + [(pieces[i + 2], (pieces[i], pieces[i + 1])) for i in range(1, len(pieces) - 2, 3)]
            for tx, art in lst:
                if not tx.strip():
                    continue
                if merged and merged[-1][0] == c and art is None:
                    merged[-1][1] += " " + tx.strip()
                else:
                    merged.append([c, tx.strip(), art])
        for c, t, art in merged:
            rows.append({"id": len(rows) + 1, "part": part, "paragraph": len(T[part]), "speaker": SPK[c], "text": t, "_art": art})
rows.sort(key=lambda r: (KEYS.index(r["part"]), r["paragraph"]))
for i, r in enumerate(rows, 1):
    r["id"] = i
inline = [(r["id"], r["_art"]) for r in rows if r["_art"]]
inl_keys = {(r["part"], r["paragraph"]) for r in rows if r["_art"]}
for r in rows:
    r.pop("_art")
for x in source:
    assert len(T[x["part"]]) == len(x["paragraphs"]), (x["part"], len(x["paragraphs"]), len(T[x["part"]]))
    for n, (ru, en) in enumerate(zip(x["paragraphs"], T[x["part"]]), 1):
        assert ru.startswith("§ ") == en.startswith("§ "), (x["part"], n)

W = r"[^\W\d_]+(?:[-’'][^\W\d_]+)*"
words = lambda s: len(re.findall(W, s))
# ---- scenes: merge neighbouring markers up to MAXW words
first_row = {}
for r in rows:
    first_row.setdefault((r["part"], r["paragraph"]), r["id"])
pw = {k: [words(p) for p in T[k]] for k in KEYS}
gl, base = [], {}
for k in KEYS:
    base[k] = len(gl); gl += pw[k]
pre = [0]
for w in gl:
    pre.append(pre[-1] + w)
markers.sort(key=lambda m: (KEYS.index(m[1]), m[2]))
pos = lambda m: base[m[1]] + m[2] - 1            # global paragraph index (0-based) of a marker
end = lambda m: len(gl)
span = lambda m1, m2: pre[pos(m2) if m2 else len(gl)] - pre[pos(m1)]
kept = []
for j, m in enumerate(markers):
    nxt = markers[j + 1] if j + 1 < len(markers) else None
    if not kept or m[1] != kept[-1][1] or span(kept[-1], nxt) > MAXW:
        kept.append(m)
scenes, briefs = [], []
for i, m in enumerate(kept):
    nxt = kept[i + 1] if i + 1 < len(kept) else None
    scenes.append({"id": first_row[(m[1], m[2])], "art": m[0]})
    names = [x[0] for x in markers if pos(m) <= pos(x) and (nxt is None or pos(x) < pos(nxt))]
    briefs.append({"art": m[0], "part": m[1], "paragraph": m[2], "words": span(m, nxt), "notes": [notes.get(n, "") for n in names], "merged": names})
assert all(first_row.get((k, 1)) in {s["id"] for s in scenes} for k in KEYS), "every part must start with a picture"
# inline markers (a hard break inside a long paragraph: a new row of the same speaker starts a picture)
rowby = {r["id"]: r for r in rows}
for rid, (name, note) in inline:
    scenes.append({"id": rid, "art": name})
    briefs.append({"art": name, "part": rowby[rid]["part"], "paragraph": rowby[rid]["paragraph"], "words": 0, "notes": [note], "merged": [name]})
scenes.sort(key=lambda s: s["id"])
briefs.sort(key=lambda b: next(s["id"] for s in scenes if s["art"] == b["art"]))
cwr, acc = {}, 0
for r in rows:
    cwr[r["id"]] = acc; acc += words(r["text"])
sid = [(cwr[s["id"]], s["art"]) for s in scenes] + [(acc, None)]
for b in briefs:
    i = next(j for j, x in enumerate(sid) if x[1] == b["art"])
    b["words"] = sid[i + 1][0] - sid[i][0]


# ---- Russian: cut where the speaker changes; the speakers are those of the English rows of the same paragraph
by, opens, enrows = {}, {}, {}
for r in rows:
    by.setdefault((r["part"], r["paragraph"]), []).append(r["speaker"])
    enrows.setdefault((r["part"], r["paragraph"]), []).append(r["text"])
    opens.setdefault((r["part"], r["paragraph"]), []).append("Q" if r["text"][:1] in "“‘" else "N")
norm = ru_split.norm
aligned, viadash = [], []
ru, warn, todo = [], [], 0
for x in source:
    for n, text in enumerate(x["paragraphs"], 1):
        key = (x["part"], n)
        spk = by[key]
        if text.startswith("§ "):
            pieces = [text[2:]]
        elif len(spk) == 1:
            pieces = [text]
        elif key in inl_keys and key not in CUTS and len(set(spk)) == 1:
            ws = [words(t) for t in enrows[key]]
            sents = re.split(r"(?<=[.!?…»])\s+(?=[А-ЯЁ«—])", text)
            tot, acc2, cuts_, goal, si = sum(len(q.split()) for q in sents), 0, [], 0, 0
            targets = [sum(ws[:i + 1]) / sum(ws) for i in range(len(ws) - 1)]
            pos_ = 0
            for tgt in targets:
                while si < len(sents) - 1 and (acc2 + len(sents[si].split())) / tot < tgt:
                    acc2 += len(sents[si].split()); si += 1
                cuts_.append(si); 
            cut_idx = []
            run = 0
            starts = []
            for q in sents:
                starts.append(text.index(q, run)); run = starts[-1] + len(q)
            at = [0] + [starts[c] for c in cuts_]
            assert at == sorted(set(at)) and len(at) == len(spk), (key, at, len(spk))
            pieces = [text[a:b] for a, b in zip(at, at[1:] + [len(text)])]
        elif key in DASHALL:
            at = [0] + [m.start() + 1 for m in re.finditer(r" — ", text)]
            pieces = [text[a:c] for a, c in zip(at, at[1:] + [len(text)])]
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
            got0 = align(fixed, spk, opens[key])
            at = [0] + [m.start() + 1 for m in re.finditer(r" — ", text)]
            dash = [text[a:b] for a, b in zip(at, at[1:] + [len(text)])]
            if got0:
                pieces = got0
            elif text.startswith("— ") and len(dash) == len(spk) and all(
                    not (words(d) > 3 and not 0.5 <= words(e) / words(d) <= 2.6) for d, e in zip(dash, enrows[key])):
                pieces = dash; viadash.append(key)           # cut at every dash: attributions begin with a small letter
            else:
                m = []
                for k, t in fixed:      # neighbouring pieces of the same kind are one piece
                    if m and m[-1][0] == k:
                        m[-1] = (k, m[-1][1] + t)
                    else:
                        m.append((k, t))
                got = align(fixed, spk, opens[key])
                if got:
                    pieces = got; aligned.append(key)
                else:
                    print("ADD CUTS", key, [s[:3] for s in spk], [t[:36] for _, t in m]); todo += 1
                    continue
        assert len(pieces) == len(spk), (key, spk, [p[:30] for p in pieces])
        assert norm("".join(pieces)) == norm(text[2:] if text.startswith("§ ") else text), key
        for s, p in zip(spk, pieces):
            ru.append({"id": len(ru) + 1, "part": x["part"], "paragraph": n, "speaker": s, "text": p.strip()})
print("aligned by the kind of piece:", len(aligned), "| cut at every dash:", len(viadash), viadash)
if todo:
    json.dump(rows, open("_rows_tmp.json", "w", encoding="utf-8"), ensure_ascii=False)
    print(todo, "paragraphs need CUTS (cuts.py; showcut.py part:n shows the paragraph)"); sys.exit(1)
assert len(ru) == len(rows)
for a, b in zip(ru, rows):
    assert (a["part"], a["paragraph"], a["speaker"]) == (b["part"], b["paragraph"], b["speaker"]), (a, b)


def dump(o, f):
    json.dump(o, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


dump(T, "translation_en.json")
dump(scenes, "scenes.json")
dump(briefs, "scene_briefs.json")
dump(gloss, "glossary_raw.json")
dump(rows, f"{P}_voice_script.json")
dump(ru, f"{P}_voice_script_ru.json")
with open(f"{P}_voice_script.md", "w", encoding="utf-8") as f:
    cur = None
    for r in rows:
        if r["part"] != cur:
            cur = r["part"]; f.write(f"\n## {cur}\n\n")
        f.write(f"**{r['speaker']}**: {r['text']}\n\n")
used = {r["speaker"] for r in rows + ru}
assert used <= set(VOICES), used - set(VOICES)
for fn in ("voices_gemini_en.json", "voices_gemini.json"):
    have = json.load(open(fn, encoding="utf-8")) if os.path.exists(fn) else {}
    new = {k: {"voice": VOICES[k], "style": ""} for k in VOICES if k in used and k not in have}
    if new or not have:
        dump({**have, **new}, fn); print(fn, "written" if not have else f"added {list(new)}")
    else:
        print(fn, "kept as it is")
we = {k: sum(pw[k]) for k in KEYS}
wr = {x["part"]: sum(words(p) for p in x["paragraphs"]) for x in source}
print("RU words", sum(wr.values()), "| EN words", sum(we.values()), "| about", round(sum(we.values()) / 150), "min at 150 wpm | paragraphs", sum(map(len, T.values())),
      "| rows", len(rows), len(ru), "| markers", len(markers), "-> scenes", len(scenes))
cum = 0
for k in KEYS:
    cum += we[k]
    print(f"  {k:>8}  RU {wr[k]:5}  EN {we[k]:5}  {we[k] / 150:5.1f} min   cumulative {cum / 150:6.1f} min")
ws = [b["words"] for b in briefs]
print("scene words: min", min(ws), "max", max(ws), "avg", sum(ws) // len(ws), "| glossary lines", len(gloss))
