#!/usr/bin/env python3
"""Uncle Vanya: builds, from the Gutenberg English text (Marian Fell, ebook 1756, raw/en.txt) and the ru.wikisource Russian text (raw/1-4.wiki):
translation_en.json, source_clean.json, the English and Russian voice scripts, unit_rows.json (voice row id -> unit), voices_kokoro.json and align_report.json.
The two texts are aligned speech by speech (align.py / build_units.py); nothing is invented: a speech or direction that exists in one text only is a unit with the
other side empty (it gets a row in one voice script only)."""
import json, re, collections, os
from build_units import *

PARTS = ["I", "II", "III", "IV"]
NAMES = {"I": "Tea in the Garden", "II": "A Night of Storm", "III": "The Professor's Plan", "IV": "The Departure"}
EN_NAME = {"SER": "SEREBRAKOFF", "HEL": "HELENA", "SON": "SONIA", "MAR_V": "MME. VOITSKAYA", "VAN": "VOITSKI", "AST": "ASTROFF", "TEL": "TELEGIN", "NAN": "MARINA", "WRK": "WORKMAN", "WCH": "VOICE OF THE WATCHMAN"}
RU_NAME = {"SER": "СЕРЕБРЯКОВ", "HEL": "ЕЛЕНА АНДРЕЕВНА", "SON": "СОНЯ", "MAR_V": "ВОЙНИЦКАЯ", "VAN": "ВОЙНИЦКИЙ", "AST": "АСТРОВ", "TEL": "ТЕЛЕГИН", "NAN": "МАРИНА", "WRK": "РАБОТНИК", "WCH": "ГОЛОС СТОРОЖА"}
ACTNO_EN = {"I": "one", "II": "two", "III": "three", "IV": "four"}
ACTNO_RU = {"I": "первое", "II": "второе", "III": "третье", "IV": "четвёртое"}
# scan errors found in the Russian text (listed in the report): "Андрееене" (typo), "Cторож" (Latin C in a Cyrillic word), "берет, его" (stray comma in a stage direction)
RU_FIX = [("Андрееене", "Андреевне"), ("Cторож", "Сторож"), ("берет, его за руку", "берет его за руку")]


def en_clean(s):
    if s is None: return None
    s = s.replace("[", "(").replace("]", ")").replace("--", "\u2014").replace("_", "")
    s = re.sub(r"\bMME\.", "Mme.", s)
    s = re.sub(r"\b([A-Z]{3,}) 'S\b", r"\1's", s)           # Fell's "VOITSKI 'S arm" (stray space before the possessive)
    s = re.sub(r"\b([A-Z])([A-Z]{2,})('S)?\b", lambda m: m.group(1) + m.group(2).lower() + ("'s" if m.group(3) else ""), s)
    s = re.sub(r"\(\s+", "(", s); s = re.sub(r"\s+\)", ")", s); s = re.sub(r"\)\)", ")", s) if s.count(")") > s.count("(") else s
    return re.sub(r"\s+", " ", s).strip()


def ru_clean(s):
    if s is None: return None
    for a, b in RU_FIX: s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


def unparen(s):
    """A standalone stage direction that is one bracketed group -> without the brackets (they are added back as '(...)' for display)."""
    s = s.strip()
    if s.startswith("(") and s.endswith(")") and s.count("(") == 1 and s.count(")") == 1: return s[1:-1].strip()
    return s


def sentence(s):
    s = s.strip()
    return s[:1].upper() + s[1:] if s else s


