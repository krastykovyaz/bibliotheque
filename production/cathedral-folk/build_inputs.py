#!/usr/bin/env python3
"""Cathedral Folk: from source_clean.json (the Russian) and tr/0*.txt (the English: one paragraph a line, in the order of the Russian; "== I" opens a chapter (XIII = the Epilogue),
"|X|" switches the speaker, text before the first mark is the narrator's) and scenes_plan.json (make_art.py) writes translation_en.json, scenes.json, the English and the
Russian voice scripts and (only when missing or incomplete) the Gemini voice tables, plus glossary_all.txt (the tr/gloss_*.txt files joined).
The Russian text is only cut into rows, never changed. Hand-set voices in voices_gemini*.json are never overwritten: a speaker already there keeps its entry."""
import glob, json, os, re, sys
sys.path.insert(0, "../pipeline")
sys.dont_write_bytecode = True
import ru_split

# wider test for the author's words after a dash (the pipeline's list is short): a small letter and a speaking/thinking verb in the first six words
_STEMS = "нача продолжа повтор проговор пролепет прошепт подума пробормот отве спрос спраш возраз прибав замет сказ говор воскли вскрик крикн закрич произн промолв закончи добав перебил отозв вмеша помолч шепн подхват подтверд заключ заяв объяв вымолв прерв молв бурк загово вздохн улыбн засмея усмехн пропе сообщ согласи дума вторил откликн выговор прокрич спохват пролил восклик прибав присовокуп вставил заметил решил рассуди обрати подум воскл отрез обор возгла тверд ответ".split()
_VERB = re.compile(r"^(?:" + "|".join(_STEMS) + r")[а-яё]*?(?:л|ла|ло|ли|лась|лся|ся|шись|в|вши)[,.:;!?…]?$|^(?:думает|говорит|спрашивает|отвечает|кричит|шепчет|продолжает|восклицает|замечает|прибавляет|твердит|твердила|твердил|рассказывает)[,.:;!?…]?$", re.I)


def _is_attr2(piece):
    body = piece.lstrip(ru_split.DASHES + " ")
    ws = body.split()[:6]
    return body[:1].islower() and any(_VERB.match(w.strip("()«»")) for w in ws)


ru_split._is_attr = _is_attr2

P = "Cathedral_Folk"
FIXED = {"N": "NARRATOR", "T": "TUBEROZOV", "Z": "ZAKHARY", "A": "AKHILLA", "NN": "NATALYA NIKOLAEVNA", "V": "VARNAVA", "X": "TERMOSESOV", "B": "BORNOVOLOKOV", "TG": "TUGANOV",
         "BZ": "BIZYUKINA", "NA": "THE DWARF", "MA": "MARFA ANDREVNA", "D": "DARYANOV", "PO": "POROKHONTSEV", "DK": "DANILKA", "M": "A MAN", "W": "A WOMAN"}
SPK = dict(FIXED)
EXTRA = {}
for _f in sorted(glob.glob("tr/speakers_*.txt")):
    for _l in open(_f, encoding="utf-8").read().split("\n"):
        if _l.count("|") >= 2:
            _c, _n, _d = [x.strip() for x in _l.split("|", 2)]
            SPK[_c] = _n
            EXTRA.setdefault(_n, _d)
VOICES = {"NARRATOR": ("Sulafat", "a warm, unhurried storyteller of a nineteenth-century Russian chronicle, with quiet humour and sadness"),
          "TUBEROZOV": ("Rasalgethi", "a huge, stern, deep-voiced old archpriest, a lion of a man: grave, proud, ironic, thundering when angry, tender and quiet with his wife"),
          "ZAKHARY": ("Sadaltager", "a tiny, meek, gentle old priest: soft, timid, patient, humble, with a plaintive sweetness"),
          "AKHILLA": ("Fenrir", "a giant, boisterous, simple-hearted deacon: booming, loud, laughing, naive, boyish, mangling long words, weeps easily"),
          "NATALYA NIKOLAEVNA": ("Vindemiatrix", "a gentle, loving, elderly priest's wife: soft, motherly, anxious, quietly firm"),
          "VARNAVA": ("Achird", "a thin, nervous, sickly-tempered young teacher, a seminary man: prim, quick, a little shrill, bookish"),
          "TERMOSESOV": ("Algieba", "a smooth, cold, soft-spoken police official, insinuating and cruelly polite"),
          "BORNOVOLOKOV": ("Algenib", "a pompous, loud, hot-tempered old prince and magnate, blustering, imperious"),
          "TUGANOV": ("Orus", "a hearty, gruff old Caucasian-service officer of the older generation, blunt and kind"),
          "BIZYUKINA": ("Gacrux", "a plump, vain, shrill provincial excise officer's wife, affected and bossy, fond of French phrases"),
          "THE DWARF": ("Puck", "a tiny, wizened, dignified old man of seventy, a dwarf: dry, high, precise, courtly, with an old-fashioned wit"),
          "MARFA ANDREVNA": ("Leda", "a stout, kind, brisk old landowner lady of the old school: warm, loud, plain-spoken"),
          "DARYANOV": ("Charon", "a thin, sly, sleek provincial official, slightly nasal, flattering"),
          "POROKHONTSEV": ("Alnilam", "a gruff, fat, coarse police captain and sportsman, loud and short-tempered, with a rough heart"),
          "DANILKA": ("Zephyr", "a small town boy, sharp, cheeky and eager"),
          "A MAN": ("Iapetus", "a plain man of the people, or a servant, tradesman, soldier or official"),
          "A WOMAN": ("Erinome", "a plain woman of the people, or a maid, landlady or lady")}
