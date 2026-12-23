#!/usr/bin/env python3
"""The Seagull (a play): from raw/units.json (the Russian, one unit = one speech or one stage direction; made by clean_source.py) and tr/0*.txt (the English, one line per
unit: "<n> <line>", n = the number of the paragraph in the act) writes translation_en.json, scenes.json, drama.json (the typesetting of the PDFs), the English and
the Russian voice scripts, the speaker lists and (only when missing or incomplete) the Gemini voice tables.
The conventions are those of the other plays of the library (the-little-tragedies):
  * a paragraph = one speech or one stage direction (or one heading line "§ ...": title, list of characters, "Act One");
  * a stage direction is read by the narrator ("NARRATOR" rows); a direction INSIDE a speech (in brackets) is a narrator row between the two rows of the speaker,
    the remark after the name ("Masha (looking round)") is a narrator row before the speech; brackets are not read;
  * the speaker's name before a speech is NOT read: it is only the "speaker" of the row (and stands in the reading text, in the PDFs);
  * tr lines: no mark = stage direction (narrator); "§ " = heading; "|X|" switches the speaker, "|N|" = narrator (a direction in brackets), text before the first
    mark is the narrator's.  Codes: A Arkadina, T Treplev, S Sorin, Z Nina Zarechnaya, H Shamrayev, P Polina Andreyevna, M Masha, G Trigorin, D Dorn, E Medvedenko,
    Y Yakov, C the cook, N narrator.
The Russian text is only cut into rows (at the brackets), never changed; the leading punctuation left over after a direction (". " ": ") is dropped from the row.
Hand-set voices in voices_gemini*.json are never overwritten: a speaker already there keeps its entry."""
import glob, json, os, re, sys
sys.dont_write_bytecode = True

P = "The_Seagull"
SPK = {"N": "NARRATOR", "A": "ARKADINA", "T": "TREPLEV", "S": "SORIN", "Z": "NINA ZARECHNAYA", "H": "SHAMRAEV", "P": "POLINA ANDREYEVNA", "M": "MASHA", "G": "TRIGORIN",
       "D": "DORN", "E": "MEDVEDENKO", "Y": "YAKOV", "C": "COOK"}
VOICES = {
    "NARRATOR": ("Charon", "a calm, unhurried, dry reader of stage directions; says them plainly, without acting"),
    "ARKADINA": ("Vindemiatrix", "a famous actress of forty-three: vain, warm, imperious, quick to flare up and to coax; full of stage presence"),
    "TREPLEV": ("Enceladus", "a nervous, proud, sensitive young man of twenty-five; breathless and bitter, tender with Nina, desolate in the last act"),
    "SORIN": ("Rasalgethi", "an old, kindly, short-winded retired official of sixty, humorous and wistful, with a habit of trailing off"),
    "NINA ZARECHNAYA": ("Leda", "a young girl of eighteen: bright, eager, breathless; at the end a tired, feverish woman holding on to her faith"),
    "SHAMRAEV": ("Fenrir", "a loud, bluff, self-important retired lieutenant and steward; coarse, pompous, fond of theatre anecdotes"),
    "POLINA ANDREYEVNA": ("Gacrux", "a middle-aged, anxious, jealous wife, fussing and pleading"),
    "MASHA": ("Autonoe", "a young woman in black: dry, flat, ironical, drawling, hiding a deep sorrow"),
    "TRIGORIN": ("Algieba", "a famous writer of forty: soft, tired, courteous, a little melancholy; weak-willed"),
    "DORN": ("Schedar", "a calm, ironical, kindly country doctor of fifty-five; even and unhurried"),
    "MEDVEDENKO": ("Umbriel", "a poor, meek, earnest young schoolteacher; plaintive and slightly comic"),
    "YAKOV": ("Alnilam", "a plain workman, respectful and brief"),
    "COOK": ("Iapetus", "a plain old cook, humble and respectful"),
    "MAID": ("Aoede", "a plain young maid (she has no spoken lines)"),
}
CODE = {"Аркадина": "A", "Треплев": "T", "Сорин": "S", "Нина": "Z", "Шамраев": "H", "Полина Андреевна": "P", "Маша": "M", "Тригорин": "G", "Дорн": "D", "Медведенко": "E",
        "Яков": "Y", "Повар": "C", "Голос Аркадиной": "A"}
