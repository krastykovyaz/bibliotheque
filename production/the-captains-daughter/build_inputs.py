#!/usr/bin/env python3
"""The Captain's Daughter: from source_clean.json (the Russian) and tr/0*.txt (the English: one paragraph a line, in the order of the Russian; "== I" opens a chapter (XIII = the Epilogue),
"|X|" switches the speaker, text before the first mark is the narrator's) and scenes_plan.json (make_art.py) writes translation_en.json, scenes.json, the English and the
Russian voice scripts and (only when missing or incomplete) the Gemini voice tables, plus glossary_all.txt (the tr/gloss_*.txt files joined).
The Russian text is only cut into rows, never changed. Hand-set voices in voices_gemini*.json are never overwritten: a speaker already there keeps its entry."""
import glob, json, os, re, sys
sys.path.insert(0, "../pipeline")
sys.dont_write_bytecode = True
import ru_split
# the pipeline's list of speech verbs is short; Pushkin's attributions use more ("— ворчал он", "— шептал Савельич"): a wider list, so that the cutter finds the author's words
ru_split.ATTR = re.compile(r"(говор|сказал|спрос|ответ|отвеч|кричал|крикн|закрич|вскрич|продолж|воскли|вскрик|прибав|замет|перебил|перерв|прервал|прерыв|шепт|шепн|промолв|вздох|возраз|молв|подхв|подтверд|дума|ворч|твердил|повторял|произнес|сказыв|заключ|прошепт|пробормот|проговор|объявил|возгласил|вопил|спросил|осведом|воскликн|вмешал|добавил|заговор|начал|так кончил)", re.I)

P = "The_Captains_Daughter"
SPK = {"N": "NARRATOR", "S": "SAVELICH", "M": "MASHA", "C": "CAPTAIN MIRONOV", "V": "VASILISA YEGOROVNA", "W": "SHVABRIN", "I": "IVAN IGNATYICH", "P": "PUGACHEV", "Z": "ZURIN",
       "K": "CATHERINE", "G": "THE GENERAL", "F": "ANDREI PETROVICH", "R": "AVDOTYA VASILYEVNA", "B": "BEAUPRE", "Y": "MAKSIMYCH", "H": "FATHER GERASIM", "D": "BELOBORODOV",
       "X": "KHLOPUSHA", "L": "PALASHKA", "A": "AKULINA PAMFILOVNA", "E": "ANNA VLASYEVNA", "Q": "YULAI", "U": "A MAN", "O": "A WOMAN"}
VOICES = {"NARRATOR": ("Iapetus", "an elderly Russian gentleman recalling his youth: plain, dry, honest, a little ironic, warm underneath; calm, unhurried, never theatrical"),
          "SAVELICH": ("Zubenelgenubi", "an old, faithful, grumbling peasant servant: tearful, fussy, stubborn, tender with his young master"),
          "MASHA": ("Leda", "a shy, gentle, modest girl of eighteen, quiet and sincere, braver than she looks"),
          "CAPTAIN MIRONOV": ("Achird", "a kindly, simple, slightly henpecked old army captain, good-humoured and brave"),
          "VASILISA YEGOROVNA": ("Gacrux", "a bustling, commanding, talkative old commandant's wife, warm and fearless, ruling her husband and the fortress"),
          "SHVABRIN": ("Puck", "a clever, sardonic, cynical young officer: smooth, mocking, with a venomous edge"),
          "IVAN IGNATYICH": ("Sadaltager", "a timid, dutiful, prudent old one-eyed lieutenant, slow and anxious"),
          "PUGACHEV": ("Alnilam", "a rough, powerful, wily Cossack rebel leader: hoarse, playful, menacing and magnanimous by turns"),
          "ZURIN": ("Orus", "a hearty, boisterous hussar captain: loud, laughing, a gambler with a good heart"),
          "CATHERINE": ("Vindemiatrix", "a stately, gracious, intelligent lady, gentle at first, majestic as the Empress"),
          "THE GENERAL": ("Umbriel", "an old general, kindly, slow and prudent, with a light German accent"),
          "ANDREI PETROVICH": ("Schedar", "a stern, upright, old-fashioned retired officer and landowner, harsh in anger"),
          "AVDOTYA VASILYEVNA": ("Sulafat", "a tender, anxious, loving provincial mother"),
          "BEAUPRE": ("Algenib", "a flighty French tutor with a strong French accent"),
          "MAKSIMYCH": ("Enceladus", "a plain, loyal Cossack sergeant"),
          "FATHER GERASIM": ("Rasalgethi", "a plain, tired, gentle village priest"),
          "BELOBORODOV": ("Charon", "a cruel, cunning old rebel with a bitter dry voice"),
          "KHLOPUSHA": ("Fenrir", "a fierce, hoarse, branded convict and rebel, violent and plain-spoken"),
          "PALASHKA": ("Callirrhoe", "a young, frightened, quick-spoken servant girl"),
          "AKULINA PAMFILOVNA": ("Laomedeia", "a talkative, frightened, good-hearted priest's wife"),
          "ANNA VLASYEVNA": ("Despina", "a fussy, kind, gossiping Petersburg lady"),
          "YULAI": ("Kore", "a Kalmyk interpreter of the fortress, quiet and careful"),
          "A MAN": ("Sadachbia", "a plain man of the people, a driver, soldier or Cossack"),
          "A WOMAN": ("Aoede", "a plain woman of the people")}