E_, R_ = en_items(), ru_items()
by_part = {p: units_for(p, E_, R_) for p in PARTS}
T, S = {p: [] for p in PARTS}, {p: [] for p in PARTS}
units = []
report = {"unpaired_speeches": [], "merged": [], "unpaired_directions": 0}
for p in PARTS:
    for k, u in enumerate(by_part[p]):
        u["part"] = p; u["n"] = k
        u["en"] = en_clean(u["en"]); u["ru"] = ru_clean(u["ru"])
        sp = u["sp"]
        if sp == "N":
            if not u.get("setting"):
                if u["en"]: u["en"] = unparen(u["en"])
                if u["ru"]: u["ru"] = unparen(u["ru"])
            if u.get("setting"):
                d_en, d_ru = u["en"], u["ru"]
            else:
                d_en = f"({u['en'].rstrip('.')}.)" if u["en"] else None
                d_ru = f"({u['ru'].rstrip('.')}.)" if u["ru"] else None
            if u["en"] is None or u["ru"] is None: report["unpaired_directions"] += 1
        else:
            def disp(label, d, t): return None if t is None else f"{label}. " + (f"({sentence(d)}) " if d else "") + t
            d_en = disp(EN_NAME[sp].replace("MME. VOITSKAYA", "MME. VOITSKAYA"), en_clean(u.get("dir_en")), u["en"])
            d_ru = disp(RU_NAME[sp], ru_clean(u.get("dir_ru")), u["ru"])
            if u.get("mode") in ("en_only", "ru_only"): report["unpaired_speeches"].append({"part": p, "unit": k, "speaker": sp, "mode": u["mode"], "text": (u["en"] or u["ru"])[:120]})
            if u.get("mode") in ("en_merged", "ru_merged"): report["merged"].append({"part": p, "unit": k, "speaker": sp, "mode": u["mode"], "text": (u["en"] if u["mode"] == "en_merged" else u["ru"])[:120]})
        u["d_en"], u["d_ru"] = d_en, d_ru
        if d_en: T[p].append(d_en)
        if d_ru: S[p].append(d_ru)
        units.append(u)

# ---------------------------------------------------------------- voice scripts
NARR_EN = re.compile(r"^(?:The (?:Workman|Watchman) \w+|He|She|They|It|His|Her|Their|Both|All|Enter|Exit|Alone|Serebrakoff|Helena|Sonia|Voitski|Astroff|Telegin|Marina|Mme\.|Workman|Watchman)\b")
VERB_EN = re.compile(r"^[A-Z][a-z]+(?<!ss)(?<!us)(?<!ous)s\b")
FIN_RU = re.compile(r"\b(?!нет\b)[а-яё]+(?:ет|ёт|ит|ют|ут|ят)(?:ся)?\b", re.I)


def keep_en(g):
    g = g.strip().rstrip(".")
    if re.match(r"(?i)^(a pause|pause)$", g): return False
    return bool(NARR_EN.match(g) or VERB_EN.match(g) or len(g.split()) >= 6)


def keep_ru(g):
    g = g.strip().rstrip(".")
    if re.match(r"(?i)^(пауза|после паузы)$", g): return False
    return bool(FIN_RU.search(g))


def pieces(text, lead, keep):
    """-> list of ('S', text) / ('N', direction). A leading direction (delivery note before the speech) is read if it is an action."""
    out = []
    if lead and keep(lead): out.append(("N", sentence(lead.rstrip(".") + ".")))
    pos, buf = 0, ""
    for m in re.finditer(r"\(([^()]*)\)", text):
        buf += text[pos:m.start()]
        if keep(m.group(1)):
            out.append(("S", buf)); buf = ""; out.append(("N", sentence(m.group(1).strip().rstrip(".") + ".")))
        pos = m.end()
    buf += text[pos:]; out.append(("S", buf))
    # a chunk that follows a cut-out direction must not start with the direction's closing punctuation ("(Стреляет в него). Бац!", "(указывая ...), почти")
    return [(k, re.sub(r"^[\s.,;:]+", "", re.sub(r"\s+", " ", t)).strip()) for k, t in out if re.search(r"\w", t)]


def long_cut(t, lim=1500):
    if len(t) <= lim: return [t]
    sents = re.split(r"(?<=[.!?…»”])\s+(?=[А-ЯЁA-Z«—“])", t)
    out, cur = [], ""
    for x in sents:
        if cur and len(cur) + 1 + len(x) > lim: out.append(cur); cur = x
        else: cur = (cur + " " + x) if cur else x
    if cur: out.append(cur)
    return out


