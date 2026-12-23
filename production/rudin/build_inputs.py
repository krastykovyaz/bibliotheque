#!/usr/bin/env python3
"""Rudin: from source_clean.json (the Russian) and tr/0*.txt (the English: one paragraph a line, in the order of the Russian; "== I" opens a chapter (XIII = the Epilogue),
"|X|" switches the speaker, text before the first mark is the narrator's) and scenes_plan.json (make_art.py) writes translation_en.json, scenes.json, the English and the
Russian voice scripts and (only when missing or incomplete) the Gemini voice tables, plus glossary_all.txt (the tr/gloss_*.txt files joined).
The Russian text is only cut into rows, never changed. Hand-set voices in voices_gemini*.json are never overwritten: a speaker already there keeps its entry."""
import glob, json, os, re, sys
sys.path.insert(0, "../pipeline")
sys.dont_write_bytecode = True
import ru_split

P = "Rudin"
SPK = {"N": "NARRATOR", "R": "RUDIN", "D": "DARYA MIKHAILOVNA", "T": "NATALYA", "L": "LEZHNEV", "P": "PANDALEVSKY", "G": "PIGASOV", "B": "BASISTOV", "V": "VOLYNTSEV",
       "A": "ALEXANDRA PAVLOVNA", "M": "MLLE BONCOURT", "U": "MUFFEL", "S": "A MAN", "F": "A WOMAN"}
VOICES = {"NARRATOR": ("Sulafat", "a warm, unhurried storyteller of a nineteenth-century novel"),
          "RUDIN": ("Orus", "a tall, eloquent, magnetic man: rich, warm, inspired; weary and gentle in the last scenes"),
          "DARYA MIKHAILOVNA": ("Vindemiatrix", "a stately, self-assured society lady, gracious and imperious"),
          "NATALYA": ("Leda", "a quiet, serious, earnest young girl of seventeen, with a trembling depth"),
          "LEZHNEV": ("Achird", "a plain-spoken, good-humoured, shrewd landowner, a little ironic"),
          "PANDALEVSKY": ("Puck", "a smooth, fawning, light-voiced courtier, over-polite"),
          "PIGASOV": ("Zubenelgenubi", "a bitter, grumbling, hoarse old cynic, sneering and servile at once"),
          "BASISTOV": ("Sadaltager", "an ardent, shy, enthusiastic young tutor"),
          "VOLYNTSEV": ("Alnilam", "a blunt, honest, reserved landowner, slow and gloomy when moved"),
          "ALEXANDRA PAVLOVNA": ("Callirrhoe", "a gentle, cheerful, kind young widow, later a happy wife"),
          "MLLE BONCOURT": ("Gacrux", "an old French governess, prim and fussy, with a French accent"),
          "MUFFEL": ("Algenib", "a polite, stiff German baron"),
          "A MAN": ("Charon", "a plain man of the people or a servant"),
          "A WOMAN": ("Laomedeia", "a plain woman of the people or a servant")}
# Russian paragraphs the automatic cut cannot place: the strings at which a new piece starts (the speakers come from the English rows)
CUTS = {("I", 78): ["— отвечал он", "— оне непременно", "(Пандалевский", "— оне ждут"],
        ("II", 14): ["— повторил Пигасов", "— Все барышни", "(и Пигасов пребезобразно", "и потом уж крикнет", "(и тут Пигасов", "удалось-таки добиться"],
        ("II", 56): ["Дарья Михайловна слегка"],
        ("II", 60): ["— подхватил Пигасов", "— в самой Хохландии", "(Он обрадовался", "— Вот мы толковали", "— продолжал он", "— если б у меня"],
        ("III", 72): ["— заметила Дарья", "— «C’est", "— подумала она", "— Надо его", "Эти последние слова"],
        ("III", 140): ["— так кончил он", "— Царь сидит"],
        ("IV", 77): ["— вмешался Рудин", "— кажется, преувеличивает"],
        ("V", 1): ["«Qu’avez-vous?»", "— спросит ее", "«Наташа у меня", "— говаривала она", "— не в меня", "Дарья Михайловна ошибалась"],
        ("V", 24): ["— продолжал он", "— Вот так", "(и он с улыбкой", "мы будем приятели"],
        ("V", 34): ["— прибавил он", "— это вздор", "(Наталья решительно", "Ваше одно слово"],
        ("V", 59): ["(она указала на Лежнева)", "в том, что Рудин"],
        ("V", 76): ["— начала Александра Павловна", "— вы, я вижу, злой человек"],
        ("VI", 2): ["— говаривал он", "— выражается он"],
        ("VI", 41): ["— медленно возразила Наталья", "— заметила", "Точно то же случается"],
        ("VI", 103): ["— возразил Лежнев", "— Ну-с, попав в кружок"],
        ("VII", 24): ["— продолжал он", "— может быть до некоторой"],
        ("VII", 26): ["(при этом слове", "… любовь — не для меня"],
        ("VIII", 50): ["— проговорил он печально", "— прощайте; я обманулся", "(Волынцев", "… Извините"],
        ("VIII", 77): ["— шептал он сквозь зубы", "— съездить к этому помещику"],
        ("IX", 6): ["— твердила Маша", "— Уж и тому дивиться", "— прибавила она", "— только напрасно"],
        ("XI", 36): ["— писал он ей", "— я решился уехать. Мне"],
        ("XII", 56): ["— Басистов ничего не ответил", "Итак, развиваясь постоянно"],
        ("XII", 60): ["— начал Лежнев", "— послушайте: вы знаете", "(Лежнев разлил", "вот что я вам"],
        ("XIII", 42): ["— начал опять", "— во мне сидит"],
        ("XIII", 48): ["— начал он", "— Сошелся я"],
        ("XIII", 105): ["— начал он", "— я теперь могу"]}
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
                    print("ADD CUTS", key, want, [(k, t[:40]) for k, t in fixed]); pieces = None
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