# Russian paragraphs the automatic cut cannot place: the strings at which a new piece starts (the speakers come from the English rows); filled in as build_inputs.py reports "ADD CUTS"
CUTS = {("II", 10): ["(Ямщик указал"],
        ("II", 22): ["— спросил ямщик", "— Где ты видишь", "— Ямщик казался", "— «А потому", "— отвечал дорожный", "— и я слышу", "Сметливость его"],
        ("VI", 11): ["— сказал комендант", "— Слышь ты", "(Урядник усмехнулся.)", "Однако делать нечего"],
        ("VIII", 27): ["— сказал он мне", "— Струсил ты", "(Тут он взял", "Ты крепко передо мною", "— продолжал он", "— но я помиловал"],
        ("XI", 33): ["— отвечал Хлопуша", "— и я грешен", "(тут он сжал", "и эта рука повинна"],
        ("XIV", 13): ["Тут он прервал", "«Что ты теперь"],
        ("IX", 3): ["«Слушай,", "— сказал он мне.", "— Ступай сей же", "— Потом обратился", "— Вот вам, детушки", "С ужасом услышал"],
        ("IX", 30): ["«Ваше благородие! Отец", "(к седлу", "Да еще,", "— примолвил", "— жалует он вам", "Савельич посмотрел", "«Растерял дорогою", "— «Что у меня", "— возразил урядник",
                     "— Бог с тобою", "— «Добро", "— «Очень благодарен", "— отвечал он, поворачивая", "— вечно за вас", "При сих словах"]}

def align(fixed, want):
    """Groups consecutive Russian pieces (kinds N/Q from ru_split) into the English rows (want: N/Q per row): every row gets one or more pieces; a piece may be read as the other kind
    (cost 1: Grinyov's own quoted words are narrator, attributions the cutter did not recognise). Returns the list of index groups with the fewest flips, or None."""
    from functools import lru_cache
    n, m = len(fixed), len(want)

    @lru_cache(None)
    def go(i, j):                       # pieces i.. still to place; row j is the current (already opened) one
        if i == n:
            return (0, ()) if j == m - 1 else None
        best = None
        k = fixed[i][0]
        # continue row j
        c = 0 if k == want[j] else 1
        r = go(i + 1, j)
        if r is not None:
            best = (r[0] + c, (j,) + r[1])
        # open row j+1
        if j + 1 < m:
            c = 0 if k == want[j + 1] else 1
            r = go(i + 1, j + 1)
            if r is not None and (best is None or r[0] + c < best[0]):
                best = (r[0] + c, (j + 1,) + r[1])
        return best
    c = 0 if n and fixed[0][0] == want[0] else 1
    r = go(1, 0) if n else None
    if r is None:
        return None
    assign = (0,) + r[1]
    groups = [[] for _ in range(m)]
    for i, j in enumerate(assign):
        groups[j].append(i)
    return groups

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
            pk = ru_split.cut(text)
            fixed = []
            for k, t in pk:                      # a piece without a letter goes to the previous one
                if fixed and not any(c.isalnum() for c in t):
                    fixed[-1] = (fixed[-1][0], fixed[-1][1] + t)
                else:
                    fixed.append((k, t))
            want = ["N" if s == "NARRATOR" else "Q" for s in spk]
            sol = align(fixed, want)
            if sol is None:
                print("ADD CUTS", key, "".join(want), [(k, t[:40]) for k, t in fixed]); pieces = None
            else:
                pieces = ["".join(fixed[i][1] for i in grp) for grp in sol]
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