# paragraph numbers per part (shared by both languages): a new paragraph around stage directions and after long speeches
par_no, prev_standalone, prev_len = collections.defaultdict(int), True, 0
for u in units:
    p = u["part"]; standalone = u["sp"] == "N"
    if standalone or prev_standalone or prev_len > 70 or par_no[p] == 0: par_no[p] += 1
    u["par"] = par_no[p]
    prev_standalone = standalone
    prev_len = len((u["en"] or "").split()) if u["en"] else int(len((u["ru"] or "").split()) * 1.3)


def script(lang):
    rows, urow = [], {}
    for u in units:
        t = u[lang]
        if t is None: continue
        p = u["part"]
        def add(sp, txt):
            for x in (long_cut(txt) if lang == "ru" else [txt]):
                rows.append({"id": len(rows) + 1, "part": p, "paragraph": u["par"], "speaker": sp, "text": x}); urow[len(rows)] = u["part"] + ":" + str(u["n"])
        if u["sp"] == "N":
            txt = t
            if u.get("setting"): txt = (f"Act {ACTNO_EN[p]}. " if lang == "en" else f"Действие {ACTNO_RU[p]}. ") + txt
            else: txt = sentence(txt)
            add("NARRATOR", txt)
        else:
            lead = u.get("dir_en") if lang == "en" else u.get("dir_ru")
            lead = en_clean(lead) if lang == "en" else lead
            for kind, txt in pieces(t, lead, keep_en if lang == "en" else keep_ru):
                add("NARRATOR" if kind == "N" else u["sp"], txt)
    return rows, urow


en_rows, en_urow = script("en")
ru_rows, ru_urow = script("ru")
P = "Uncle_Vanya"
json.dump(T, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump([{"part": p, "paragraphs": S[p], "other_blocks": []} for p in PARTS], open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(en_rows, open(f"{P}_voice_script.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(ru_rows, open(f"{P}_voice_script_ru.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump({"en": en_urow, "ru": ru_urow}, open("unit_rows.json", "w"))
with open(f"{P}_voice_script.md", "w", encoding="utf-8") as f:
    cur = None
    for r in en_rows:
        if r["part"] != cur: cur = r["part"]; f.write(f"\n## Act {cur} \u00b7 {NAMES[cur]}\n\n")
        f.write(f"**{r['speaker']}**: {r['text']}\n\n")
VOICES = {"NARRATOR": ("bm_george", .95, "en-gb"), "SER": ("bm_fable", 1.0, "en-gb"), "HEL": ("bf_emma", .97, "en-gb"), "SON": ("bf_lily", 1.0, "en-gb"), "MAR_V": ("bf_alice", .92, "en-gb"),
          "VAN": ("bm_daniel", .97, "en-gb"), "AST": ("bm_lewis", 1.0, "en-gb"), "TEL": ("am_eric", .95, "en-us"), "NAN": ("bf_isabella", .9, "en-gb"), "WRK": ("am_liam", .97, "en-us"), "WCH": ("am_puck", 1.0, "en-us")}
json.dump({k: {"voice": v[0], "speed": v[1], "lang": v[2]} for k, v in VOICES.items()}, open("voices_kokoro.json", "w"), indent=1)
assert {r["speaker"] for r in en_rows + ru_rows} <= set(VOICES)
json.dump(report, open("align_report.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for lang, rows in (("en", en_rows), ("ru", ru_rows)):
    w = collections.Counter()
    for r in rows: w[r["part"]] += len(r["text"].split())
    print(lang, "rows", len(rows), "words per act", dict(w), "total", sum(w.values()), "-> %d min at 150 wpm" % round(sum(w.values()) / 150), "longest row", max(len(r["text"]) for r in rows), "chars")
print("units", len(units), report["unpaired_directions"], "unpaired directions;", len(report["unpaired_speeches"]), "unpaired speeches;", len(report["merged"]), "merged")
