#!/usr/bin/env python3
"""Three Sisters (a play). Aligns Julius West's English translation (Project Gutenberg #7986, raw/en_units.json from parse_en.py) to the Russian units (raw/units.json from
clean_source.py), speech by speech, and writes: translation_en.json, drama.json (typesetting of the PDFs), the English and Russian voice scripts, alignment.json /
raw/alignment_review.txt (every unit pair, for the second reader), scenes.json (from scenes_plan.json), speaker lists and (only when missing) the Gemini voice tables.
Conventions are those of the-seagull: a paragraph = one Russian unit (a speech, a further paragraph of a speech, or a stage direction); the speaker's name before a speech is
not read; a stage direction is read by the narrator; the English is West's text, never rewritten: it is only CUT at the places where the Russian has a stage direction of its
own or a new paragraph, bracketed directions [..] become (..), and West's bracketed translator's notes [Note: ..] are dropped (they go into the glossary).
Where West omits or merges something the English line of that Russian unit stays empty (listed in raw/differences.txt); where West has a direction the Russian has not, it is
kept inside the nearest English line (also listed)."""
import json, os, re, sys, collections
sys.dont_write_bytecode = True
from align import RU, EN, SPK, ru_groups, en_groups
from nw import nw, sp_en, sp_ru

P = "Three_Sisters"
PARTS = ["I", "II", "III", "IV"]
EN_NAME = {"OLGA": "Olga", "MASHA": "Masha", "IRINA": "Irina", "ANDREY": "Andrey", "NATASHA": "Natasha", "KULIGIN": "Kuligin", "VERSHININ": "Vershinin", "TUZENBACH": "Tuzenbach",
           "SOLENI": "Soleni", "CHEBUTIKIN": "Chebutikin", "FEDOTIK": "Fedotik", "RODE": "Rode", "FERAPONT": "Ferapont", "ANFISA": "Anfisa",
           "ANDREY’S VOICE": "Andrey’s Voice", "VERSHININ’S VOICE": "Vershinin’s Voice"}
SPK_KEY = {"ANDREY’S VOICE": "ANDREY", "VERSHININ’S VOICE": "VERSHININ"}      # who speaks (the voice of the character)
VOICES = {
    "NARRATOR": ("Charon", "a calm, unhurried, dry reader of stage directions; says them plainly, without acting"),
    "OLGA": ("Gacrux", "the eldest sister, a schoolmistress of twenty-eight: tired, gentle, dutiful; her voice is soft and a little weary, with a warmth she keeps for her sisters"),
    "MASHA": ("Autonoe", "the middle sister, a young woman in black: dry, ironical, restless, drawling; hides a deep unhappiness; bursts out when she is moved"),
    "IRINA": ("Leda", "the youngest sister: at the start bright and eager, full of hope for work and Moscow; later tired and thin-voiced, in the last act quiet and resolved"),
    "ANDREY": ("Umbriel", "the brother: a gentle, shy, self-doubting man who grows heavy, defensive and sorry for himself; plaintive"),
    "NATASHA": ("Vindemiatrix", "his wife: at first shy and flustered, later sharp, brisk, domineering and sweetly cruel"),
    "KULIGIN": ("Rasalgethi", "Masha's husband, a high-school master: kindly, pedantic, fond of Latin tags; cheerful and a little pompous"),
    "VERSHININ": ("Algieba", "a battery commander of forty-two: warm, thoughtful, dreamy; loves to philosophise about the future; light and humorous with a tender undertone"),
    "TUZENBACH": ("Enceladus", "a baron of thirty, an army lieutenant: sincere, ardent, gentle and humorous; a little breathless; at the end calm and resigned"),
    "SOLENI": ("Fenrir", "a captain: gloomy, awkward, sarcastic, quarrelsome; says strange things in a flat, cold voice with a sneer"),
    "CHEBUTIKIN": ("Schedar", "an old army doctor of sixty: weary, humorous, careless, tender with the sisters; slurred and distant when he drinks"),
    "FEDOTIK": ("Puck", "a cheerful young sub-lieutenant with a camera; quick, boyish"),
    "RODE": ("Alnilam", "a young sub-lieutenant, loud and eager; gymnast"),
    "FERAPONT": ("Iapetus", "an old, deaf door-keeper from the council offices: slow, flat, respectful; speaks as if from a distance"),
    "ANFISA": ("Kore", "the old nurse of eighty: tremulous, kind, humble and a little confused"),
}
SPEAKER_CODE = {SPK[k]: SPK_KEY.get(SPK[k], SPK[k]) for k in SPK}
WORD = r"[^\W\d_]+(?:[-’'][^\W\d_]+)*"
words = lambda s: len(re.findall(WORD, s))
NOTES, DIFF = [], []
PUNCT = ",.;:!?)"
REVIEW = []


