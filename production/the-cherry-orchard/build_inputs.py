#!/usr/bin/env python3
"""The Cherry Orchard: aligns the Gutenberg English (Julius West, #7986) with the Russian (ru.wikisource) speech by speech (units.py), then writes
translation_en.json, source_clean.json, the English and Russian voice scripts (+ .md), voices_kokoro.json and align_report.txt.
Display paragraph = one speech ('NAME. text', continuation paragraphs of the same speech joined, short stage directions inline in brackets) or one longer
stand-alone stage direction ('(text)'); the first paragraph of every act is the setting, without brackets. In the voice script inline directions are split out to the
narrator when they describe an action (entrances, exits, gestures) and dropped when they are only delivery cues ('(Softly)', '(To Anya)', '(Pause)')."""
import json, re, difflib, collections
from units import RU, EN
PARTS = ["I", "II", "III", "IV"]
NAMES = {"I": "The Nursery", "II": "The Field", "III": "The Ball", "IV": "The Departure"}
EN_NAME = {"LUBOV": "LUBOV ANDREYEVNA", "ANYA": "ANYA", "VARYA": "VARYA", "GAEV": "GAEV", "LOPAKHIN": "LOPAKHIN", "TROFIMOV": "TROFIMOV", "PISCHIN": "PISCHIN", "CHARLOTTA": "CHARLOTTA",
           "EPIKHODOV": "EPIKHODOV", "DUNYASHA": "DUNYASHA", "FIERS": "FIERS", "YASHA": "YASHA", "TRAMP": "A TRAMP", "STATION": "STATION-MASTER"}
RU_NAME = {"LUBOV": "ЛЮБОВЬ АНДРЕЕВНА", "ANYA": "АНЯ", "VARYA": "ВАРЯ", "GAEV": "ГАЕВ", "LOPAKHIN": "ЛОПАХИН", "TROFIMOV": "ТРОФИМОВ", "PISCHIN": "ПИЩИК", "CHARLOTTA": "ШАРЛОТТА",
           "EPIKHODOV": "ЕПИХОДОВ", "DUNYASHA": "ДУНЯША", "FIERS": "ФИРС", "YASHA": "ЯША", "TRAMP": "ПРОХОЖИЙ", "STATION": "НАЧАЛЬНИК СТАНЦИИ"}
ACTNO = {"I": "one", "II": "two", "III": "three", "IV": "four"}
ACTNO_RU = {"I": "Действие первое", "II": "Действие второе", "III": "Действие третье", "IV": "Действие четвёртое"}
CAPS = re.compile(r"\b[A-Z][A-Z’]{2,}(?:-[A-Z]+)?\b")


def titlecase_names(s):
    return CAPS.sub(lambda m: "-".join(w.capitalize() for w in m.group().split("-")).replace("’S", "’s"), s)


def clean_en(s):
    s = re.sub(r"_([^_]+)_", r"\1", s).replace("--", "—")
    s = re.sub(r"\)\.\s+(?=[A-Z“])", ") ", s)               # '[To LUBOV]. If you...' in the Gutenberg file
    return re.sub(r"\s+", " ", titlecase_names(s)).strip()


def clean_ru(s):
    return re.sub(r"\s+", " ", s.replace(" ", " ")).strip()


def split_groups(s):
    """top-level (...) groups: [(is_dir, text)]"""
    out, depth, cur, start_in = [], 0, "", False
    for ch in s:
        if ch == "(":
            if depth == 0:
                out.append((False, cur)); cur = ""
            else:
                cur += ch
            depth += 1
        elif ch == ")" and depth > 0:
            depth -= 1
            if depth == 0:
                out.append((True, cur)); cur = ""
            else:
                cur += ch
        else:
            cur += ch
    out.append((False, cur))
    return out


EN_KEEP = re.compile(r"^(exit|exeunt|exits|enter|enters)\b", re.I)
EN_MOVE = re.compile(r"\b(go out|goes out|go in|goes in|goes|go|out|enters?|leads?|appears|comes in|come in|follows?|runs out|exit)\b", re.I)
EN_BAD = re.compile(r"^(to |aside|softly|gaily|joyfully|angrily|through|with |as if|in a|in an|not |after |frightened|laughing|sadly|sternly|excited|quickly|quietly|coldly|pause|looking|speaking|hardly|looks into her room|thoughtfully)", re.I)
RU_MOVE = re.compile(r"(входит|входят|уходит|уходят|уводит|выходит|выходят|убегает|выбегает|уезжа|идут\b)", re.I)
RU_KEEP = re.compile(r"^(голос)", re.I)
RU_BAD = re.compile(r"^(тихо|весело|сердито|смеясь|в |с |после|к |ему|ей|им|ане|вар|петр|сквозь|громко|строго|горячо|радостно|грустно|холодно|через|быстро|испуган|шепотом|задумчиво|вдруг|не |входя|взглянув)", re.I)


def keep_en(g):
    g = g.strip()
    if EN_KEEP.match(g) or EN_MOVE.search(g):
        return True
    if EN_BAD.match(g):
        return False
    return len(g.split()) >= 8


