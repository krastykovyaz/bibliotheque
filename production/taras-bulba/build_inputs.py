#!/usr/bin/env python3
"""Taras Bulba: from source_clean.json (the Russian) and tr/NN_*.txt (the English: one paragraph a line, in the order of the Russian; "== I" opens a part,
"|NAME|" switches the speaker, text before the first mark is the narrator's) plus scenes_plan.py
writes translation_en.json, scenes.json, the English and the Russian voice scripts and (only when missing or incomplete) the Gemini voice tables.
The Russian text is only cut into rows, never changed. Hand-set voices in voices_gemini*.json are never overwritten: a speaker already there keeps its entry."""
import glob, json, os, re, sys
sys.path.insert(0, "../pipeline")
sys.dont_write_bytecode = True
import ru_split

# the pipeline's list of speech verbs is short; Gogol uses more
ru_split.ATTR = re.compile(r"(говор|сказал|спросил|ответил|отвечал|закричал|заговорил|продолжал|воскликнул|вскрикнул|прибавил|заметил|перебил|шепнул|промолвил|крикнул|"
                           r"вздохнул|возразил|молвил|подхватил|подтвердил|думает|подумал|думал|произнес|произнёс|вскричал|возгласил|примолвил|проговорил|вымолвил|отозвал|"
                           r"воскликнул|вопил|кричал|спрашивал|твердил|рассказывал|начал|продолжал|стал говорить|сказали|закричали|отвечали|вскрикнули|крикнули|вопросил|сказала|"
                           r"отвечала|спросила|заметили|сказав|вскликнул|закричала|прошептал|пробормотал|проговорила|сказал|подумал|крича|воскликнули|произносил|возопил|заревел|"
                           r"ревел|воскликнула|говорили|говорила|говорит|приговаривал|приговаривала|прикрикнул|возразила|присовокупил|объявил|разразился|смекнул|приказал)", re.I)

P = "Taras_Bulba"
NAME = lambda t: t.replace("_", " ")
# the English tag -> the speaker of the row (one voice per speaker; rare walk-on parts share a speaker)
ALIAS = {"GOLOKOPYTENKO": "HOLOKOPYTENKO", "STARVING_MAN": "POLE", "ESAUL": "COSSACK", "DRUMMER": "COSSACK", "ELDER": "COSSACK", "CHRIST": "NARRATOR",
         "POLES": "POLE", "JEWS": "JEW", "HAIDUKS": "HAIDUK", "SENTRY": "HAIDUK"}
VOICES = {"NARRATOR": "Charon", "TARAS": "Algenib", "OSTAP": "Orus", "ANDRIY": "Puck", "WIFE": "Vindemiatrix", "YANKEL": "Zubenelgenubi", "TATAR WOMAN": "Gacrux",
          "LADY": "Leda", "KUKUBENKO": "Alnilam", "BOVDYUG": "Sadaltager", "KIRDYAGA": "Algieba", "KOSHEVOI": "Achird", "TOVKACH": "Iapetus",
          "MOSIY SHILO": "Rasalgethi", "POPOVICH": "Fenrir", "BORODATY": "Umbriel", "COSSACK": "Enceladus", "COSSACKS": "Sadachbia", "POLE": "Schedar",
          "JEW": "Zephyr", "MARDOKHAI": "Rasalgethi", "YANKELS WIFE": "Aoede", "HAIDUK": "Umbriel", "OFFICER": "Schedar", "ENGINEER": "Schedar",
          "STEPAN GUSKA": "Algieba", "BALABAN": "Iapetus", "VOVTUZENKO": "Fenrir", "PYSARENKO": "Orus", "HOLOKOPYTENKO": "Puck"}
# Russian paragraphs the automatic cut cannot place: ("part", n): the strings at which a new piece starts (the speakers come from the English rows)
CUTS = {}
exec(open("cuts.py", encoding="utf-8").read()) if os.path.exists("cuts.py") else None


