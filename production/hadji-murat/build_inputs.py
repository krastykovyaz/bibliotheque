#!/usr/bin/env python3
"""Hadji Murat: from source_clean.json (the Russian), tr/0*.txt (the English: one paragraph a line, in the order of the Russian; "== I" opens a chapter, "== 0" is the unnumbered
introduction, "|X|" switches the speaker, text before the first mark is the narrator's; the codes are in tr/speakers.txt (global) and tr/speakers_<NN>.txt (one table per file)) and
scenes_plan.json (make_art.py) writes translation_en.json, scenes.json, the English and the Russian voice scripts (Hadji_Murat_voice_script.json / _ru.json) and, only when missing or
incomplete, the Gemini voice tables voices_gemini_en.json / voices_gemini.json, plus glossary_all.txt (the tr/gloss_*.txt files joined).
The Russian text is only cut into rows, never changed. Hand-set voices in voices_gemini*.json are never overwritten: a speaker already there keeps its entry."""
import glob, json, os, re, sys
sys.path.insert(0, "../pipeline")
sys.dont_write_bytecode = True
import ru_split

P = "Hadji_Murat"
OVERRIDE = {"06": {"K": "IVAN MATVEEVICH"}, "07": {"K": "IVAN MATVEEVICH"}}     # in these blocks the translators used K (Kamenev) for the major Ivan Matveevich
VOICES = {
    "NARRATOR": ("Sulafat", "a warm, steady, unhurried storyteller of a nineteenth-century Russian classic, plain and exact"),
    "HADJI MURAT": ("Orus", "a lean, proud, quiet mountain chieftain, calm and dignified, cautious, with a hidden fire; simple direct sentences"),
    "SHAMIL": ("Fenrir", "a stern, cold, commanding imam, slow and absolute"),
    "SADO": ("Schedar", "a plain, hospitable Chechen host, steady and friendly"),
    "ELDAR": ("Sadachbia", "a young, devoted, eager murid, quick and loyal"),
    "BATA": ("Umbriel", "a quiet, stocky, practical murid, few words"),
    "KHANEFI": ("Algenib", "a heavy, rough, hearty Avar murid, deep voice, loud laugh"),
    "GAMZALO": ("Zubenelgenubi", "a lean, sly, cheerful Avar murid with a dry voice"),
    "KHAN-MAGOMA": ("Puck", "a light, merry, boyish murid, quick and friendly"),
    "VORONTSOV": ("Algieba", "an old, courteous, silky Russian grandee, polished and cool, with an English-bred manner"),
    "MARYA VASILYEVNA": ("Vindemiatrix", "a lively, gracious, high-born princess, warm and quick"),
    "LORIS-MELIKOV": ("Charon", "an Armenian officer of the staff, attentive, level, courteous"),
    "ARGUTINSKY": ("Enceladus", "a Russian prince and colonel, brisk and plain"),
    "BUTLER": ("Sadaltager", "a young Russian officer, earnest, impressionable, warm"),
    "POLTORATSKY": ("Achird", "a young, handsome, easy-going guards officer, cheerful and careless"),
    "KAMENEV": ("Rasalgethi", "a thickset, hearty, gruff Russian regimental commander"),
    "IVAN MATVEEVICH": ("Schedar", "an elderly, plain, good-natured Russian major, a little slow"),
    "MARYA DMITRIEVNA": ("Callirrhoe", "a plump, kindly, simple officer's wife, bright and motherly"),
    "AVDEEV": ("Alnilam", "a simple, strong, tired soldier, plain peasant speech"),
    "PANOV": ("Iapetus", "a shrewd, steady soldier, plain speech"),
    "CHERNYSHEV": ("Orus", "a smooth, servile, ambitious war minister, flattering and bright"),
    "NICHOLAS I": ("Alnilam", "a heavy, cold, self-important Emperor, slow, commanding, humourless"),
    "A SOLDIER": ("Iapetus", "a plain Russian soldier"),
    "AN OFFICER": ("Achird", "a Russian officer, crisp"),
    "A MAN": ("Charon", "a plain man of the people"),
    "A WOMAN": ("Laomedeia", "a plain woman of the people"),
    "NIKITIN": ("Umbriel", "a plain Russian soldier"),
    "BONDARENKO": ("Algenib", "a plain Cossack soldier"),
    "THE OLD MAN": ("Iapetus", "an old man, slow and kind"),
    "THE ADJUTANT": ("Puck", "a quick young adjutant, polite"),
    "VAVILO": ("Charon", "a plain soldier"),
    "TIKHONOV": ("Algenib", "a plain soldier"),
    "MELLER-ZAKOMELSKY": ("Enceladus", "a Russian general, businesslike"),
    "THE INTERPRETER": ("Sadachbia", "a quick, plain interpreter"),
    "THE DOCTOR": ("Fenrir", "a calm army doctor"),
    "AKIM": ("Charon", "a plain peasant"),
    "THE OLD WOMAN": ("Gacrux", "an old peasant woman, sharp and sad"),
    "THE DAUGHTER-IN-LAW": ("Aoede", "a young peasant woman"),
    "AKSINYA": ("Kore", "a young peasant soldier's wife, sad and light"),
    "THE PRINCESS": ("Despina", "a Georgian princess, elegant"),
    "MANANA ORBELIANI": ("Autonoe", "a Georgian beauty, languid and clever"),
    "A GENERAL": ("Rasalgethi", "an old general, grand and brisk"),
    "A GEORGIAN PRINCE": ("Zubenelgenubi", "a Georgian prince, courteous"),
    "COUNTESS CHOISEUL": ("Pulcherrima", "a French-speaking society lady, airy"),
    "KLYUGENAU": ("Algieba", "a general, stiff and formal"),
    "LIEVEN": ("Schedar", "a Russian-German baron-diplomat, smooth"),
    "THE ENVOY": ("Puck", "a smooth diplomat"),
    "PETROV": ("Charon", "a plain man"),
    "YUSUF": ("Zephyr", "a boy, young and serious"),
    "DZHEMAL-EDDIN": ("Fenrir", "a learned, grave old sheikh"),
    "PETROKOVSKY": ("Algenib", "a plain officer"),
    "KOZLOVSKY": ("Iapetus", "a Russian general, plain"),
    "KIRILLOV": ("Charon", "a plain soldier"),
    "THE BAILIFF": ("Umbriel", "a Russian police officer, wary"),
    "GAMZAT": ("Fenrir", "a fanatical imam, fierce voice"),
    "PATIMAT": ("Erinome", "an old mountain mother, proud and strong"),
    "THE COMMANDANT": ("Rasalgethi", "a gruff fortress commandant"),
    "NAZAROV": ("Alnilam", "a steady Cossack sergeant"),
    "IGNATOV": ("Algenib", "a plain soldier"),
    "FERAPONTOV": ("Umbriel", "a plain soldier"),
    "HADJI AGA": ("Enceladus", "a rival Avar notable, hard"),
    "KURBAN": ("Sadaltager", "a plain soldier or villager"),
}
# Russian paragraphs the automatic cut cannot place: the strings at which a new piece starts (the speakers come from the English rows)
CUTS = {
    ("II", 4): ["— сердито проворчал", "— либо забыл"],
    ("II", 41): ["И Авдеев стал рассказывать"],
    ("II", 56): ["— сказал Панов. ", "— Что ж, веди", "— обратился он к", "— а сдашь", "— сказал Панов, ", "— осторожней"],
    ("III", 35): ["Полторацкий хотел ударить"],
    ("IV", 4): ["— сказал Садо", "— Женщина с крыши", "— сказал он,", "— и рассказала мужу"],
    ("IV", 10): ["— сказал он, обращаясь"],
    ("V", 9): ["— сказал он. ", "— Куда?", "Авдеев не отвечал"],
    ("VII", 2): ["— рассказывал один"],
    ("IX", 18): ["«этот Хаджи-Мурат", "— он как будто", "— тут бы все"],
    ("IX", 42): ["(это теперь значило", "не выдержать", "— сказал другой"],
    ("XI", 20): ["— сказал Хаджи-Мурат и", "— Когда Гамзат"],
    ("XIII", 6): ["Они помолчали"],
    ("XIII", 24): ["— прочитал", "— Ты пишешь"],
    ("XV", 28): ["— и Николай", "«Копервейн", "— повторял он", "— Скверно, скверно", "Он не думал", "«Да, что бы была без меня Россия", "— сказал он себе", "— Да, что бы была без меня не", "И он вспомнил про шурина"],
    ("XVI", 14): ["— говорил майор", "— Не так-с", "— скомандовал он"],
    ("XIX", 33): ["Шамиль замолчал"],
    ("XX", 23): ["— сказал он переводчику", "— угостила собака", "— Он улыбнулся", "— Всякому народу"],
    ("XXI", 11): ["— сказал он. ", "— Но считайте", "— здесь голос его задрожал", "— я, как, обязан", "— И морщинистое", "— От всего сердца"],
    ("XXII", 21): ["«Лети", "Сокол не хотел"],
    ("XXV", 3): ["— ответил Назаров"],
}
source = json.load(open("source_clean.json", encoding="utf-8"))
KEYS = [x["part"] for x in source]


