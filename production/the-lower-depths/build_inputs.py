#!/usr/bin/env python3
"""The Lower Depths: from raw/ru_units.json (Wikisource, 1986 edition) and raw/en_units.json (Jenny Covan, 1922, Project Gutenberg #52468) builds
- source_clean.json (Russian paragraphs per act), translation_en.json (English paragraphs per act),
- The_Lower_Depths_voice_script.json / .md (English), The_Lower_Depths_voice_script_ru.json (Russian),
- alignment_report.json / .md (what is paired speech by speech, what is only in one text).
Alignment: each text is cut into 'chains' (a speech with its continuation after a stage direction). Chains are paired by speaker with difflib; every pair
is a numbered slot J of the act. The voice rows of a slot have paragraph 2J, the stage directions that stand before it paragraph 2J-1, so
part + paragraph is the same place in both languages (scenes are mapped by it). A chain that has no partner stays in its own language only."""
import json, re, difflib, collections, os
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
PARTS = ["I", "II", "III", "IV"]
NAMES = {"I": "The Cellar", "II": "Evening", "III": "The Waste", "IV": "Night"}
ACTNO = {"I": "one", "II": "two", "III": "three", "IV": "four"}
ACTRU = {"I": "Первое действие", "II": "Второе действие", "III": "Третье действие", "IV": "Четвёртое действие"}
EN_LABEL = {"BARON": "THE BARON", "ACTOR": "THE ACTOR", "TARTAR": "THE TARTAR", "ZOB": "ZOB", "BUBNOFF": "BUBNOFF", "KLESHTCH": "KLESHTCH", "KVASHNYA": "KVASHNYA",
            "NASTYA": "NASTYA", "ANNA": "ANNA", "SATINE": "SATINE", "KOSTILYOFF": "KOSTILYOFF", "VASSILISA": "VASSILISA", "NATASHA": "NATASHA",
            "MIEDVIEDIEFF": "MIEDVIEDIEFF", "PEPEL": "PEPEL", "LUKA": "LUKA", "ALYOSHKA": "ALYOSHKA"}
# voice speaker of a joint line (two men sing together): one voice
VOICE_OF = {"JOINT": "BUBNOFF"}

ru_units = json.load(open("raw/ru_units.json", encoding="utf-8"))
en_units = json.load(open("raw/en_units.json", encoding="utf-8"))
FIXES = []   # (language, act, what)


def norm_ru(s, act):
    o = s
    s = s.replace("\u2011", "-").replace("\u00ad", "").replace("\u2009", " ")
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"^[.,]\s+", "", s)                                          # markup artefact: a dot after the speaker's name
    s = re.sub(r"(\([^()]*\))\s*[.,]\s+(?=[^\s.])", r"\1 ", s)           # "(Анне). Хочешь" -> "(Анне) Хочешь": the dot after a stage direction is the 1986 typesetting
    s = re.sub(r"\)\s+([.!?…])$", r")\1", s)                                   # "(Идёт к двери) ." at the end of a speech -> "(Идёт к двери)."
    return s


def norm_en(s):
    s = re.sub(r"\s*\.(?:\s\.){2,}", "…", s)
    s = re.sub(r"…(?=[A-Za-z(])", "… ", s)
    s = s.replace("--", "—").replace("_", "")
    s = s.replace("“", '"').replace("”", '"')
    s = re.sub(r"\s+", " ", s)
    s = re.sub(r"\s*—\s*", "—", s)
    s = re.sub(r"…\s*\.", "…", s)
    return s.strip()


