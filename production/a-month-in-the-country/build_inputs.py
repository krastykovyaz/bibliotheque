#!/usr/bin/env python3
"""A Month in the Country: joins the hand-written English translation (tr/t*.txt, one line per row of the Russian text, 'id|speaker|text')
with the cleaned Russian rows (rows_ru.json, made by clean_source.py) and writes translation_en.json, source_clean.json, the voice
script (json and md) and voices_kokoro.json.
Display paragraph = one speech or one stage direction ("NAME. text" / "(stage direction)"); the first paragraph of every act is the
setting, without brackets. The voice script splits inline stage directions "(He rises.)" out of a speech into narrator rows and drops pure
delivery cues ("(Briskly.)", "(To Rakitin.)", "(After a pause.)")."""
import glob, json, re, collections

RU = json.load(open("rows_ru.json", encoding="utf-8"))["rows"]
ACTS = {"I": (0, 379), "II": (380, 798), "III": (799, 1176), "IV": (1177, 1420), "V": (1421, 1752)}
NAMES = {"I": "The Drawing-Room", "II": "The Garden", "III": "The Confession", "IV": "The Hall", "V": "The Parting"}
EN_NAME = {"NP": "NATALYA PETROVNA", "RAK": "RAKITIN", "BEL": "BELYAEV", "VER": "VERA", "SHP": "SHPIGELSKY", "ISL": "ISLAYEV", "ANN": "ANNA SEMYONOVNA",
           "LIZ": "LIZAVETA BOGDANOVNA", "BOL": "BOLSHINTSOV", "SCH": "SCHAAF", "KAT": "KATYA", "KOL": "KOLYA", "MAT": "MATVEI"}
RU_NAME = {"NP": "НАТАЛЬЯ ПЕТРОВНА", "RAK": "РАКИТИН", "BEL": "БЕЛЯЕВ", "VER": "ВЕРА", "SHP": "ШПИГЕЛЬСКИЙ", "ISL": "ИСЛАЕВ", "ANN": "АННА СЕМЁНОВНА",
           "LIZ": "ЛИЗАВЕТА БОГДАНОВНА", "BOL": "БОЛЬШИНЦОВ", "SCH": "ШААФ", "KAT": "КАТЯ", "KOL": "КОЛЯ", "MAT": "МАТВЕЙ"}
RU_SPEAKER = {"Наталья Петровна": "NP", "Ракитин": "RAK", "Беляев": "BEL", "Вера": "VER", "Шпигельский": "SHP", "Ислаев": "ISL", "Анна Семёновна": "ANN",
              "Лизавета Богдановна": "LIZ", "Большинцов": "BOL", "Шааф": "SCH", "Катя": "KAT", "Коля": "KOL", "Матвей": "MAT"}
RU_FIX = [("Александры ч", "Александрыч"), ("н>е", "не"), ("Каге", "Кате"), ("Вы любите наблюдать", "Вы любите наблюдать")]


def key(i):
    m = re.match(r"(\d+)([a-z]*)$", i)
    return int(m.group(1)), m.group(2)


def read(pattern):
    out = {}
    for f in glob.glob(pattern):
        for ln in open(f, encoding="utf-8").read().splitlines():
            if not ln.strip():
                continue
            i, k, t = ln.split("|", 2)
            assert i not in out, ("duplicate", i)
            out[i] = (k, t)
    return out


EN = read("tr/t*.txt")
OV = read("tr/ru_ovr.txt")
ids = sorted(EN, key=key)
assert {key(i)[0] for i in ids} == set(range(len(RU))), "rows missing: %s" % sorted(set(range(len(RU))) - {key(i)[0] for i in ids})[:20]
for i in ids:
    if key(i)[1] or EN[i][0] == "+" and False:
        assert i in OV, ("split row without a Russian override", i)


def clean_ru(s):
    s = re.sub(r"^[.,]\s*", "", s.strip())
    for a, b in RU_FIX:
        s = s.replace(a, b)
    s = s.replace(" ", " ").replace("&nbsp;", " ")
    return re.sub(r"\s+", " ", s).strip()


def ru_text(i, k):
    if i in OV:
        return clean_ru(OV[i][1])
    r = RU[key(i)[0]]
    t = clean_ru(r["text"])
    if r["kind"] == "speech" and k == "N":                      # a stage direction that the source gave as a speech: "Коля вдруг ... вбегает"
        t = (r["speaker"] + " " + t).strip()
        if not t.endswith((".", "!", "?")):
            t += "."
        return t
    if r["kind"] == "speech" and r["dir"] and k != "N":
        d = r["dir"].strip().rstrip(".")
        t = f"({d}) {t}"
    return t


def lead_cap(s):
    return s[:1].upper() + s[1:]


# ---- units, with the continuation speaker resolved
units, last = [], None
for i in ids:
    k, t = EN[i]
    if k == "+":
        assert last, i
        sp, cont = last, True
    elif k == "N":
        sp, cont = "N", False
    else:
        sp, cont = k, False
        last = k
    units.append({"id": i, "speaker": sp, "cont": cont, "en": t.strip(), "ru": ru_text(i, k), "row": key(i)[0]})

ACT_OF = {}
for p, (a, b) in ACTS.items():
    for r in range(a, b + 1):
        ACT_OF[r] = p

