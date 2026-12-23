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

P = "A_Hero_of_Our_Time"
MAXW = 600
SPK = {"N": "NARRATOR", "M": "MAXIM_MAXIMYCH", "P": "PECHORIN", "G": "GRUSHNITSKY", "W": "WERNER", "Y": "PRINCESS_MARY", "L": "PRINCESS_LIGOVSKAYA", "V": "VERA", "B": "BELA",
       "K": "KAZBICH", "A": "AZAMAT", "U": "VULICH", "S": "SMUGGLER_GIRL", "J": "YANKO", "O": "BLIND_BOY", "H": "OLD_WOMAN", "D": "DRAGOON_CAPTAIN", "E": "ELDER", "X": "MAN", "Z": "WOMAN"}
VOICES = {"NARRATOR": "Charon", "MAXIM_MAXIMYCH": "Algenib", "PECHORIN": "Orus", "GRUSHNITSKY": "Fenrir", "WERNER": "Sadaltager", "PRINCESS_MARY": "Leda",
          "PRINCESS_LIGOVSKAYA": "Gacrux", "VERA": "Vindemiatrix", "BELA": "Kore", "KAZBICH": "Iapetus", "AZAMAT": "Puck", "VULICH": "Algieba", "SMUGGLER_GIRL": "Autonoe",
          "YANKO": "Umbriel", "BLIND_BOY": "Sadachbia", "OLD_WOMAN": "Sulafat", "DRAGOON_CAPTAIN": "Achird", "ELDER": "Rasalgethi", "MAN": "Zubenelgenubi", "WOMAN": "Zephyr"}
FILES = ["tr/A1.txt", "tr/A2.txt", "tr/A3.txt", "tr/A4.txt"]
# Russian paragraphs the automatic cut cannot place: the strings at which a new piece starts (the speakers come from the English rows). Filled in after the first run.
CUTS, DASHALL = {}, set()
try:
    exec(open("cuts.py", encoding="utf-8").read())
except FileNotFoundError:
    pass
OFF = 5          # the Foreword (4 paragraphs) and its heading now open part I: cuts.py was written for the numbering of Bela alone
CUTS = {(k, n + OFF if k == "I" else n): v for (k, n), v in CUTS.items()}
DASHALL = {(k, n + OFF if k == "I" else n) for k, n in DASHALL}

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
MONTH = re.compile(r"^§ (?:May|June|July) \d+")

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
            T[part].append(line); segs = [("P" if part == "IV" and MONTH.match(line) else "N", line[2:])]
        else:
            bits = re.split(r"\|(\w)\|", line)
            assert not bits[0].strip(), line[:60]
            segs = [(bits[i], bits[i + 1]) for i in range(1, len(bits) - 1, 2)]
            T[part].append(" ".join(t.strip() for _, t in segs))
        merged = []
        for c, t in segs:
            if not t.strip():
                continue
            if merged and merged[-1][0] == c:
                merged[-1][1] += " " + t.strip()
            else:
                merged.append([c, t.strip()])
        for c, t in merged:
            rows.append({"id": len(rows) + 1, "part": part, "paragraph": len(T[part]), "speaker": SPK[c], "text": t})
# the Foreword goes in front of "Bela" in part I, under its own heading
fw = len(T["Foreword"])
for r in rows:
    if r["part"] == "I":
        r["paragraph"] += fw + 1
    elif r["part"] == "Foreword":
        r["part"] = "I"; r["paragraph"] += 1
rows.append({"id": 0, "part": "I", "paragraph": 1, "speaker": "NARRATOR", "text": "Author’s Foreword"})
for m in markers:
    if m[1] == "I":
        m[2] += fw + 1
    elif m[1] == "Foreword":
        m[1] = "I"; m[2] = 1 if m[2] == 1 else m[2] + 1
T["I"] = ["§ Author’s Foreword"] + T["Foreword"] + T["I"]
del T["Foreword"]
T = {k: T[k] for k in KEYS}
rows.sort(key=lambda r: (KEYS.index(r["part"]), r["paragraph"]))      # the files come in the order A1 (Foreword, I), A2 (II, III, V), A3 and A4 (IV)
for i, r in enumerate(rows, 1):
    r["id"] = i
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