def clean_en(t):
    """West's text: translator's notes [Note: ..] dropped (collected), whitespace joined"""
    def note(m):
        NOTES.append(m.group(0)); return ""
    t = re.sub(r"\s*\[Note:[^\]]*\]", note, t)
    t = re.sub(r"_([^_]+)_", r"\1", t)                       # Gutenberg italics markers _..._ (markup, not text)
    return re.sub(r"\s+", " ", t).strip()


def tokens(paras):
    tk = []
    for pi, para in enumerate(paras):
        if pi:
            tk.append(("p", ""))
        for k, x in enumerate(re.split(r"(\[[^\[\]]*\])", clean_en(para))):
            if x.startswith("[") and x.endswith("]"):
                tk.append(("d", x[1:-1].strip()))
            elif x.strip():
                tk.append(("t", x.strip()))
    return tk


def cls_ru(s):
    s = s.strip("() ").lower()
    for k, key in (("пауза", "pause"), ("стук", "knock"), ("смех", "laugh"), ("смеет", "laugh"), ("смеют", "laugh"), ("занавес", "curtain")):
        if s.startswith(k):
            return key
    if re.search(r"вход(ит|ят)", s):
        return "enter"
    if re.search(r"(уход|выход)(ит|ят)", s):
        return "exit"
    return "other"


def cls_en(s):
    s = s.strip("() ").lower()
    if re.search(r"\b(enters?|comes in|come in|appears?)\b", s) and not s.startswith(("pause", "laugh")):
        return "enter"
    if re.search(r"\b(exit|goes out|go out|leaves|goes off)\b", s):
        return "exit"
    for k, key in (("a knock", "knock"), ("knock", "knock"), ("pause", "pause"), ("a pause", "pause"), ("an awkward pause", "pause"), ("a long pause", "pause"), ("laugh", "laugh"), ("curtain", "curtain"), ("enter", "enter"),
                   ("exit", "exit"), ("goes out", "exit")):
        if s.startswith(k):
            return key
    return "other"


def match_dirs(rd, ed):
    """rd: [(class, fraction, midflag, text)], ed: [(class, fraction, inline, text)] -> {rd index: ed index}, monotone, maximising the score"""
    n, m = len(rd), len(ed)
    best = {}

    def score(i, j):
        r, e = rd[i], ed[j]
        if r[2] and not e[2]:
            return None
        s = 3.0 if (r[0] == e[0] and r[0] != "other") else (1.0 if r[0] == "other" and e[0] == "other" else (0.8 if "other" in (r[0], e[0]) else -0.5))
        if (not r[2]) and e[2]:                                   # a standalone English direction is preferred to an inline bracket for a standalone Russian one
            s -= 0.4
        return s - 2.5 * abs(r[1] - e[1])

    from functools import lru_cache

    @lru_cache(None)
    def go(i, j):
        if i == n or j == m:
            return 0.0, ()
        a = go(i + 1, j)
        b = go(i, j + 1)
        c = (-1e9, ())
        s = score(i, j)
        if s is not None and s > 0.3:
            v, pairs = go(i + 1, j + 1)
            c = (v + s, ((i, j),) + pairs)
        return max((a, b, c), key=lambda x: x[0])
    return dict(go(0, 0)[1])