DISP = {"A": "Arkadina", "T": "Treplev", "S": "Sorin", "Z": "Nina", "H": "Shamrayev", "P": "Polina Andreyevna", "M": "Masha", "G": "Trigorin", "D": "Dorn", "E": "Medvedenko",
        "Y": "Yakov", "C": "Cook"}
DISP_NAME = {"Голос Аркадиной": "Arkadina’s Voice"}
# Russian paragraphs the automatic cut at the brackets cannot place: the strings at which a new piece starts. None needed so far.
CUTS = {}

U = json.load(open("raw/units.json", encoding="utf-8"))
PARTS = ["I", "II", "III", "IV"]
by_part = {p: [u for u in U if u["part"] == p] for p in PARTS}
source = json.load(open("source_clean.json", encoding="utf-8"))
assert [x["part"] for x in source] == PARTS and all(len(x["paragraphs"]) == len(by_part[x["part"]]) for x in source)

PUNCT = ",.;:!?)"


def join(parts):
    out = ""
    for t in parts:
        t = t.strip()
        if not t:
            continue
        out += t if (not out or (t[0] in PUNCT and not t.startswith("..."))) else " " + t
    return out


def inner(t):
    """a direction in brackets -> its words (for the narrator): "(Takes snuff.)" -> "Takes snuff." """
    t = t.strip()
    assert t.startswith("(") and (t.endswith(")") or t.endswith(").")), t
    t = t[1:-1] if t.endswith(")") else t[1:-2] + "."
    return t.strip()


def sentence(t):
    t = t[:1].upper() + t[1:]
    return t if t[-1] in ".!?…" else t + "."


def lead(t):
    """drop the punctuation left at the start of a piece after a direction (". " or ": ")"""
    t = t.strip()
    if t.startswith(("...", "…")):
        return t
    return t.lstrip(" .:;,")


# ---- the English lines
T, EN_LINES, part = {}, {}, None
for f in sorted(glob.glob("tr/0*.txt")):
    for line in open(f, encoding="utf-8").read().split("\n"):
        if not line.strip():
            continue
        if line.startswith("== "):
            part = line[3:].strip(); EN_LINES[part] = []; continue
        n, rest = line.split(" ", 1)
        assert int(n) == len(EN_LINES[part]) + 1, (part, n)
        EN_LINES[part].append(rest)
assert list(EN_LINES) == PARTS, list(EN_LINES)


def segments(e):
    bits = re.split(r"\|(\w)\|", e)
    segs = ([["N", bits[0]]] if bits[0].strip() else []) + [[bits[i], bits[i + 1]] for i in range(1, len(bits) - 1, 2)]
    return segs


rows, ru, scenes_at = [], [], {}
drama = {"en": [], "ru": []}
T = {p: [] for p in PARTS}


def add(lst, part, par, speaker, text):
    lst.append({"id": len(lst) + 1, "part": part, "paragraph": par, "speaker": speaker, "text": text})


def ru_pieces(u):
    """[(kind, text)] of a Russian speech unit: kind 'N' (a direction) or 'S' (speech); the remark after the name is the first 'N'"""
    out = []
    rem = u.get("rem", "")
    if rem:
        out.append(("N", rem[1:-1].strip()))
    t = u["t"]
    parts = re.split(r"(\([^()]*\))", t)
    for q in parts:
        if not q.strip():
            continue
        if q.startswith("(") and q.endswith(")"):
            out.append(("N", q[1:-1].strip()))
        else:
            out.append(("S", q))
    res = []
    for k, (kind, q) in enumerate(out):
        if kind == "S":
            q = lead(q) if (k > 0 or rem) else q.strip()
            if not q or not any(c.isalnum() for c in q):
                continue
        res.append((kind, q))
    return res