_POOL = ["Kore", "Aoede", "Callirrhoe", "Autonoe", "Enceladus", "Umbriel", "Zubenelgenubi", "Achernar", "Schedar", "Pulcherrima", "Sadachbia", "Despina", "Laomedeia", "Orus", "Algieba"]
_fem = ("OLGA", "MARYA", "MARFA", "FELISATA", "SERBOLOVA", "PREEPOTENSKAYA", "MORDOKONAKI", "ESPERANSA", "BIZYUKINA")
for _n, _d in EXTRA.items():
    if _n not in VOICES:
        VOICES[_n] = (_POOL[len(VOICES) % len(_POOL)], _d)
VOICES["SERBOLOVA"] = ("Despina", EXTRA.get("SERBOLOVA", "a gentle young widow landowner"))
VOICES["MORDOKONAKI"] = ("Kore", EXTRA.get("MORDOKONAKI", "a stately Petersburg lady"))
VOICES["PUGOVKIN"] = ("Zubenelgenubi", EXTRA.get("PUGOVKIN", "the district doctor"))
VOICES["GRATSIANSKY"] = ("Schedar", EXTRA.get("GRATSIANSKY", "the new archpriest"))
VOICES["PREEPOTENSKAYA"] = ("Callirrhoe", EXTRA.get("PREEPOTENSKAYA", "an old prosphora-baker"))
VOICES["OLGA ARSENTYEVNA"] = ("Aoede", EXTRA.get("OLGA ARSENTYEVNA", "the police chief's wife"))
VOICES["MARYA AFANASYEVNA"] = ("Autonoe", EXTRA.get("MARYA AFANASYEVNA", "the dwarf's sister"))
VOICES["MARFA"] = ("Sadachbia", EXTRA.get("MARFA", "a maid"))
VOICES["ESPERANSA"] = ("Pulcherrima", EXTRA.get("ESPERANSA", "an old servant woman"))
VOICES["KOMAR"] = ("Enceladus", EXTRA.get("KOMAR", "a coachman"))
VOICES["FELISATA"] = ("Autonoe", EXTRA.get("FELISATA", "a serf nurse"))
VOICES["PIZONSKY"] = ("Umbriel", EXTRA.get("PIZONSKY", "old Pizonsky"))
VOICES["DANILKA"] = ("Sadachbia", VOICES["DANILKA"][1])
VOICES["ERMOSHKA"] = ("Achernar" if False else "Iapetus", EXTRA.get("ERMOSHKA", "a houseboy"))
VOICES["MARFA"] = ("Achernar", EXTRA.get("MARFA", "a maid"))
VOICES["BIZYUKIN"] = ("Zubenelgenubi", EXTRA.get("BIZYUKIN", "an excise officer"))
VOICES["PUGOVKIN"] = ("Orus", EXTRA.get("PUGOVKIN", "the district doctor"))
VOICES["PAVLYUKAN"] = ("Schedar", EXTRA.get("PAVLYUKAN", "a driver and clerk"))
VOICES["POVERDOVNYA"] = ("Enceladus", EXTRA.get("POVERDOVNYA", "the invalid captain"))
VOICES["GRATSIANSKY"] = ("Umbriel", EXTRA.get("GRATSIANSKY", "the new archpriest"))
# Russian paragraphs the automatic cut cannot place: the strings at which a new piece starts (the speakers come from the English rows)
CUTS = {("I.2", 31): ["Одно, что"], ("I.4", 17): ["— повторил", "— мир.", "Ахилла повел"], ("I.7", 33): ["Ахилла промолчал"], ("I.7", 45): ["Ахилла рассердился"],
        ("I.14", 2): ["Тот отвечал"], ("I.15", 28): ["Дарьянов вел"], ("II.1", 32): ["Протопоп улыбнулся"], ("II.1", 50): ["Дьякон молчал"], ("II.6", 50): ["Ермошка сел"],
        ("II.8", 38): ["Термосесов обернулся"], ("II.9", 5): ["Затем он запер"], ("II.12", 10): ["Препотенский сейчас"], ("II.12", 76): ["И вслед за сим"],
        ("III.5", 16): ["И они расстались"], ("III.6", 61): ["И с этим он"], ("III.12", 16): ["И он показал"], ("III.14", 34): ["Термосесов крякнул"],
        ("III.15", 34): ["И Термосесов"], ("III.23", 10): ["Туберозов отвечал"], ("IV.1", 6): ["Они обнялись"], ("IV.12", 12): ["— говорит", "— тише:", "Протопоп удивился"],
        ("IV.12", 29): ["И Наталья Николаевна заснула"], ("V.8", 9): ["прошептал сквозь"], ("V.12", 28): ["Лекарю Пуговкину"]}