def ru_pieces(u):
    out = []
    rem = u.get("rem", "")
    if rem:
        out.append(("N", rem[1:-1].strip()))
    for q in re.split(r"(\([^()]*\))", u["t"]):
        if not q.strip():
            continue
        out.append(("N", q[1:-1].strip()) if (q.startswith("(") and q.endswith(")")) else ("S", q))
    res = []
    for k, (kind, q) in enumerate(out):
        if kind == "S":
            q = lead(q) if k > 0 else q.strip()
            if not q or not any(c.isalnum() for c in q):
                continue
        res.append((kind, q))
    return res


def lead(t):
    t = t.strip()
    return t if t.startswith(("...", "…")) else t.lstrip(" .:;,")


def pieces_from_tokens(tk):
    out = []
    for kind, x in tk:
        if kind == "t":
            if out and out[-1][0] == "S":
                out[-1] = ("S", out[-1][1] + " " + x)
            else:
                out.append(("S", x))
        elif kind == "d":
            out.append(("N", x))
    res = []
    for k, (kd, q) in enumerate(out):
        if kd == "S":
            q = lead(q) if k > 0 else q.strip()
            if not q or not any(c.isalnum() for c in q):
                continue
        res.append((kd, q))
    return res


def align_group(R, E, tag):
    """R: Russian units of the group (sp, cont, dir ...); E: [speech unit, standalone dirs ...] -> list of English piece-lists, one per Russian unit"""
    sp = E[0]
    tk = tokens([sp["t"]] + sp.get("more", []))
    sd = [clean_en(u["t"]) for u in E[1:]]
    txt = [i for i, u in enumerate(R) if u["k"] in ("sp", "cont")]
    last_text = max(txt)
    totw_r = sum(words(R[i]["t"]) for i in txt) or 1
    totw_e = sum(words(x) for k, x in tk if k == "t") or 1
    # the Russian directions that stand alone
    rd, rd_idx, before = [], [], 0
    for i, u in enumerate(R):
        if u["k"] in ("sp", "cont"):
            before += words(u["t"])
        elif u["k"] == "dir":
            rd.append((cls_ru(u["t"]), before / totw_r, i < last_text, u["t"])); rd_idx.append(i)
    ed, seen = [], 0
    for ti, (k, x) in enumerate(tk):
        if k == "t":
            seen += words(x)
        elif k == "d":
            ed.append((cls_en(x), seen / totw_e, True, x, ("tok", ti)))
    for si, x in enumerate(sd):
        ed.append((cls_en(x), 1.0 + 0.01 * si, False, x, ("sd", si)))
    mt = match_dirs(rd, [e[:4] for e in ed])
    used_tok, used_sd = {}, {}
    for ri, ej in mt.items():
        ref = ed[ej][4]
        (used_tok if ref[0] == "tok" else used_sd)[ref[1]] = ri
    # split points between consecutive text units
    splits, prev, pbreaks = [], -1, [ti for ti, (k, _) in enumerate(tk) if k == "p"]
    for a, b in zip(txt, txt[1:]):
        cand = [rd_idx.index(i) for i in range(a + 1, b) if R[i]["k"] == "dir"]
        pos, drop = None, True
        for c in cand:
            if c in mt and ed[mt[c]][4][0] == "tok" and ed[mt[c]][4][1] > prev:
                pos = ed[mt[c]][4][1]; break
        if pos is None:
            nxt = [t for t in pbreaks if t > prev]
            if nxt:
                pos = nxt[0]
        if pos is None and R[b]["t"].startswith("("):              # the next Russian paragraph opens with a direction: cut before the English bracket of the same kind
            kk = cls_ru(R[b]["t"].split(")")[0])
            near = [ti for ti, (k2, x) in enumerate(tk) if k2 == "d" and ti > prev and ti not in used_tok and cls_en(x) == kk and kk != "other"]
            if near:
                pos, drop = near[0], False
        if pos is None:                                       # no mark in the English: cut at the sentence end nearest to the Russian proportion
            REVIEW.append(f"!! {tag}: no split point found for Russian unit {b}; cut by proportion")
            frac = sum(words(R[i]["t"]) for i in txt if i <= a) / totw_r
            acc, best, bw = 0, None, 9
            for ti, (k, x) in enumerate(tk):
                if k == "t" and ti > prev:
                    for m in re.finditer(r"[.!?…]+[”’]?\s+(?=[A-Z“])", x):
                        w = (acc + words(x[:m.end()])) / totw_e
                        if abs(w - frac) < bw:
                            bw, best = abs(w - frac), (ti, m.end())
                acc += words(x) if k == "t" else 0
            if best is None:
                REVIEW.append(f"!! {tag}: could not split"); pos = len(tk)
            else:
                ti, cut = best
                x = tk[ti][1]
                tk[ti:ti + 1] = [("t", x[:cut].strip()), ("p", ""), ("t", x[cut:].strip())]
                pos = ti + 1
                used_tok = {(k + 2 if k > ti else k): v for k, v in used_tok.items()}
                pbreaks = [t for t, (kk, _) in enumerate(tk) if kk == "p"]
        splits.append((pos, drop)); prev = pos
    ranges, start = [], 0
    for s, dr in splits + [(len(tk), True)]:
        ranges.append((start, s)); start = s + (1 if dr else 0)
    res = [None] * len(R)
    for k, i in enumerate(txt):
        a, b = ranges[k]
        sel = [(kk, x) for ti, (kk, x) in enumerate(tk[a:b], a) if kk in ("t", "d") and ti not in used_tok or (kk in ("t",))]
        sel = [(kk, x) for ti, (kk, x) in enumerate(tk[a:b], a) if kk == "t" or (kk == "d" and ti not in used_tok)]
        res[i] = pieces_from_tokens(sel)
    # directions
    for di, i in enumerate(rd_idx):
        if di in mt:
            ref = ed[mt[di]][4]
            res[i] = [("N", tk[ref[1]][1] if ref[0] == "tok" else sd[ref[1]])]
        else:
            res[i] = []
            DIFF.append(f"{tag}: Russian direction {R[i]['t']!r} has no counterpart in the English")
    # directions in the English with no Russian unit: kept in the nearest line
    left_sd = [si for si in range(len(sd)) if si not in used_sd]
    for si in left_sd:
        j = len(R) - 1                                       # the last unit of the group
        later = [x for x in sorted(used_sd) if x > si]       # a standalone English direction that follows is paired with a Russian unit: this one belongs just before it
        if later:
            tgt = rd_idx[used_sd[later[0]]]
            if tgt > 0:
                j = tgt - 1
        if R[j]["k"] == "dir" and res[j] is not None and res[j]:
            res[j] = res[j] + [("N", sd[si])]
        else:
            res[j] = (res[j] or []) + [("N", sd[si])]
        DIFF.append(f"{tag}: English direction {sd[si]!r} has no Russian unit of its own (the Russian gives it inside a speech); kept in the nearest English line")
    return res