norm_ws = lambda s: re.sub(r"\s+", " ", s).strip()
for p in PARTS:
    for par, (u, e) in enumerate(zip(by_part[p], EN_LINES[p]), 1):
        u["par"] = par
        segs = segments(e)
        k = u["k"]
        if k in ("head", "cast"):
            assert e.startswith("§ "), (p, par)
            text = e[2:].strip()
            T[p].append("§ " + text)
            add(rows, p, par, "NARRATOR", text); add(ru, p, par, "NARRATOR", u["t"])
            drama["en"].append({"part": p, "type": "head" if k == "head" else "cast", "t": text})
            drama["ru"].append({"part": p, "type": "head" if k == "head" else "cast", "t": u["t"]})
            continue
        if k == "dir":
            assert len(segs) == 1 and segs[0][0] == "N", (p, par, e)
            text = e.strip()
            T[p].append(text if text.startswith("(") else f"({text})")
            add(rows, p, par, "NARRATOR", text); add(ru, p, par, "NARRATOR", u["t"])
            drama["en"].append({"part": p, "type": "dir", "t": text})
            drama["ru"].append({"part": p, "type": "dir", "t": u["t"]})
            continue
        # a speech
        code = CODE[u["name"]]
        label_en = DISP_NAME.get(u["name"], DISP[code]) if k == "sp" else ""
        label_ru = u["name"] if k == "sp" else ""
        # reading text (English): name, remark, text
        segs_s = [[c, t.strip()] for c, t in segs]
        if k == "sp" and u.get("rem"):
            assert segs_s[0][0] == "N", (p, par)
            head = label_en + " " + segs_s[0][1]
            rest = join([t for _, t in segs_s[1:]])
            sep = u["sep"]
            rest = rest.lstrip(":").strip() if rest.startswith(":") else rest
            T[p].append(head + sep + " " + rest)
        elif k == "sp":
            T[p].append(label_en + ". " + join([t for _, t in segs_s]))
        else:
            T[p].append(join([t for _, t in segs_s]))
        # English rows
        merged = []
        for c, t in segs_s:
            if c == "N":
                merged.append(["N", sentence(inner(t))])
            else:
                t = lead(t)
                if merged and merged[-1][0] == "S":
                    merged[-1][1] += " " + t
                else:
                    merged.append(["S", t])
        for kind, t in merged:
            add(rows, p, par, "NARRATOR" if kind == "N" else SPK[code], t)
        # Russian rows
        pcs = ru_pieces(u)
        assert [kd for kd, _ in pcs] == [kd for kd, _ in merged], (p, par, [kd for kd, _ in pcs], [kd for kd, _ in merged], e[:70])
        for kind, t in pcs:
            add(ru, p, par, "NARRATOR" if kind == "N" else SPK[code], t)
        # typesetting blocks (the same shape in both languages)
        def block(lang):
            items = []
            if lang == "ru":
                items = [{"d": q} if kd == "N" else {"s": q} for kd, q in pcs]
            else:
                items = [{"d": inner(t)} if c == "N" else {"s": lead(t)} for c, t in segs_s]
            return {"part": p, "type": "speech", "who": SPK[code], "name": (label_en if lang == "en" else label_ru), "items": items}
        drama["en"].append(block("en")); drama["ru"].append(block("ru"))

# RU / EN consistency
assert [(r["part"], r["paragraph"], r["speaker"]) for r in ru] == [(r["part"], r["paragraph"], r["speaker"]) for r in rows]
for x in source:
    assert len(T[x["part"]]) == len(x["paragraphs"])
    for n, (rr, ee) in enumerate(zip(x["paragraphs"], T[x["part"]]), 1):
        assert rr.startswith("§ ") == ee.startswith("§ "), (x["part"], n)