def keep_ru(g):
    g = g.strip()
    if RU_KEEP.match(g) or RU_MOVE.search(g):
        return True
    if RU_BAD.match(g):
        return False
    return len(g.split()) >= 6


def plain(t):
    """nested brackets inside a direction are read as commas"""
    return re.sub(r"\s+([,:;])", r"\1", t.replace(" (", ", ").replace("(", ", ").replace(")", "")).replace(",,", ",")


def long_cut(t, lim=1500):
    if len(t) <= lim:
        return [t]
    sents = re.split(r"(?<=[.!?…»”])\s+(?=[A-ZА-ЯЁ«“—])", t)
    out, cur = [], ""
    for x in sents:
        if cur and len(cur) + 1 > lim - len(x):
            out.append(cur); cur = x
        else:
            cur = (cur + " " + x) if cur else x
    if cur:
        out.append(cur)
    return out


NOM_EN = {"LUBOV": "Lubov Andreyevna", "ANYA": "Anya", "VARYA": "Varya", "GAEV": "Gaev", "LOPAKHIN": "Lopakhin", "TROFIMOV": "Trofimov", "PISCHIN": "Pischin", "CHARLOTTA": "Charlotta",
          "EPIKHODOV": "Epikhodov", "DUNYASHA": "Dunyasha", "FIERS": "Fiers", "YASHA": "Yasha", "TRAMP": "The Tramp", "STATION": "The Station-Master"}
NOM_RU = {"LUBOV": "Любовь Андреевна", "ANYA": "Аня", "VARYA": "Варя", "GAEV": "Гаев", "LOPAKHIN": "Лопахин", "TROFIMOV": "Трофимов", "PISCHIN": "Пищик", "CHARLOTTA": "Шарлотта",
          "EPIKHODOV": "Епиходов", "DUNYASHA": "Дуняша", "FIERS": "Фирс", "YASHA": "Яша", "TRAMP": "Прохожий", "STATION": "Начальник станции"}


def narrate(d, lang, who):
    """voice text of an inline direction: a bare 'Exit.' gets its subject; the cue in 'Голос Ани (весело): ...' is dropped"""
    d = d.strip().rstrip(".")
    if lang == "en":
        d = re.sub(r"[.,]?\s*Thoughtfully:?$", "", d)
        if re.fullmatch(r"(?i)exit( quickly| slowly)?", d):
            return f"{NOM_EN[who]} exits" + (d[4:] if len(d) > 4 else "")
    else:
        d = re.sub(r"^(Голос [А-Яа-яЁё]+) \([^()]*\)", r"\1", d)
        if re.fullmatch(r"(?i)(быстро )?уходит( быстро)?", d):
            return f"{NOM_RU[who]} " + d[0].lower() + d[1:]
    return d


def lead_cap(s):
    return s[:1].upper() + s[1:]


def ru_unit_text(u):
    t = clean_ru(u["text"])
    if u["kind"] == "S" and u["lead"]:
        t = f"({u['lead'].strip()}) {t}"
    return t


def en_unit_text(u):
    return clean_en(u["text"])


# ---------- alignment: EN unit index of every RU unit
align, report = [], []
for ai in range(4):
    a = [u["key"] for u in RU[ai]]; b = [u["key"] for u in EN[ai]]
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    m = {}
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1):
                m[i1 + k] = j1 + k
        else:
            report.append((PARTS[ai], tag, [(u["key"], u["text"][:140]) for u in RU[ai][i1:i2]], [(u["key"], u["text"][:140]) for u in EN[ai][j1:j2]]))
    align.append(m)

# ---------- groups ("paragraphs" of the voice script) from the English units, the month's way
groups = []
for ai in range(4):
    g, no, prev_stand, prev_len = [], 0, True, 0
    for u in EN[ai]:
        stand = u["kind"] == "N"
        if stand or prev_stand or prev_len > 70 or no == 0:
            no += 1
        g.append(no)
        prev_stand, prev_len = stand, len(u["text"].split())
    groups.append(g)
ru_groups = []
for ai in range(4):
    g, last = [], None
    for i in range(len(RU[ai])):
        if i in align[ai]:
            last = groups[ai][align[ai][i]]
        g.append(last)
    nxt = None
    for i in range(len(g) - 1, -1, -1):          # a leading unmatched unit takes the next matched group
        if g[i] is None:
            g[i] = nxt
        else:
            nxt = g[i]
    ru_groups.append(g)


def display(units, lang, ai):
    out = []
    for i, u in enumerate(units):
        txt = en_unit_text(u) if lang == "en" else ru_unit_text(u)
        if u["kind"] == "N":
            out.append(txt if i == 0 else f"({txt})")
        else:
            nm = (EN_NAME if lang == "en" else RU_NAME)[u["key"]]
            out.append(f"{nm}. {txt}")
    return out