# ---------------------------------------------------------------- the alignment
HEAD_EN = {"Три сестры": "The Three Sisters", "Драма в четырёх действиях": "A Drama in Four Acts", "Действующие лица": "Characters",
           "Действие первое": "Act One", "Действие второе": "Act Two", "Действие третье": "Act Three", "Действие четвёртое": "Act Four"}
CAST_EN = ["Andrey Sergeyevitch Prosorov.", "Natalia Ivanova (Natasha), his fiancée, later his wife.", "Olga, Masha, Irina, his sisters.", "Feodor Ilitch Kuligin, high school teacher, married to Masha.",
           "Alexander Ignateyevitch Vershinin, lieutenant-colonel in charge of a battery.", "Nicolai Lvovitch Tuzenbach, baron, lieutenant in the army.", "Vassili Vassilevitch Soleni, captain.",
           "Ivan Romanovitch Chebutikin, army doctor.", "Alexey Petrovitch Fedotik, sub-lieutenant.", "Vladimir Carlovitch Rode, sub-lieutenant.",
           "Ferapont, door-keeper at local council offices, an old man.", "Anfisa, nurse."]
ACT_EN_FIRST_DIR = "The action takes place in a provincial town."
# the English speaker label that follows the Russian (West gives it to another character): (part, index of the speech group)
OPEN_CUTS = {"II": ["It is 8 p.m.", "NATALIA IVANOVNA enters"], "III": ["Enter OLGA"], "IV": ["CHEBUTIKIN, in a comfortable"]}
FORCE_SPEAKER = {("I", 65): "IRINA"}

