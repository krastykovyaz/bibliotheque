#!/usr/bin/env python3
"""A Nest of Gentlefolk: from source_clean.json (the Russian), tr/0*.txt (the English: one paragraph a line, in the order of the Russian; "== I" opens a chapter (XLVI = the Epilogue),
"|X|" switches the speaker (codes in speakers.txt and tr/new_speakers_*.txt), text before the first mark is the narrator's; "¦" cuts a long narrator paragraph into pieces, one voice-script row each,
so that the picture can change inside it) and tr/scenes_*.txt (`PART PARA[.K] | picture | description`: K = the piece after the (K-1)th ¦) writes scenes_plan.json, translation_en.json, scenes.json,
the English and the Russian voice scripts and (only when missing or incomplete) the Gemini voice tables, plus glossary_all.txt (tr/gloss_*.txt joined).
The Russian text is only cut into rows, never changed. Hand-set voices in voices_gemini*.json are never overwritten: a speaker already there keeps its entry."""
import glob, json, os, re, sys
sys.path.insert(0, "../pipeline")
sys.dont_write_bytecode = True
import ru_split

P = "A_Nest_of_Gentlefolk"
SP = {}
for f in ["speakers.txt"] + sorted(glob.glob("tr/new_speakers_*.txt")):
    for l in open(f, encoding="utf-8"):
        if l.count("|") >= 3:
            c, n, v, st = [x.strip() for x in l.rstrip("\n").split("|", 3)]
            SP[c] = (n, v, st)
SPK = {c: v[0] for c, v in SP.items()}
VOICES = {v[0]: (v[1], v[2]) for v in SP.values()}
# Russian paragraphs the automatic cut cannot place: the strings at which a new piece starts (the speakers come from the English rows)
CUTS = {}
for f in sorted(glob.glob("cuts_*.json")):
    for k, v in json.load(open(f, encoding="utf-8")).items():
        p, n = k.split()
        CUTS[(p, int(n))] = v
source = json.load(open("source_clean.json", encoding="utf-8"))
KEYS = [x["part"] for x in source]

# scenes: (part, paragraph, piece) -> picture
plan_list = []
for f in sorted(glob.glob("tr/scenes_*.txt")):
    for l in open(f, encoding="utf-8"):
        if l.count("|") >= 2:
            a, name, desc = [x.strip() for x in l.split("|", 2)]
            p, k = a.split()
            n, _, sub = k.partition(".")
            plan_list.append((KEYS.index(p), int(n), int(sub or 1), p, name, desc))