def voice_rows(units, lang, grp):
    rows, n = [], 0
    keep = keep_en if lang == "en" else keep_ru
    for ai, us in enumerate(units):
        for i, u in enumerate(us):
            txt = en_unit_text(u) if lang == "en" else ru_unit_text(u)
            part, par = PARTS[ai], grp[ai][i]
            def add(sp, t):
                nonlocal n
                t = re.sub(r"([.!?…][”»])\.$", r"\1", re.sub(r"\s+", " ", t).strip())
                if not re.search(r"[A-Za-zА-Яа-яЁё]", t):
                    return
                n += 1
                rows.append({"id": n, "part": part, "paragraph": par, "speaker": sp, "text": t})
            if u["kind"] == "N":
                t = txt
                if i == 0:
                    t = (f"Act {ACTNO[part]}. " if lang == "en" else ACTNO_RU[part] + ". ") + t
                add("NARRATOR", plain(t))
                continue
            for is_dir, g in split_groups(txt):
                if is_dir:
                    if keep(g):
                        d = plain(narrate(g, lang, u["key"]))
                        add("NARRATOR", lead_cap(d) + ".")
                else:
                    for piece in long_cut(g.strip()):
                        add(u["key"], piece)
    return rows


en_rows = voice_rows(EN, "en", groups)
ru_rows = voice_rows(RU, "ru", ru_groups)
# an English paragraph without any Russian row gets the first Russian row that follows it, so scenes can be mapped
for part in PARTS:
    need = sorted({r["paragraph"] for r in en_rows if r["part"] == part})
    pr = [r for r in ru_rows if r["part"] == part]
    for k in need:
        if not any(r["paragraph"] == k for r in pr):
            nxt = next((r for r in pr if r["paragraph"] > k), None)
            if nxt is not None:
                nxt["paragraph"] = k
# ru groups must not run backwards
for part in PARTS:
    last = 0
    for r in [r for r in ru_rows if r["part"] == part]:
        r["paragraph"] = max(r["paragraph"], last); last = r["paragraph"]

T = {p: display(EN[i], "en", i) for i, p in enumerate(PARTS)}
S = {p: display(RU[i], "ru", i) for i, p in enumerate(PARTS)}
json.dump(T, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump([{"part": p, "paragraphs": S[p], "other_blocks": []} for p in PARTS], open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(en_rows, open("The_Cherry_Orchard_voice_script.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(ru_rows, open("The_Cherry_Orchard_voice_script_ru.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
with open("The_Cherry_Orchard_voice_script.md", "w", encoding="utf-8") as f:
    cur = None
    for r in en_rows:
        if r["part"] != cur:
            cur = r["part"]; f.write(f"\n## Act {cur} · {NAMES[cur]}\n\n")
        f.write(f"**{r['speaker']}**: {r['text']}\n\n")
KOK = {"NARRATOR": ("bm_george", 0.95, "en-gb"), "LUBOV": ("bf_isabella", 1.0, "en-gb"), "ANYA": ("bf_lily", 1.0, "en-gb"), "VARYA": ("bf_emma", 0.97, "en-gb"),
       "GAEV": ("bm_fable", 1.0, "en-gb"), "LOPAKHIN": ("bm_lewis", 1.0, "en-gb"), "TROFIMOV": ("bm_daniel", 0.97, "en-gb"), "PISCHIN": ("am_michael", 0.97, "en-us"),
       "CHARLOTTA": ("bf_alice", 0.95, "en-gb"), "EPIKHODOV": ("am_puck", 1.05, "en-us"), "DUNYASHA": ("af_nicole", 1.0, "en-us"), "FIERS": ("am_onyx", 0.88, "en-us"),
       "YASHA": ("am_eric", 1.0, "en-us"), "TRAMP": ("am_liam", 0.9, "en-us"), "STATION": ("am_adam", 0.95, "en-us")}
used = {r["speaker"] for r in en_rows} | {r["speaker"] for r in ru_rows}
assert used <= set(KOK), used - set(KOK)
json.dump({k: {"voice": v[0], "speed": v[1], "lang": v[2]} for k, v in KOK.items() if k in used}, open("voices_kokoro.json", "w"), indent=1)
with open("align_report.txt", "w", encoding="utf-8") as f:
    for part, tag, ru, en in report:
        f.write(f"ACT {part} {tag}\n  RU {ru}\n  EN {en}\n")
w = collections.Counter(); wr = collections.Counter()
for r in en_rows: w[r["part"]] += len(r["text"].split())
for r in ru_rows: wr[r["part"]] += len(r["text"].split())
print("EN rows", len(en_rows), "words", dict(w), sum(w.values()), "min", round(sum(w.values()) / 150))
print("RU rows", len(ru_rows), "words", dict(wr), sum(wr.values()))
print("speakers EN", collections.Counter(r["speaker"] for r in en_rows).most_common())
print("speakers RU", collections.Counter(r["speaker"] for r in ru_rows).most_common())
print("narrator rows EN/RU", sum(r["speaker"] == "NARRATOR" for r in en_rows), sum(r["speaker"] == "NARRATOR" for r in ru_rows))
print("alignment differences:", len(report))