EN_LINES = {}          # (part, index in RU units list of the part) -> pieces list (English)
for p in PARTS:
    Ru = [u for u in RU if u["part"] == p]
    IDX = {id(u): i for i, u in enumerate(Ru)}
    En = [dict(u) for u in EN[p]]
    # West's extra paragraph of the same speaker (a second ANDREY paragraph in Act II) becomes a further paragraph of the previous speech: done after the alignment
    Rg = [g for g in ru_groups(p)]
    Eg = [g for g in en_groups(p)]
    for ix, g in enumerate(Eg):
        if (p, ix) in FORCE_SPEAKER:
            g[0]["who"] = FORCE_SPEAKER[(p, ix)]
            DIFF.append(f"Act {p}: West gives «{sp_en(g)[:60]}…» to MASHA; the Russian gives it to IRINA: the speaker follows the Russian")
    first_dir_i = None
    if p == "I":
        first = Rg[0].pop(0)
        EN_LINES[(p, IDX[id(first)])] = [("N", ACT_EN_FIRST_DIR[:-1])]
    pairs = nw(Rg, Eg)
    # an English group of the same speaker as the one before it, unmatched: a further paragraph of the previous speech (the Russian continues one speech)
    def absorb(x, y):
        """English group x followed by group y of the same speaker -> one group: x's paragraphs, x's own standalone directions as bracketed directions, y's paragraphs, y's directions"""
        paras = [x[0]["t"]] + x[0].get("more", [])
        paras[-1] += "".join(" [" + d["t"] + "]" for d in x[1:])
        paras += [y[0]["t"]] + y[0].get("more", [])
        return [dict(x[0], t=paras[0], more=paras[1:])] + y[1:]
    while True:
        bad = [b for a, b in pairs if a is None and b is not None and ((b > 0 and Eg[b - 1][0].get("who") == Eg[b][0].get("who")) or (b + 1 < len(Eg) and Eg[b + 1][0].get("who") == Eg[b][0].get("who")))]
        if not bad:
            break
        b = bad[0]
        i = b - 1 if (b > 0 and Eg[b - 1][0].get("who") == Eg[b][0].get("who")) else b
        DIFF.append(f"Act {p}: West starts a new paragraph for {Eg[i + 1][0]['who']} («{Eg[i + 1][0]['t'][:40]}…»); the Russian continues the same speech: joined into one English speech of two paragraphs")
        Eg[i:i + 2] = [absorb(Eg[i], Eg[i + 1])]
        pairs = nw(Rg, Eg)
    merged = pairs
    for a, b in merged:
        if a is None:
            REVIEW.append(f"!! Act {p}: English group {b} {Eg[b][0]['t'][:60]!r} unmatched")
            DIFF.append(f"Act {p}: English speech without a Russian counterpart: {Eg[b][0]['t'][:80]!r}")
            continue
        R = Rg[a]
        if b is None:
            for u in R:
                EN_LINES[(p, IDX[id(u)])] = []
            DIFF.append(f"Act {p}: West omits the speech «{SPK[R[0]['name']]}. {R[0]['t'][:70]}…» (and its directions)")
            continue
        if R[0]["k"] == "dir":                                  # the opening directions of the act
            whole = " ".join(clean_en(u["t"]) for u in Eg[b])
            cuts = OPEN_CUTS.get(p, [])
            if not cuts and len(Eg[b]) == len(R):
                lines = [[("N", clean_en(u["t"]).rstrip("."))] for u in Eg[b]]
                for u, pc in zip(R, lines):
                    EN_LINES[(p, IDX[id(u)])] = pc
                continue
            parts, rest = [], whole
            for c in cuts:
                k = rest.index(c); parts.append(rest[:k].strip()); rest = rest[k:]
            parts.append(rest.strip())
            assert len(parts) == len(R), (p, len(parts), len(R))
            lines = [[("N", x.rstrip("."))] for x in parts]
            DIFF.append(f"Act {p}: the opening directions are one paragraph in West; cut here into {len(R)} to follow the Russian")
        else:
            lines = align_group(R, Eg[b], f"Act {p} [{a}/{b}]")
        for u, pc in zip(R, lines):
            EN_LINES[(p, IDX[id(u)])] = pc
    # opening directions of the act (before the first speech): RU group 0 / EN group 0 were matched by nw as (0, 0) when both are directions