LOW = 0.5


def nscore(p, first):
    """> 0: the author's words; < 0: speech."""
    body = p.lstrip("— «").strip()
    w = " ".join(body.split()[:8])
    sc = 0.0
    if ru_split.ATTR.search(w):
        sc += 2.5
    if body[:1].islower() and not first:
        sc += 1.0
    if not p.lstrip().startswith(("—", "«")) and first:
        sc += 1.5                      # a piece that opens the paragraph without a dash or quote
    if p.lstrip().startswith("«") or re.search(r"[!?]\s*$", p.strip()) and not ru_split.ATTR.search(w):
        sc -= 1.5
    if re.match(r"(Сказавши|Говоря|Тут|Здесь|При этом|И |Потом|Затем|Но )", body) and ru_split.ATTR.search(" ".join(body.split()[:12])):
        sc += 1.0
    if "!" in w or "?" in w:
        sc -= 1.5
    return sc


def dp_cut(text, want, loose=False):
    """Cuts the paragraph into len(want) pieces at dashes and quotation marks so that the pieces best fit the kinds N/Q wanted (from the English rows)."""
    cand = sorted({m.start() for m in re.finditer("—", text) if m.start() > 0} | {m.start() for m in re.finditer("«", text) if m.start() > 0} |
                  {m.end() + (1 if text[m.end():m.end() + 1] in ".,!?…;:" else 0) for m in re.finditer("»", text) if m.end() < len(text)})
    cand = sorted(set(cand) | {m.start() for m in re.finditer(r"\(", text) if m.start() > 0} | {m.end() for m in re.finditer(r"\)[.,!?…;:]*", text) if m.end() < len(text)})
    if loose:
        cand = sorted(set(cand) | {m.end() for m in re.finditer(r"[.!?…]\s+(?=[А-ЯЁ])", text)} | {m.end() for m in re.finditer(r",\s+(?=[а-яё])", text)})
    b = [0] + cand + [len(text)]
    K = len(want)
    NEG = -1e9
    best = {(0, 0): (0.0, None)}
    for k in range(1, K + 1):
        for e in range(1, len(b)):
            for s0 in range(0, e):
                if (k - 1, s0) not in best:
                    continue
                piece = text[b[s0]:b[e]]
                if not any(c.isalnum() for c in piece):
                    continue
                v = nscore(piece, s0 == 0)
                v = v if want[k - 1] == "N" else -v
                tot = best[(k - 1, s0)][0] + v
                if (k, e) not in best or tot > best[(k, e)][0]:
                    best[(k, e)] = (tot, s0)
    end = (K, len(b) - 1)
    if end not in best:
        assert not loose, ("cannot cut", text[:40], want)
        return dp_cut(text, want, True)
    out, k, e = [], K, len(b) - 1
    tot = best[end][0]
    while k > 0:
        s0 = best[(k, e)][1]
        out.append(text[b[s0]:b[e]]); k -= 1; e = s0
    out.reverse()
    return out, tot / K

source = json.load(open("source_clean.json", encoding="utf-8"))
KEYS = [x["part"] for x in source]
from scenes_plan import SCENES

T, rows, part = {}, [], None
for f in sorted(glob.glob("tr/[0-9][0-9]_*.txt")):
    for line in open(f, encoding="utf-8").read().split("\n"):
        if not line.strip():
            continue
        if line.startswith("== "):
            part = line[3:].strip(); T[part] = []; continue
        bits = re.split(r"\|([A-Z_]+)\|", line)
        segs = ([("NARRATOR", bits[0])] if bits[0].strip() else []) + [(ALIAS.get(bits[i], bits[i]), bits[i + 1]) for i in range(1, len(bits) - 1, 2)]
        T[part].append(" ".join(t.strip() for _, t in segs))
        merged = []
        for c, t in segs:
            if merged and merged[-1][0] == c:
                merged[-1][1] += " " + t.strip()
            else:
                merged.append([c, t.strip()])
        for c, t in merged:
            rows.append({"id": len(rows) + 1, "part": part, "paragraph": len(T[part]), "speaker": NAME(c), "text": t})
