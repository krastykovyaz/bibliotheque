#!/usr/bin/env python3
"""Sukhodol: from source_clean.json (the Russian) and tr/*.txt (the English: one paragraph a line, in the order of the Russian; "== I" opens a part,
"@name" before a line starts a picture there, "|X|" switches the speaker, text before the first mark is the narrator's;)
writes translation_en.json, scenes.json, the English and the Russian voice scripts and (only when missing or incomplete) the Gemini voice tables.
The Russian text is only cut into rows, never changed. Hand-set voices in voices_gemini*.json are never overwritten: a speaker already there keeps its entry."""
import glob, json, os, re, sys
sys.path.insert(0, "../pipeline")
sys.dont_write_bytecode = True
import ru_split

P = "Sukhodol"
SPK = {"N": "NARRATOR", "T": "NATALYA", "S": "SISTER", "O": "TONYA", "A": "ARKADY", "K": "PYOTR KIRILLYCH", "G": "GERVASKA", "P": "PYOTR PETROVICH", "V": "VOITKEVICH",
       "Q": "DEMYAN", "F": "LOUIS", "Y": "YEVSEY", "L": "KLAVDIYA", "Z": "SOLOSHKA", "H": "SHARYI", "M": "MARINA", "B": "OLD WOMEN", "W": "DWARF", "X": "GOAT",
       "C": "SERFS", "E": "FEDOSYA", "I": "KLIM", "D": "DRONYA", "J": "TIMOSHA", "U": "YUSHKA"}
VOICES = {"NARRATOR": "Charon", "NATALYA": "Gacrux", "SISTER": "Leda", "TONYA": "Callirrhoe", "ARKADY": "Achird", "PYOTR KIRILLYCH": "Algenib", "GERVASKA": "Alnilam",
          "PYOTR PETROVICH": "Orus", "VOITKEVICH": "Zubenelgenubi", "DEMYAN": "Sadaltager", "LOUIS": "Puck", "YEVSEY": "Iapetus", "KLAVDIYA": "Laomedeia", "SOLOSHKA": "Kore",
          "SHARYI": "Fenrir", "MARINA": "Sulafat", "OLD WOMEN": "Despina", "DWARF": "Umbriel", "GOAT": "Algieba", "SERFS": "Rasalgethi", "FEDOSYA": "Vindemiatrix",
          "KLIM": "Enceladus", "DRONYA": "Schedar", "TIMOSHA": "Zephyr", "YUSHKA": "Sadachbia"}
# Russian paragraphs the automatic cut cannot place: the strings at which a new piece starts (the speakers come from the English rows)
CUTS = {("III", 38): ["И Наталья тупо"], ("IV", 4): ["— бормотал он", "— Надежнее"],
        ("IV", 12): ["«Что ж, — говорит", "— «Буду»", "— «Ан нет»", "— «Как так?»", "— «А так...»", "И надумал", "«Перва, говорит", "Ну, а барчук-то"],
        ("IV", 14): ["— говорила Наталья", "— в доме только почивают", "«Ну, давай", "А Герваська посмотрит", "«Поцелуйте", "Побелеют весь", "«Встать, негодяй", "Встанет, вытянется",
                     "«Проси прощенья", "— «Виноват", "А барчук задвохнутся", "«То-то"],
        ("V", 22): ["— оживленно бормотал", "Ну, да авось", "— говорил он, уже разумея", "— Разинул хайло", "«Ты у меня смотри", "А-ах!", "«Смотри!»", "— А чего мне смотреть"],
        ("VI", 6): ["«Тонечка больна", "— что могли думать", "«Ты мертвецу", "Но Тонечка бешено", "«Отвяжитесь", "— и дело кончалось"],
        ("VI", 45): ["— досадливо сказал"], ("IV", 10): ["— рассказывала Наталья", "— Я-то еще", "«Лакеи! Лакеи", "А Герваська подымет", "«А хочешь", "«Да ты кому", "«Домовому", "Ну вот, Петр"],
        ("VII", 47): ["Як зiйшла", "как сама Божья Матерь"], ("VII", 37): ["«Ну, полги", "Но так как лгать"], ("VII", 49): ["— тоскливо-протяжно", "Нема мого"],
        ("VII", 57): ["«Дедушка!", "— крикнула она в тревоге", "— Ай пожар?»", "«До шпенту", "— тоже криком", "— Туча идет", "— А другой сон", "«Я твой жених!»", "— крикнул он человечьим"],
        ("VIII", 19): ["— восклицал он", "— Ты иди, тоска", "— бормотал он", "— на море, на окияне, на острове"], ("VIII", 36): ["«явление природы»", "Теперь она тоже"],
        ("IX", 1): ["«Я, брат, мужик"], ("IX", 6): ["— отзывался Юшка", "— Набалован, брат"], ("IX", 21): ["— забормотал он", "— барина лошадь убила"]}
