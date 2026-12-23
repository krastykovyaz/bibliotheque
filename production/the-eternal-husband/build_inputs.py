#!/usr/bin/env python3
"""The Eternal Husband: from source_clean.json (the Russian) and tr/0*.txt (the English: one paragraph a line, in the order of the Russian; "== I" opens a chapter (I..XVII),
"|X|" switches the speaker, text before the first mark is the narrator's) and scenes_plan.json (make_art.py) writes translation_en.json, scenes.json, the English and the
Russian voice scripts and (only when missing or incomplete) the Gemini voice tables, plus glossary_all.txt (the tr/gloss_*.txt files joined).
The Russian text is only cut into rows, never changed. Hand-set voices in voices_gemini*.json are never overwritten: a speaker already there keeps its entry."""
import glob, json, os, re, sys
sys.path.insert(0, "../pipeline")
sys.dont_write_bytecode = True
import ru_split

P = "The_Eternal_Husband"
from speakers import SPK, VOICES
# Russian paragraphs the automatic cut cannot place: the strings at which a new piece starts (the speakers come from the English rows)
CUTS = {("III", 92): ["с наслаждением перебивал"], ("VII", 126): ["— опять в пьяном", "— теперь вот что-с"], ("XII", 34): ["— кричали две средние", "— он говорит, что мы"]}

VERB = re.compile(r"\b\w+(ил|ыл|ал|ел|ул|ла|ли|ло|ся|лся|лась|лись)\b", re.I)


def _lstrip(p):
    return p.lstrip("— «»„“-… ")


def _score(piece, kind, first):
    body = _lstrip(piece)
    low = body[:1].islower()
    startd = piece.lstrip().startswith("—")
    startq = piece.lstrip()[:1] in ("«", "„")
    startp = piece.lstrip().startswith("(")
    words = " ".join(body.split()[:6])
    verb = bool(VERB.search(words)) or bool(ru_split.ATTR.search(words))
    if kind == "N":
        sc = 0
        if first and not startd and not startq: sc += 3
        if not first and startd: sc += (2 if low else -4)
        if not first and startd and verb: sc += 2
        if startq: sc -= 4
        if startp: sc += 4
        if first and startd: sc -= 3
        if piece.rstrip().endswith("?") or piece.rstrip().endswith("!"): sc -= 1
        return sc
    sc = 0
    if first and (startd or startq): sc += 3
    if first and not startd and not startq: sc -= 4
    if not first and startd and not low: sc += 3
    if not first and startd and low and verb: sc -= 3
    if not first and startd and low and not verb: sc += 1
    if startq: sc += 2
    if startp: sc -= 4
    return sc


def dp_cut(text, want):
    """Cuts the Russian paragraph into len(want) pieces of the wanted kinds at dashes and guillemets, maximising a plausibility score."""
    k = len(want)
    cand = sorted({m.start() for m in re.finditer("—|(?<= )-(?=[а-яё])", text) if m.start() > 0} | {m.start() for m in re.finditer("[«„(]", text) if m.start() > 0}
                  | {m.end() for m in re.finditer(r"[»“)][.,!?…;:]*(?: —)?", text) if m.end() < len(text) and not text[m.end() - 1] == "—"})
    cand = [c for c in cand if text[:c].strip()]
    pts = [0] + cand + [len(text)]
    n = len(pts)
    NEG = -10 ** 9
    best = [[NEG] * n for _ in range(k + 1)]
    back = [[-1] * n for _ in range(k + 1)]
    best[0][0] = 0
    for j in range(1, k + 1):
        for e in range(1, n):
            for b in range(0, e):
                if best[j - 1][b] == NEG: continue
                piece = text[pts[b]:pts[e]]
                if not any(c.isalnum() for c in piece): continue
                v = best[j - 1][b] + _score(piece, want[j - 1], j == 1)
                if v > best[j][e]:
                    best[j][e], back[j][e] = v, b
    if best[k][n - 1] == NEG:
        return None
    out, e = [], n - 1
    for j in range(k, 0, -1):
        b = back[j][e]; out.append(text[pts[b]:pts[e]]); e = b
    return out[::-1]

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

# ---- Russian: cut where the speaker changes; the speakers are those of the English rows of the same paragraph
by = {}
for r in rows:
    by.setdefault((r["part"], r["paragraph"]), []).append(r["speaker"])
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
            pieces = dp_cut(text, ["N" if x == "NARRATOR" else "Q" for x in spk])
            if pieces is None:
                print("ADD CUTS", key, [x[:12] for x in spk], text[:80])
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
for w in warn:
    print("CHECK cut", w)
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