def chains(units, norm):
    """-> list of items: {"t": "N", "text"} standalone direction | {"t": "C", "sp", "label", "parts": [("S"|"N"|"C", text)]}"""
    out, last = [], None
    i = 0
    while i < len(units):
        u = units[i]
        if u["k"] == "S":
            ch = {"t": "C", "sp": u["sp"], "label": u["label"], "parts": [("S", norm(u["text"]))]}
            out.append(ch); i += 1
            while i < len(units):
                v = units[i]
                if v["k"] == "C":
                    ch["parts"].append(("C", norm(v["text"]))); i += 1
                elif v["k"] == "N" and i + 1 < len(units) and units[i + 1]["k"] == "C":
                    nt = norm(v["text"]); nt = nt if nt[-1] in ".!?…" else nt + "."
                    ch["parts"].append(("N", nt)); ch["parts"].append(("C", norm(units[i + 2 - 1]["text"]))); i += 2
                else:
                    break
        elif u["k"] == "N":
            tx = norm(u["text"])
            if tx and tx[-1] not in ".!?…":
                tx += "."
            out.append({"t": "N", "text": tx}); i += 1
        else:                                       # continuation with no speech before it (cannot happen after the setting)
            raise SystemExit("orphan continuation: " + u["text"][:60])
    return out


def merge_same_speaker(chs):
    """English labels the speaker again after a stage direction; the Russian text continues the speech without a label. Join S, N, S(same speaker) into one chain."""
    out = []
    i = 0
    while i < len(chs):
        c = chs[i]
        if (c["t"] == "C" and i + 2 < len(chs) + 0 and chs[i + 1]["t"] == "N" and chs[i + 2]["t"] == "C" and chs[i + 2]["sp"] == c["sp"]
                and not (c["parts"][-1][0] == "N")):
            n = chs[i + 2]
            c = {"t": "C", "sp": c["sp"], "label": c["label"], "parts": c["parts"] + [("N", chs[i + 1]["text"])] + [("C" if k == "S" else k, t) for k, t in n["parts"]]}
            chs = chs[:i + 1] + chs[i + 3:]     # drop the direction and the second chain (both are now inside c)
            chs[i] = c
            continue                       # try to merge further
        out.append(c); i += 1
    return out


def words(ch):
    return sum(len(re.sub(r"\([^)]*\)", "", t).split()) for k, t in ch["parts"])


slots = {}      # part -> list of {"ru": chain or None, "en": chain or None, "preN_ru": [..], "preN_en": [..]}
report = {"pairs": 0, "ru_only": [], "en_only": [], "ratio_flags": []}
CH = {}
for pi, p in enumerate(PARTS):
    rc = chains(ru_units[pi], lambda s: norm_ru(s, p)); ec = merge_same_speaker(chains(en_units[pi], norm_en))
    CH[p] = (rc, ec)
    rs = [c for c in rc if c["t"] == "C"]; es = [c for c in ec if c["t"] == "C"]
    A = [c["sp"] for c in rs]; B = [c["sp"] for c in es]
    sm = difflib.SequenceMatcher(None, A, B, autojunk=False)
    pairs = {}      # index in rs -> index in es
    sl = []
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            for k in range(i2 - i1):
                sl.append((i1 + k, j1 + k))
        else:
            # try to pair the replaced region speech by speech in order when equal length; otherwise one-sided
            for i in range(i1, i2): sl.append((i, None))
            for j in range(j1, j2): sl.append((None, j))
    slots[p] = (rs, es, sl, rc, ec)

# manual overrides can be added here: (part, ru index list start) -> ...
out_slots = {}
for p in PARTS:
    rs, es, sl, rc, ec = slots[p]
    # order the one-sided slots: a Russian-only and an English-only slot in the same opcode stay in source order (ru first, then en)
    # standalone directions: attach each to the slot of the chain that follows it
    def attach(chs, idx_of):
        pre, cur, trailing = {}, [], []
        n = -1
        for c in chs:
            if c["t"] == "N":
                cur.append(c["text"])
            else:
                n += 1
                pre[n] = cur; cur = []
        return pre, cur
    pre_r, tr_r = attach(rc, None); pre_e, tr_e = attach(ec, None)
    out_slots[p] = {"rs": rs, "es": es, "sl": sl, "pre_r": pre_r, "pre_e": pre_e, "tr_r": tr_r, "tr_e": tr_e}