# West's single bracketed direction that covers two of the Russian directions (one of them inside a speech): cut where the Russian cuts.
# (part, Russian paragraph holding the English direction, cut text, "tail": first half goes to the end of the earlier unit / "head": second half goes in front of the later unit, that unit's paragraph)
DIR_SPLITS = [("II", 123, ", ", "head", 124), ("II", 228, "; ", "tail", 227), ("II", 269, "; ", "head", 270), ("III", 49, ". ", "tail", 48), ("III", 134, ". ", "head", 135)]
for p, par, cut, how, tgt in DIR_SPLITS:
    pcs = EN_LINES[(p, par - 1)]
    assert len(pcs) == 1 and pcs[0][0] == "N", (p, par, pcs)
    a, b = pcs[0][1].split(cut, 1)
    a, b = a.strip().rstrip("."), b.strip().rstrip(".")
    if how == "tail":
        EN_LINES[(p, tgt - 1)] = list(EN_LINES[(p, tgt - 1)]) + [("N", a)]; EN_LINES[(p, par - 1)] = [("N", b)]
    else:
        EN_LINES[(p, par - 1)] = [("N", a)]; EN_LINES[(p, tgt - 1)] = [("N", b)] + list(EN_LINES[(p, tgt - 1)])
    DIFF.append(f"Act {p} [{par}]: West's one direction «{a}{cut}{b}» is cut in two to follow the Russian (the Russian has the second half as a direction of its own, inside a speech or standalone)")
# the Russian stage direction (Набат, сцена пустая.) follows West's second Kuligin speech which West omits: West's «Fire-alarm. The stage is clear.» is paired with it
FA = "Fire-alarm. The stage is clear."
pcs = EN_LINES[("III", 185)]
assert pcs and pcs[-1] == ("N", FA), pcs
EN_LINES[("III", 185)] = pcs[:-1]; EN_LINES[("III", 187)] = [("N", FA)]
DIFF[:] = [d for d in DIFF if FA not in d]
DIFF.append("Act III: West's direction «Fire-alarm. The stage is clear.» (end of Andrey's speech in West) is paired with the Russian direction (Набат, сцена пустая.) that follows Kuligin's second speech, which West omits")

# ---------------------------------------------------------------- the English lines of all units, voice rows, drama blocks
def ends_p(t):
    """the text already ends with a stop (a closing quotation mark after it does not count)"""
    return t.rstrip("”’\"'").endswith((".", "!", "?", "…")) and len(t.rstrip("”’\"'")) > 0


def sentence(t):
    t = t.strip()
    t = t[:1].upper() + t[1:]
    return t if ends_p(t) else t + "."


def join(parts):
    out = ""
    for t in parts:
        t = t.strip()
        if t:
            out += t if (not out or t[0] in PUNCT and not t.startswith("...")) else " " + t
    return out


def line_en(u, pcs, first_of_speech):
    """the reading text of a unit in English (like the Seagull's tr line)"""
    if u["k"] == "dir":
        return "(" + " ".join(x if ends_p(x) else x.rstrip(".") + "." for _, x in pcs).rstrip() + ")" if pcs else ""
    if u["k"] in ("head", "cast"):
        return "§ " + u["en"]
    body = []
    for kd, x in pcs:
        body.append(x if kd == "S" else f"({x})")
    txt = join(body)
    if u["k"] == "sp":
        lab = EN_NAME[SPK[u["name"]]] if u["name"] in SPK else u["name"]
        if pcs and pcs[0][0] == "N":
            head = f"{lab} ({pcs[0][1].rstrip('.')})"
            rest = join(body[1:])
            return head + ". " + rest if rest else head + "."
        return f"{lab}. {txt}"
    return txt