source = json.load(open("source_clean.json", encoding="utf-8"))
KEYS = [x["part"] for x in source]

T, rows, scenes, part, art = {}, [], [], None, None
for f in sorted(glob.glob("tr/*.txt")):
    for line in open(f, encoding="utf-8").read().split("\n"):
        if not line.strip():
            continue
        if line.startswith("== "):
            part = line[3:].strip(); T[part] = []; continue
        if line.startswith("@"):
            art = line[1:].strip(); continue
        if line.startswith("§ "):
            T[part].append(line); segs = [("N", line[2:])]
        else:
            bits = re.split(r"\|(\w)\|", line)
            segs = ([("N", bits[0])] if bits[0].strip() else []) + [(bits[i], bits[i + 1]) for i in range(1, len(bits) - 1, 2)]
            T[part].append(" ".join(t.strip() for _, t in segs))
        merged = []
        for c, t in segs:
            if merged and merged[-1][0] == c:
                merged[-1][1] += " " + t.strip()
            else:
                merged.append([c, t.strip()])
        for c, t in merged:
            rows.append({"id": len(rows) + 1, "part": part, "paragraph": len(T[part]), "speaker": SPK[c], "text": t})
            if art:
                scenes.append({"id": rows[-1]["id"], "art": art}); art = None
assert list(T) == KEYS, list(T)
for x in source:
    assert len(T[x["part"]]) == len(x["paragraphs"]), (x["part"], len(x["paragraphs"]), len(T[x["part"]]))
    for n, (ru, en) in enumerate(zip(x["paragraphs"], T[x["part"]]), 1):
        assert ru.startswith("§ ") == en.startswith("§ "), (x["part"], n)
        a, b = len(ru.split()), len(en.split())
        if a > 8 and not 0.85 <= b / a <= 1.6:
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
        if text.startswith("§ "):
            pieces = [text[2:]]
        elif set(spk) == {"NARRATOR"}:
            pieces = [text]; spk = ["NARRATOR"]
        elif len(spk) == 1:
            pieces = [text]
        elif key in CUTS:
            at = [0] + [text.index(w) for w in CUTS[key]]
            assert all(text.count(w) == 1 for w in CUTS[key]), key
            pieces = [text[a:b] for a, b in zip(at, at[1:] + [len(text)])]
        else:
            raw = [t for _, t in ru_split.cut(text)]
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
                    print("ADD CUTS", key, want, [t[:40] for _, t in fixed]); continue
                pieces = [t for _, t in m]
        assert len(pieces) == len(spk), (key, spk, [p[:30] for p in pieces])
        assert norm("".join(pieces)) == norm(text[2:] if text.startswith("§ ") else text), key
        for s, p in zip(spk, pieces):
            body = p.lstrip("— ").strip()
            attr = body[:1].islower() and bool(ru_split.ATTR.search(" ".join(body.split()[:6])))
            if len(spk) > 1 and s != "NARRATOR" and attr:
                warn.append((key, s, p[:60]))
            ru.append({"id": len(ru) + 1, "part": x["part"], "paragraph": n, "speaker": s, "text": p.strip()})
for w in warn:
    print("CHECK cut", w)
assert len(ru) == len(rows)
assert [(r["part"], r["paragraph"], r["speaker"]) for r in ru] == [(r["part"], r["paragraph"], r["speaker"]) for r in rows]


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
    new = {k: {"voice": VOICES[k], "style": ""} for k in VOICES if k in used and k not in have}
    if new or not have:
        dump({**have, **new}, fn)
        print(fn, "written" if not have else f"added {list(new)}")
    else:
        print(fn, "kept as it is")

W = r"[^\W\d_]+(?:[-’'][^\W\d_]+)*"
words = lambda s: len(re.findall(W, s))
we = {k: sum(words(p) for p in T[k]) for k in KEYS}
wr = {x["part"]: sum(words(p) for p in x["paragraphs"]) for x in source}
print("RU words", sum(wr.values()), "| EN words", sum(we.values()), "| about", round(sum(we.values()) / 150), "min at 150 wpm | paragraphs", sum(map(len, T.values())),
      "| rows", len(rows), len(ru), "| scenes", len(scenes), "| pictures", len({s["art"] for s in scenes}))
cum = 0
for k in KEYS:
    cum += we[k]
    print(f"  {k:>5}  RU {wr[k]:5}  EN {we[k]:5}  {we[k] / 150:5.1f} min   cumulative {cum / 150:6.1f} min")
cw, cumw = 0, {}
for r in rows:
    cumw[r["id"]] = cw; cw += words(r["text"])
marks = [cumw[s["id"]] for s in scenes] + [cw]
mins = [(s["art"], round((b - a) / 150, 1)) for s, a, b in zip(scenes, marks, marks[1:])]
print("scene minutes:", mins)
print("longest scene:", max(m for _, m in mins), "min; shortest:", min(m for _, m in mins))