# the Russian rows put back together are the source text (letters only)
for x in source:
    for n, rr in enumerate(x["paragraphs"], 1):
        mine = "".join(r["text"] for r in ru if r["part"] == x["part"] and r["paragraph"] == n)
        a = re.sub(r"[^\w]", "", mine.replace("ё", "е")); b = re.sub(r"[^\w]", "", rr.removeprefix("§ ").replace("ё", "е"))
        u = by_part[x["part"]][n - 1]
        if u["k"] == "sp":
            b = b[len(re.sub(r"[^\w]", "", u["name"].replace("ё", "е"))):]
        assert a == b, (x["part"], n, a[:60], b[:60])


def dump(o, f):
    json.dump(o, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


# ---- scenes
plan = json.load(open("scenes_plan.json")) if os.path.exists("scenes_plan.json") else []
first_row = {}
for r in rows:
    first_row.setdefault((r["part"], r["paragraph"]), r["id"])
scenes = [{"id": first_row[(s["part"], s["paragraph"])], "art": s["art"]} for s in plan]
assert [s["id"] for s in scenes] == sorted({s["id"] for s in scenes}), "scene positions must grow"

dump(T, "translation_en.json")
dump(scenes, "scenes.json")
dump(drama, "drama.json")
dump(rows, f"{P}_voice_script.json")
dump(ru, f"{P}_voice_script_ru.json")
with open(f"{P}_voice_script.md", "w", encoding="utf-8") as f:
    cur = None
    for r in rows:
        if r["part"] != cur:
            cur = r["part"]; f.write(f"\n## Act {cur}\n\n")
        f.write(f"**{r['speaker']}**: {r['text']}\n\n")

# voice tables: made once, then kept; a new speaker is added, an existing entry is never touched
used = {r["speaker"] for r in rows + ru}
assert used <= set(VOICES), used - set(VOICES)
for fn in ("voices_gemini_en.json", "voices_gemini.json"):
    have = json.load(open(fn, encoding="utf-8")) if os.path.exists(fn) else {}
    new = {k: {"voice": v[0], "style": v[1]} for k, v in VOICES.items() if k not in have}
    if new or not have:
        dump({**have, **new}, fn)
        print(fn, "written" if not have else f"added {list(new)}")
    else:
        print(fn, "kept as it is")

W = r"[^\W\d_]+(?:[-’'][^\W\d_]+)*"
words = lambda s: len(re.findall(W, s))
we = {k: sum(words(r["text"]) for r in rows if r["part"] == k) for k in PARTS}
wr = {k: sum(words(r["text"]) for r in ru if r["part"] == k) for k in PARTS}
print("RU words spoken", sum(wr.values()), "| EN words spoken", sum(we.values()), "| about", round(sum(we.values()) / 150), "min at 150 wpm | paragraphs", sum(map(len, T.values())),
      "| rows", len(rows), len(ru), "| scenes", len(scenes), "| pictures", len({s["art"] for s in scenes}))
cum = 0
for k in PARTS:
    cum += we[k]
    print(f"  Act {k:>3}  RU {wr[k]:5}  EN {we[k]:5}  {we[k] / 150:5.1f} min   cumulative {cum / 150:6.1f} min")
cw, cumw = 0, {}
for r in rows:
    cumw[r["id"]] = cw; cw += words(r["text"])
if scenes:
    marks = [cumw[s["id"]] for s in scenes] + [cw]
    mins = [(s["art"], round((b - a) / 150, 1)) for s, a, b in zip(scenes, marks, marks[1:])]
    print("scene minutes:", mins)
    print("longest scene:", max(m for _, m in mins), "min; shortest:", min(m for _, m in mins))
cnt = {}
for r in rows:
    cnt[r["speaker"]] = cnt.get(r["speaker"], 0) + words(r["text"])
print("words by speaker:", cnt)