T = {p: [] for p in PARTS}
TALL = {p: [] for p in PARTS}                                   # with the empty lines, parallel to the Russian units
rows, ru_rows = [], []
drama = {"en": [], "ru": []}
align_json = {p: [] for p in PARTS}
review = []


def add(lst, part, par, speaker, text):
    lst.append({"id": len(lst) + 1, "part": part, "paragraph": par, "speaker": speaker, "text": text})


for p in PARTS:
    Ru = [u for u in RU if u["part"] == p]
    for par, u in enumerate(Ru, 1):
        k = u["k"]
        if k in ("head", "cast"):
            if k == "head":
                en = HEAD_EN[u["t"]]
            else:
                en = CAST_EN[sum(1 for x in Ru[:par] if x["k"] == "cast") - 1]
            u2 = dict(u, en=en)
            T[p].append("§ " + en); TALL[p].append("§ " + en)
            add(rows, p, par, "NARRATOR", en); add(ru_rows, p, par, "NARRATOR", u["t"])
            typ = "head" if k == "head" else "cast"
            drama["en"].append({"part": p, "type": typ, "t": en}); drama["ru"].append({"part": p, "type": typ, "t": u["t"]})
            align_json[p].append({"n": par, "ru": u["t"], "en": en})
            continue
        pcs = EN_LINES.get((p, par - 1))
        assert pcs is not None, (p, par, u["t"][:60])
        if k == "dir":
            ru_text = u["t"]
            en = line_en(u, pcs, True)
            if en:
                T[p].append(en)
                for kd, x in pcs:
                    add(rows, p, par, "NARRATOR", sentence(x))
            TALL[p].append(en)
            add(ru_rows, p, par, "NARRATOR", sentence(ru_text[1:-1].strip()) if True else ru_text)
            drama["ru"].append({"part": p, "type": "dir", "t": ru_text})
            drama["en"].append({"part": p, "type": "dir", "t": en})
            align_json[p].append({"n": par, "ru": ru_text, "en": en})
            continue
        # speech or a further paragraph of it
        code = SPEAKER_CODE.get(u["name"], u["name"])
        name_en = EN_NAME.get(SPK.get(u["name"], ""), u["name"])
        speaker = SPK_KEY.get(SPK[u["name"]], SPK[u["name"]])
        en = line_en(u, pcs, k == "sp") if pcs else ""
        if pcs:
            T[p].append(en)
            for kd, x in pcs:
                add(rows, p, par, "NARRATOR" if kd == "N" else speaker, sentence(x) if kd == "N" else x)
        TALL[p].append(en)
        rp = ru_pieces(u)
        for kd, x in rp:
            add(ru_rows, p, par, "NARRATOR" if kd == "N" else speaker, sentence(x) if kd == "N" else x)

        def block(lang):
            if lang == "ru":
                items = [{"d": x} if kd == "N" else {"s": x} for kd, x in rp]
                nm = (u["name"] if k == "sp" else "")
                if k == "sp" and u["rem"]:
                    nm = u["name"]; items = items            # the remark is the first item (a direction)
            else:
                items = [{"d": x} if kd == "N" else {"s": x} for kd, x in (pcs or [])]
                nm = name_en if k == "sp" else ""
            return {"part": p, "type": "speech", "who": speaker, "name": nm, "items": items}
        drama["ru"].append(block("ru")); drama["en"].append(block("en"))
        align_json[p].append({"n": par, "speaker": speaker, "ru": ((u["rem"] + " ") if u.get("rem") else "") + u["t"], "en": en})

# directions inside a speech: the Russian has more / the English has more
for p in PARTS:
    Ru = [u for u in RU if u["part"] == p]
    for par, u in enumerate(Ru, 1):
        if u["k"] not in ("sp", "cont"):
            continue
        pcs = EN_LINES.get((p, par - 1)) or []
        if not pcs:
            continue
        rn = [x for kd, x in ru_pieces(u) if kd == "N"]; en_ = [x for kd, x in pcs if kd == "N"]
        if len(rn) > len(en_):
            DIFF.append(f"Act {p} [{par}]: the Russian has {len(rn)} direction(s) inside the speech, West {len(en_)}; West omits: " + "; ".join(rn))
        elif len(en_) > len(rn):
            DIFF.append(f"Act {p} [{par}]: West has {len(en_)} direction(s) inside the speech, the Russian {len(rn)}; West adds: " + "; ".join(en_))