def spk_table(f):
    d = {}
    if os.path.exists(f):
        for l in open(f, encoding="utf-8").read().split("\n"):
            if "|" in l and not l.startswith("#"):
                c, n = [x.strip() for x in l.split("|")[:2]]
                d[c] = n
    return d


GLOBAL = spk_table("tr/speakers.txt")
plan = {(s["part"], s["paragraph"]): s["art"] for s in json.load(open("scenes_plan.json"))}
T, rows, scenes, part = {}, [], [], None
for f in sorted(glob.glob("tr/0*_*.txt")):
    nn = os.path.basename(f)[:2]
    SPK = {**GLOBAL, **spk_table(f"tr/speakers_{nn}.txt"), **OVERRIDE.get(nn, {})}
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
ru, warn, missing = [], [], []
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
                    print("ADD CUTS", key, want, [(k, t[:40]) for k, t in fixed]); missing.append(key); pieces = None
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
if missing or len(ru) != len(rows) or [(r["part"], r["paragraph"], r["speaker"]) for r in ru] != [(r["part"], r["paragraph"], r["speaker"]) for r in rows]:
    print("RUSSIAN ROWS DO NOT YET MATCH THE ENGLISH ROWS:", len(ru), len(rows), "missing cuts:", len(missing)); sys.exit(1)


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