T, S = {p: [] for p in ACTS}, {p: [] for p in ACTS}
first_in_act = set()
for u in units:
    p = ACT_OF[u["row"]]
    u["part"] = p
    start = not T[p]
    if start:
        assert u["speaker"] == "N", ("act must open with a setting", u["id"])
        first_in_act.add(u["id"])
        en_d, ru_d = u["en"], u["ru"]
    elif u["speaker"] == "N":
        en_d, ru_d = f"({u['en']})", f"({u['ru']})"
    elif u["cont"]:
        en_d, ru_d = u["en"], u["ru"]
    else:
        en_d, ru_d = f"{EN_NAME[u['speaker']]}. {u['en']}", f"{RU_NAME[u['speaker']]}. {u['ru']}"
    T[p].append(en_d)
    S[p].append(ru_d)
    u["n"] = len(T[p])

# ---- voice script
NARR = re.compile(r"^(?:He|She|They|It|His|Her|Their|Natalya|Rakitin|Belyaev|Vera|Verochka|Katya|Kolya|Islayev|Schaaf|Shpigelsky|Bolshintsov|Matvei|Anna|Lizaveta|Alone|Both|All|Enter|Exit|Vera|Matvei|Kolya)\b")
ACTNO = {"I": "one", "II": "two", "III": "three", "IV": "four", "V": "five"}
rows, dropped, n = [], collections.Counter(), 0


unit_of, cur_unit = {}, [0]


def add(part, par, sp, text):
    global n
    text = text.strip()
    if not re.search(r"[A-Za-z]", text):
        return
    n += 1
    unit_of[n] = cur_unit[0]
    rows.append({"id": n, "part": part, "paragraph": par, "speaker": sp, "text": text})


par_no, prev_standalone, prev_len = collections.defaultdict(int), True, 0
for u in units:
    cur_unit[0] = u["row"]
    p = u["part"]
    standalone = u["speaker"] == "N"
    if standalone or prev_standalone or prev_len > 70 or par_no[p] == 0:
        par_no[p] += 1                                          # a new "paragraph" (longer pause) around stage directions and after long speeches
    par = par_no[p]
    prev_standalone, prev_len = standalone, len(u["en"].split())
    if standalone:
        t = u["en"]
        if u["id"] in first_in_act:
            t = f"Act {ACTNO[p]}. " + t
        add(p, par, "NARRATOR", t)
        continue
    pos = 0
    pieces = []
    for m in re.finditer(r"\(([^()]*)\)", u["en"]):
        pieces.append(("S", u["en"][pos:m.start()]))
        g = m.group(1).strip()
        if NARR.match(g) or len(g.split()) >= 6:
            pieces.append(("N", lead_cap(g.rstrip(".") + ".")))
        else:
            dropped[g] += 1
        pos = m.end()
    pieces.append(("S", u["en"][pos:]))
    for kind, txt in pieces:
        txt = txt.strip()
        if kind == "S":
            add(p, par, u["speaker"], txt)
        else:
            add(p, par, "NARRATOR", txt)

# ---- write
json.dump(unit_of, open("unit_rows.json", "w"))
EPI = None
json.dump(T, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump([{"part": p, "paragraphs": S[p], "other_blocks": []} for p in ACTS], open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(rows, open("A_Month_in_the_Country_voice_script.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
with open("A_Month_in_the_Country_voice_script.md", "w", encoding="utf-8") as f:
    cur = None
    for r in rows:
        if r["part"] != cur:
            cur = r["part"]; f.write(f"\n## Act {cur} · {NAMES[cur]}\n\n")
        f.write(f"**{r['speaker']}**: {r['text']}\n\n")
VOICES = {"NARRATOR": ("bm_george", 0.95, "en-gb"), "NP": ("bf_isabella", 1.0, "en-gb"), "VER": ("bf_lily", 1.0, "en-gb"), "ANN": ("bf_alice", 0.92, "en-gb"),
          "LIZ": ("bf_emma", 0.97, "en-gb"), "KAT": ("af_nicole", 1.0, "en-us"), "RAK": ("bm_daniel", 0.97, "en-gb"), "BEL": ("bm_lewis", 1.0, "en-gb"),
          "SHP": ("bm_fable", 1.02, "en-gb"), "ISL": ("am_michael", 0.97, "en-us"), "BOL": ("am_onyx", 0.9, "en-us"), "SCH": ("am_eric", 0.9, "en-us"),
          "KOL": ("am_puck", 1.08, "en-us"), "MAT": ("am_liam", 0.97, "en-us")}
json.dump({k: {"voice": v[0], "speed": v[1], "lang": v[2]} for k, v in VOICES.items()}, open("voices_kokoro.json", "w"), indent=1)
used = {r["speaker"] for r in rows}
assert used <= set(VOICES), used - set(VOICES)
words = collections.Counter()
for r in rows:
    words[r["part"]] += len(r["text"].split())
print("units", len(units), "voice rows", len(rows), "speakers", collections.Counter(r["speaker"] for r in rows).most_common())
print("English words per act", dict(words), "total", sum(words.values()), "-> about", round(sum(words.values()) / 150), "min at 150 wpm")
print("dropped delivery cues:", sum(dropped.values()), dropped.most_common(25))