DIFF.append("Act II [240]: West's direction in parentheses holds two bracketed insertions [All go out] and [The nurse sings]: brackets removed, each set as a sentence")
DIFF.append("Gutenberg's italics markers _..._ (Latin and French phrases) removed; the words are unchanged")

# the English text for the reading edition has no empty lines; the drama blocks follow it
drama["en"] = [b for b in drama["en"] if (b["type"] == "speech" and b["items"]) or (b["type"] != "speech" and b["t"])]
for p in PARTS:
    T[p] = [t for t in T[p] if t]
assert [len([b for b in drama["en"] if b["part"] == p]) for p in PARTS] == [len(T[p]) for p in PARTS], ([len([b for b in drama["en"] if b["part"] == p]) for p in PARTS], [len(T[p]) for p in PARTS])


def dump(o, f):
    json.dump(o, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


dump(T, "translation_en.json"); dump(drama, "drama.json"); dump(align_json, "alignment.json")
dump(rows, f"{P}_voice_script.json"); dump(ru_rows, f"{P}_voice_script_ru.json")
with open(f"{P}_voice_script.md", "w", encoding="utf-8") as f:
    cur = None
    for r in rows:
        if r["part"] != cur:
            cur = r["part"]; f.write(f"\n## Act {cur}\n\n")
        f.write(f"**{r['speaker']}**: {r['text']}\n\n")
with open("raw/alignment_review.txt", "w", encoding="utf-8") as f:
    for p in PARTS:
        for a in align_json[p]:
            f.write(f"{p}.{a['n']:>3} {a.get('speaker','')}\n  RU {a['ru']}\n  EN {a['en']}\n")
open("raw/differences.txt", "w", encoding="utf-8").write("\n".join(DIFF) + "\n\nTranslator's notes dropped from the text (moved to the glossary):\n" + "\n".join(NOTES) + "\n")
open("raw/review_flags.txt", "w", encoding="utf-8").write("\n".join(REVIEW) + "\n")
plan = json.load(open("scenes_plan.json")) if os.path.exists("scenes_plan.json") else []
first_row = {}
for r in rows:
    first_row.setdefault((r["part"], r["paragraph"]), r["id"])
scenes = [{"id": first_row[(s["part"], s["paragraph"])], "art": s["art"]} for s in plan]
assert [s["id"] for s in scenes] == sorted({s["id"] for s in scenes}), "scene positions must grow"
dump(scenes, "scenes.json")

used = {r["speaker"] for r in rows + ru_rows}
assert used <= set(VOICES), used - set(VOICES)
for fn in ("voices_gemini_en.json", "voices_gemini.json"):
    have = json.load(open(fn, encoding="utf-8")) if os.path.exists(fn) else {}
    new = {k: {"voice": v[0], "style": v[1]} for k, v in VOICES.items() if k not in have and k in used | {"NARRATOR"}}
    if new or not have:
        dump({**have, **new}, fn); print(fn, "written" if not have else f"added {list(new)}")
    else:
        print(fn, "kept as it is")
wr = {k: sum(words(r["text"]) for r in ru_rows if r["part"] == k) for k in PARTS}
we = {k: sum(words(r["text"]) for r in rows if r["part"] == k) for k in PARTS}
print("RU words spoken", sum(wr.values()), "| EN words spoken", sum(we.values()), "| about", round(sum(we.values()) / 150), "min at 150 wpm | rows", len(rows), len(ru_rows), "| scenes", len(scenes))
cum = 0
for k in PARTS:
    cum += we[k]
    print(f"  Act {k:>3}  RU {wr[k]:5}  EN {we[k]:5}  {we[k] / 150:5.1f} min   cumulative {cum / 150:6.1f} min")
print("flags:", len(REVIEW), "differences:", len(DIFF))