plan_list.sort()
assert len({(a, b, c) for a, b, c, *_ in plan_list}) == len(plan_list), "two scenes at one place"
json.dump([{"part": p, "paragraph": n, "sub": s, "art": name, "description": d} for _, n, s, p, name, d in plan_list], open("scenes_plan.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
plan = {(p, n, s): name for _, n, s, p, name, d in plan_list}
T, rows, scenes, part = {}, [], [], None
for f in sorted(glob.glob("tr/0*.txt")):
    for line in open(f, encoding="utf-8").read().split("\n"):
        if not line.strip():
            continue
        if line.startswith("== "):
            part = line[3:].strip(); T[part] = []; continue
        bits = re.split(r"\|(\w+)\|", line)
        segs = ([("N", bits[0])] if bits[0].strip() else []) + [(bits[i], bits[i + 1]) for i in range(1, len(bits) - 1, 2)]
        T[part].append(" ".join(t.strip() for _, t in segs).replace(" ¦ ", " ").replace("¦", ""))
        merged = []        # [speaker, text, number of the ¦-piece (1-based) the row belongs to]
        brk = 1
        for c, t in segs:
            parts_ = t.split("¦")
            for j, piece in enumerate(parts_):
                if j > 0:
                    brk += 1; merged.append([c, piece.strip(), brk, True])
                elif merged and merged[-1][0] == c and merged[-1][2] == brk:
                    merged[-1][1] += " " + piece.strip()
                else:
                    merged.append([c, piece.strip(), brk, False])
        for c, t, k, _ in merged:
            rows.append({"id": len(rows) + 1, "part": part, "paragraph": len(T[part]), "speaker": SPK[c], "text": t})
            key = (part, len(T[part]), k)
            if key in plan and (k > 1 or len([1 for r in rows if r["part"] == part and r["paragraph"] == len(T[part])]) == 1):
                scenes.append({"id": rows[-1]["id"], "art": plan.pop(key)})
assert not plan, ("scene positions not found", plan)
# a picture that would be on screen for less than ~20 seconds (45 words) is dropped: the previous picture stays
_W = lambda t: len(re.findall(r"[^\W\d_]+(?:[-’'][^\W\d_]+)*", t))
_cum, _c = {}, 0
for r in rows:
    _cum[r["id"]] = _c; _c += _W(r["text"])
_pos = [_cum[x["id"]] for x in scenes] + [_c]
_keep = [x for x, a, b in zip(scenes, _pos, _pos[1:]) if b - a >= 45 or x is scenes[0]]
print("short scenes dropped:", [x["art"] for x in scenes if x not in _keep])
scenes = _keep
_arts = {x["art"] for x in scenes}
_pl = json.load(open("scenes_plan.json", encoding="utf-8"))
json.dump([p for p in _pl if p["art"] in _arts], open("scenes_plan.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
assert list(T) == KEYS, list(T)
for x in source:
    assert len(T[x["part"]]) == len(x["paragraphs"]), (x["part"], len(x["paragraphs"]), len(T[x["part"]]))
    for n, (ru, en) in enumerate(zip(x["paragraphs"], T[x["part"]]), 1):
        a, b = len(ru.split()), len(en.split())
        if a > 8 and not 0.8 <= b / a <= 1.7:
            print("CHECK length", x["part"], n, a, b, ru[:50], "|", en[:50])

# ---- Russian: cut where the speaker changes; the speakers are those of the English rows of the same paragraph
by, enrows = {}, {}
for r in rows:
    by.setdefault((r["part"], r["paragraph"]), []).append(r["speaker"])
    enrows.setdefault((r["part"], r["paragraph"]), []).append(r["text"])
norm = ru_split.norm
SENT = re.compile(r"(?<=[.!?…»])\s+(?=[А-ЯЁ«—„(])")


def prop_cut(text, shares):
    """cuts a narrator paragraph into len(shares) pieces at sentence ends, by the share of words of the English pieces"""
    sents = SENT.split(text)
    tot, pieces, cur, acc, i = sum(shares), [], [], 0, 0
    goal = 0
    for si, s in enumerate(sents):
        cur.append(s); acc += len(s.split())
        if i < len(shares) - 1 and acc >= (sum(shares[:i + 1]) / tot) * sum(len(x.split()) for x in sents) - 1 and si < len(sents) - (len(shares) - 1 - i):
            pieces.append(" ".join(cur)); cur = []; i += 1
    pieces.append(" ".join(cur))
    return pieces


ru, warn = [], []
for x in source:
    for n, text in enumerate(x["paragraphs"], 1):
        key = (x["part"], n)
        spk = by[key]
        if key in CUTS:
            at = [0] + [text.index(w) for w in CUTS[key]]
            assert all(text.count(w) == 1 for w in CUTS[key]), key
            pieces = [text[a:b] for a, b in zip(at, at[1:] + [len(text)])]
        elif set(spk) == {"NARRATOR"} and len(spk) > 1:
            pieces = prop_cut(text, [len(t.split()) for t in enrows[key]])
            if len(pieces) != len(spk):
                print("CANNOT CUT", key, len(pieces), len(spk)); pieces = None
        elif set(spk) == {"NARRATOR"}:
            pieces = [text]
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
                if [k for k, _ in m] != want:
                    print("ADD CUTS", json.dumps(list(key)), want, [(k, t[:40]) for k, t in fixed]); pieces = None
                else:
                    pieces = [t for _, t in m]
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
# the source has the censored "Х<омяко>в"; the voice must read the name: only the voice script is normalised, source_clean.json stays as it is
dump([dict(r, text=r["text"].replace("Х<омяко>в", "Хомяков")) for r in ru], f"{P}_voice_script_ru.json")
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
    print(f"  {k:>6}  RU {wr[k]:5}  EN {we[k]:5}  {we[k] / 150:5.1f} min   cumulative {cum / 150:6.1f} min")
cw, cumw = 0, {}
for r in rows:
    cumw[r["id"]] = cw; cw += words(r["text"])
marks = [cumw[s["id"]] for s in scenes] + [cw]
mins = [(s["art"], round((b - a) / 150, 1)) for s, a, b in zip(scenes, marks, marks[1:])]
print("longest scenes:", sorted(mins, key=lambda m: -m[1])[:8], "; shortest:", sorted(mins, key=lambda m: m[1])[:4], "; average", round(sum(m for _, m in mins) / len(mins), 2))