def align(text, want, lens):
    """Cuts text into len(want) pieces of kinds want (list of 'N'/'Q') at the candidate places (dashes, opening guillemets, after closing guillemets with their punctuation)
    that fit best (dynamic programming over a simple score). Returns the pieces or None."""
    cand = {0}
    for m in re.finditer("—", text):
        if m.start() > 0:
            cand.add(m.start())
    for m in re.finditer("«", text):
        cand.add(m.start())
    for m in re.finditer(r"\(", text):
        cand.add(m.start())
    for m in re.finditer(r"\)[.,;:!?…]*\s*", text):
        if m.end() < len(text):
            cand.add(m.end())
    for m in re.finditer("»[.,;:!?…]*", text):
        if m.end() < len(text):
            cand.add(m.end())
    pos = sorted(cand) + [len(text)]
    k, n = len(want), len(pos) - 1

    def score(a, b, kind, i=0):
        p = text[pos[a]:pos[b]]
        import math
        lenpen = 4 * abs(math.log((lens[i] + 2) / (1.27 * (len(p.split()) + 2))))
        att = ru_split._is_attr(p) if p.startswith("—") else False
        sc = 0
        after_par = text[:pos[a]].rstrip().endswith(")")
        if p.startswith("("):
            return (5 if kind == "N" else -6) + (0 if any(c.isalnum() for c in p) else -10) - lenpen
        if after_par and not p.startswith(("—", "«")):
            return (3 if kind == "Q" else -3) - lenpen
        if kind == "Q":
            if p.startswith("«") or (p.startswith("—") and not att):
                sc += 2
            if att:
                sc -= 4
            if p.startswith("«") and p.rstrip(" ,;").endswith(("»", "».", "»,", "»;")):
                sc += 1
        else:
            if att:
                sc += 3
            if p.startswith("«"):
                sc -= 4
            if not p.startswith(("—", "«")):
                sc += 2
            if p.startswith("—") and not att:
                sc -= 2
        if not any(c.isalnum() for c in p):
            sc -= 10
        return sc - lenpen
    NEG = -10 ** 9
    best = [[NEG] * (n + 1) for _ in range(k + 1)]
    back = [[0] * (n + 1) for _ in range(k + 1)]
    best[0][0] = 0
    for i in range(1, k + 1):
        for b in range(i, n + 1):
            for a in range(i - 1, b):
                if best[i - 1][a] > NEG:
                    v = best[i - 1][a] + score(a, b, want[i - 1], i - 1)
                    if v > best[i][b]:
                        best[i][b] = v; back[i][b] = a
    if best[k][n] <= NEG:
        return None
    out, b = [], n
    for i in range(k, 0, -1):
        a = back[i][b]; out.append(text[pos[a]:pos[b]]); b = a
    return out[::-1]


source = json.load(open("source_clean.json", encoding="utf-8"))
KEYS = [x["part"] for x in source]

# scenes: (part, paragraph) -> picture
plan = {(s["part"], s["paragraph"]): s["art"] for s in json.load(open("scenes_plan.json"))}
T, rows, scenes, part = {}, [], [], None
_bl = json.load(open("blocks.json"))
for f in [f"tr/{b['file']}.txt" for b in _bl]:
    for line in open(f, encoding="utf-8").read().split("\n"):
        if not line.strip():
            continue
        if line.startswith("== "):
            h = line[3:].split()
            part = h[0]
            if part in T:
                assert len(T[part]) + 1 == int(h[1][1:]), (f, line, len(T[part]))
            else:
                assert len(h) == 1 or h[1] == "@1", (f, line)
                T[part] = []
            continue
        bits = re.split(r"\|(\w+)\|", line)
        segs = ([("N", bits[0])] if bits[0].strip() else []) + [(bits[i], bits[i + 1]) for i in range(1, len(bits) - 1, 2)]
        T[part].append(" ".join(t.strip() for _, t in segs))
        merged = []
        for c, t in segs:
            if merged and SPK[merged[-1][0]] == SPK[c]:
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
ru, warn, auto = [], [], []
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
                if [k for k, _ in m] != want:
                    pieces = align(text, want, [len(r['text'].split()) for r in rows if (r['part'], r['paragraph']) == key])
                    if pieces is None:
                        print("ADD CUTS", key, want, [(k, t[:40]) for k, t in fixed])
                    else:
                        auto.append((key, want, pieces))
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
with open("auto_cuts.txt", "w", encoding="utf-8") as f:
    for key, want, pcs in auto:
        f.write(f"## {key} {''.join(want)}\n" + "\n".join(f"  [{w}] {p[:70]} ... {p[-30:]}" for w, p in zip(want, pcs)) + "\n")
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