assert list(T) == KEYS, list(T)
for x in source:
    assert len(T[x["part"]]) == len(x["paragraphs"]), (x["part"], len(x["paragraphs"]), len(T[x["part"]]))
    for n, (ru, en) in enumerate(zip(x["paragraphs"], T[x["part"]]), 1):
        a, b = len(ru.split()), len(en.split())
        if a > 8 and not 0.85 <= b / a <= 1.8:
            print("CHECK length", x["part"], n, a, b, ru[:50], "|", en[:50])

# ---- scenes: (part, paragraph) -> the first row id of that paragraph
first = {}
for r in rows:
    first.setdefault((r["part"], r["paragraph"]), r["id"])
scenes = [{"id": first[(p, n)], "art": a} for p, n, a in SCENES]
assert [s["id"] for s in scenes] == sorted(s["id"] for s in scenes), "scene list out of order"
for k in KEYS:      # every part starts a scene
    assert any(p == k and n == 1 for p, n, _ in SCENES), ("part without a scene start", k)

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
            want = ["N" if s == "NARRATOR" else "Q" for s in spk]
            pieces, sc = dp_cut(text, want)
            if sc < LOW:
                print("CHECK cut", key, round(sc, 1), "".join(want), [p[:28] for p in pieces])
        assert len(pieces) == len(spk), (key, spk, [p[:30] for p in pieces])
        assert norm("".join(pieces)) == norm(text), key
        for s, p in zip(spk, pieces):
            ru.append({"id": len(ru) + 1, "part": x["part"], "paragraph": n, "speaker": s, "text": p.strip()})
if len(ru) != len(rows):
    print("RU rows", len(ru), "EN rows", len(rows), "- add the missing CUTS to cuts.py")
else:
    assert [(r["part"], r["paragraph"], r["speaker"]) for r in ru] == [(r["part"], r["paragraph"], r["speaker"]) for r in rows]


def dump(o, f):
    json.dump(o, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


dump(T, "translation_en.json")
dump(scenes, "scenes.json")
dump(rows, f"{P}_voice_script.json")
if len(ru) == len(rows):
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
    new = {k: {"voice": VOICES[k], "style": ""} for k in VOICES if k in used and k not in have}
    if new or not have:
        dump({**have, **new}, fn)
        print(fn, "written" if not have else f"added {list(new)}")
    else:
        print(fn, "kept as it is")

W = r"[^\W\d_]+(?:[-’'][^\W\d_]+)*"
words = lambda s: len(re.findall(W, s))
we = {k: sum(words(p) for p in T[k]) for k in KEYS}
wr = {x["part"]: sum(words(p) for p in x["paragraphs"]) for x in source}
print("RU words", sum(wr.values()), "| EN words", sum(we.values()), "| about", round(sum(we.values()) / 150), "min at 150 wpm | paragraphs", sum(map(len, T.values())),
      "| rows", len(rows), len(ru), "| scenes", len(scenes), "| pictures", len({s["art"] for s in scenes}))
cum = 0
for k in KEYS:
    cum += we[k]
    print(f"  {k:>5}  RU {wr[k]:5}  EN {we[k]:5}  {we[k] / 150:5.1f} min   cumulative {cum / 150:6.1f} min")
cw, cumw = 0, {}
for r in rows:
    cumw[r["id"]] = cw; cw += words(r["text"])
marks = [cumw[s["id"]] for s in scenes] + [cw]
mins = [(s["art"], round((b - a) / 150, 1)) for s, a, b in zip(scenes, marks, marks[1:])]
print("scene minutes:", mins)
print("longest scene:", max(m for _, m in mins), "min; shortest:", min(m for _, m in mins), "; average", round(sum(m for _, m in mins) / len(mins), 1))
print("tags:", sorted(used))