# ------------------------------------------------------------ display text and voice rows
INL = re.compile(r"\(([^()]*)\)")
NARR_EN = re.compile(r"^(?:He|She|They|It|His|Her|Their|The|Alone|Both|All|Enter|Exit|Nastya|Kleshtch|Kvashnya|Anna|Satine|Luka|Pepel|Natasha|Vassilisa|Kostilyoff|Miedviedieff|Alyoshka|Bubnoff|Baron|Actor|Tartar|Zob)\b")


def lead_cap(s):
    return s[:1].upper() + s[1:]


def en_voice_pieces(parts):
    """-> [(kind, text)] kind S speech piece, N narrator direction. long inline directions are read by the narrator, short delivery cues are dropped"""
    res, dropped = [], []
    for k, t in parts:
        if k == "N":
            res.append(("N", t)); continue
        pos = 0
        for m in INL.finditer(t):
            res.append(("S", t[pos:m.start()]))
            g = m.group(1).strip()
            if NARR_EN.match(g) or len(g.split()) >= 6:
                res.append(("N", lead_cap(g.rstrip(".:") + ".")))
            else:
                dropped.append(g)
            pos = m.end()
        res.append(("S", t[pos:]))
    return res, dropped


def ru_voice_pieces(parts):
    res, dropped = [], []
    for k, t in parts:
        if k == "N":
            res.append(("N", t)); continue
        pos = 0
        for m in INL.finditer(t):
            res.append(("S", t[pos:m.start()]))
            g = m.group(1).strip()
            if len(g.split()) >= 5:
                res.append(("N", lead_cap(g.rstrip(".:") + ".")))
            else:
                dropped.append(g)
            pos = m.end()
        res.append(("S", t[pos:]))
    return res, dropped


def long_cut(t, lim=1500):
    if len(t) <= lim:
        return [t]
    sents = re.split(r"(?<=[.!?…»\"])\s+(?=[A-ZА-ЯЁ«—\"])", t)
    o, cur = [], ""
    for x in sents:
        if cur and len(cur) + 1 + len(x) > lim:
            o.append(cur); cur = x
        else:
            cur = (cur + " " + x) if cur else x
    if cur:
        o.append(cur)
    return o


def build(lang):
    T, rows, dropped_all = {}, [], collections.Counter()
    rid = 0
    for p in PARTS:
        o = out_slots[p]
        ch_list = o["rs"] if lang == "ru" else o["es"]
        pre = o["pre_r"] if lang == "ru" else o["pre_e"]
        trail = o["tr_r"] if lang == "ru" else o["tr_e"]
        sidx = 0 if lang == "ru" else 1
        # slot number of each chain index
        slot_of = {}
        for j, s in enumerate(o["sl"], 1):
            if s[sidx] is not None:
                slot_of[s[sidx]] = j
        J = len(o["sl"])
        disp = []
        first = True

        def add_row(par, spk, text):
            nonlocal rid
            text = text.strip().replace("\u0301", "") if lang == "ru" else text.strip()    # stress marks in three song lines are not sent to the voice
            text = re.sub(r"^[\s—–\-]*(?:\.{2,}|…)?[\s—–\-]*", "", text)       # voice rows do not start with a dash or an ellipsis left over from a cut-out direction
            if not re.search(r"[A-Za-zА-Яа-яЁё]", text):
                return
            for u in long_cut(text):
                rid += 1
                rows.append({"id": rid, "part": p, "paragraph": par, "speaker": spk, "text": u})

        def stand(par, txt, opening):
            nonlocal first
            disp.append(txt if opening else f"({txt})")
            pre_t = txt
            if opening:
                pre_t = (f"Act {ACTNO[p]}. " if lang == "en" else f"{ACTRU[p]}. ") + txt
            add_row(par, "NARRATOR", pre_t)
            first = False
        for n, c in enumerate(ch_list):
            j = slot_of[n]
            for d in pre[n]:
                stand(2 * j - 1, d, first)
            label = c["label"] if lang == "ru" else c["label"]
            if lang == "en" and c["sp"] in EN_LABEL and c["label"] in EN_LABEL.values():
                label = c["label"]
            for k, (kind, t) in enumerate(c["parts"]):
                if kind == "S":
                    disp.append(f"{label}. {t}" if t else f"{label}.")
                elif kind == "N":
                    disp.append(f"({t})")
                else:
                    disp.append(t)
            pieces, dr = (ru_voice_pieces if lang == "ru" else en_voice_pieces)(c["parts"])
            for g in dr: dropped_all[g] += 1
            spk = VOICE_OF.get(c["sp"], c["sp"])
            for kind, t in pieces:
                add_row(2 * j, spk if kind == "S" else "NARRATOR", t)
        for d in trail:
            stand(2 * (J + 1) - 1, d, first)
        T[p] = disp
    return T, rows, dropped_all


EN_T, EN_ROWS, EN_DROP = build("en")
RU_T, RU_ROWS, RU_DROP = build("ru")

# ------------------------------------------------------------ alignment report
rep = {"parts": {}}
md = ["# The Lower Depths: alignment of Covan's English with the Russian (Wikisource, 1986 edition)\n"]
for p in PARTS:
    o = out_slots[p]
    paired = sum(1 for s in o["sl"] if s[0] is not None and s[1] is not None)
    ru_only = [(j, o["rs"][s[0]]) for j, s in enumerate(o["sl"], 1) if s[1] is None]
    en_only = [(j, o["es"][s[1]]) for j, s in enumerate(o["sl"], 1) if s[0] is None]
    flags = []
    for j, s in enumerate(o["sl"], 1):
        if s[0] is not None and s[1] is not None:
            a, b = words(o["rs"][s[0]]), words(o["es"][s[1]])
            if max(a, b) >= 8 and (b > a * 2.4 + 2 or b < a * 0.55 - 2):
                flags.append((j, a, b))
    rep["parts"][p] = {"paired": paired, "ru_only": len(ru_only), "en_only": len(en_only), "flags": len(flags)}
    md.append(f"\n## Act {p}: {paired} speeches paired, {len(ru_only)} only in the Russian, {len(en_only)} only in the English\n")
    for j, c in ru_only:
        md.append(f"- slot {j} RU only: **{c['label']}**. {' '.join(t for _, t in c['parts'])[:230]}")
    for j, c in en_only:
        md.append(f"- slot {j} EN only: **{c['label']}**. {' '.join(t for _, t in c['parts'])[:230]}")
    for j, a, b in flags:
        s = o["sl"][j - 1]
        md.append(f"- slot {j} length mismatch (RU {a} words, EN {b} words): {o['rs'][s[0]]['label']} RU «{o['rs'][s[0]]['parts'][0][1][:80]}» / EN «{o['es'][s[1]]['parts'][0][1][:80]}»")
open("alignment_report.md", "w", encoding="utf-8").write("\n".join(md) + "\n")
json.dump(rep, open("alignment_report.json", "w"), indent=1)

json.dump(EN_T, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump([{"part": p, "paragraphs": RU_T[p], "other_blocks": []} for p in PARTS], open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(EN_ROWS, open("The_Lower_Depths_voice_script.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(RU_ROWS, open("The_Lower_Depths_voice_script_ru.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
with open("The_Lower_Depths_voice_script.md", "w", encoding="utf-8") as f:
    cur = None
    for r in EN_ROWS:
        if r["part"] != cur:
            cur = r["part"]; f.write(f"\n## Act {cur} · {NAMES[cur]}\n\n")
        f.write(f"**{r['speaker']}**: {r['text']}\n\n")
for lang, rows, drop in (("EN", EN_ROWS, EN_DROP), ("RU", RU_ROWS, RU_DROP)):
    w = collections.Counter()
    for r in rows: w[r["part"]] += len(r["text"].split())
    print(lang, "rows", len(rows), "words per act", dict(w), "total", sum(w.values()), "min@150:", round(sum(w.values()) / 150), "dropped cues", sum(drop.values()))
    print("  speakers", collections.Counter(r["speaker"] for r in rows).most_common())
print(rep)
