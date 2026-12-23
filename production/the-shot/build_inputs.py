#!/usr/bin/env python3
"""The Shot: from source_clean.json (the Russian) and tr/shot.txt (the English, one paragraph a line, speaker marks |S| etc., picture marks @name) writes
translation_en.json, scenes.json, the English and Russian voice scripts and (only when they are missing) the Gemini voice tables: hand-set tables are never overwritten.
Text without a mark belongs to the paragraph's base voice: the narrator (Lieutenant-Colonel I. L. P.), Silvio inside his own tale (part I, 15-30) and the Count inside his
(part II, 26-28). The Russian text is cut, never changed: CUTS names where the speaker changes."""
import json, os, re, sys
sys.dont_write_bytecode = True

P = "The_Shot"
SPK = {"N": "NARRATOR", "S": "SILVIO", "C": "COUNT", "W": "COUNTESS"}
BASE_S = {("I", n) for n in (15, 17, 19, 22, 24, 25, 26, 27, 28, 30)}
BASE_C = {("II", n) for n in (26, 27, 28)}
# Russian cuts: (speaker, text where the piece starts); None = start of the paragraph. A piece starts before an opening quotation mark that precedes the anchor.
CUTS = {
    ("I", 7): [("N", None), ("S", "Милостивый государь")],
    ("I", 12): [("N", None), ("S", "Господа,"), ("N", "— сказал им Сильвио"), ("S", "— обстоятельства"), ("N", "— продолжал он, обратившись"), ("S", "— жду непременно"), ("N", "С сим словом")],
    ("I", 13): [("N", None), ("S", "Мне нужно с вами"), ("N", "— сказал он тихо")],
    ("I", 15): [("S", None), ("N", "— сказал он мне"), ("S", "— перед разлукой")],
    ("I", 17): [("S", None), ("N", "— продолжал он"), ("S", "— что я не требовал")],
    ("I", 22): [("S", None), ("N", "— отвечал Сильвио"), ("S", "— и вот памятник")],
    ("I", 24): [("S", None), ("N", "— продолжал Сильвио"), ("S", "— что я служил")],
    ("I", 26): [("S", None), ("C", "Вы ничуть не мешаете"), ("S", "— возразил он"), ("C", "— извольте себе стрелять")],
    ("I", 30): [("S", None), ("N", "— сказал Сильвио"), ("S", "— кто эта известная")],
    ("II", 6): [("C", None), ("N", "— отвечал он"), ("C", "— выстрел очень"), ("N", "— продолжал он.")],
    ("II", 8): [("W", None), ("N", "— сказала графиня"), ("W", "— а ты, мой друг")],
    ("II", 9): [("C", None), ("N", "— отвечал граф"), ("C", "— мы попробуем")],
    ("II", 12): [("C", None), ("N", "— спросил меня граф")],
    ("II", 14): [("C", None), ("N", "— сказал граф"), ("C", "— а как его звали")],
    ("II", 16): [("C", None), ("N", "— вскричал граф"), ("C", "— вы знали Сильвио")],
    ("II", 18): [("C", None)], ("II", 20): [("C", None)],
    ("II", 22): [("C", None), ("N", "— отвечал граф"), ("C", "— а простреленная")],
    ("II", 23): [("W", None), ("N", "— сказала графиня"), ("W", "— ради бога")],
    ("II", 24): [("C", None), ("N", "— возразил граф"), ("C", "— я всё расскажу")],
    ("II", 27): [("C", None), ("S", "Ты не узнал меня"), ("C", "— сказал он дрожащим"), ("S", "Так точно,"), ("C", "— продолжал он"), ("S", "— выстрел за мною"),
                 ("C", "Пистолет у него"), ("S", "Жалею,"), ("C", "— сказал он, —"), ("S", "— что пистолет заряжен"), ("C", "Голова моя шла кругом"),
                 ("S", "Ты, граф, дьявольски"), ("C", ", — сказал он с усмешкою"), ("N", "(Граф указывал")],
    ("II", 28): [("C", None), ("N", "— продолжал граф"), ("C", "— и, слава богу"), ("W", "Скажите, правду"), ("C", "— сказала она, обращаясь"), ("W", "— правда ли, что вы"),
                 ("S", "Он всегда шутит"), ("C", "— отвечал ей Сильвио"), ("S", "— однажды дал"), ("C", "С этим словом"), ("S", "Не буду,"), ("C", "— отвечал Сильвио,"),
                 ("S", "— я доволен"), ("C", "Тут он было вышел")],
}
VOICES = {"NARRATOR": "Charon", "SILVIO": "Algenib", "COUNT": "Orus", "COUNTESS": "Leda"}

source = json.load(open("source_clean.json", encoding="utf-8"))
EPI = {("I", n) for n in (1, 2, 3, 4)}       # the epigraph lines carry "§ " in source_clean.json (PDF layout); the voice scripts drop it
for x in source:
    x["paragraphs"] = [p[2:] if p.startswith("§ ") else p for p in x["paragraphs"]]
T, rows, scenes, part, art, n = {}, [], [], None, None, 0
for line in open("tr/shot.txt", encoding="utf-8").read().split("\n"):
    if not line.strip():
        continue
    if line.startswith("== "):
        part = line[3:].strip(); T[part] = []; n = 0; continue
    if line.startswith("@"):
        art = line[1:].strip(); continue
    n += 1
    key = (part, n)
    b = "S" if key in BASE_S else "C" if key in BASE_C else "N"
    bits = re.split(r"\s*\|([A-Z])\|\s*", line.strip())
    segs = ([(b, bits[0])] if bits[0].strip() else []) + list(zip(bits[1::2], bits[2::2]))
    T[part].append(" ".join(t.strip() for _, t in segs))
    merged = []
    for s, t in segs:
        if merged and merged[-1][0] == s:
            merged[-1][1] += " " + t.strip()
        else:
            merged.append([s, t.strip()])
    for s, t in merged:
        rows.append({"id": len(rows) + 1, "part": part, "paragraph": n, "speaker": SPK[s], "text": t})
        if art:
            scenes.append({"id": rows[-1]["id"], "art": art}); art = None

assert list(T) == [x["part"] for x in source], list(T)
for x in source:
    assert len(T[x["part"]]) == len(x["paragraphs"]), (x["part"], len(x["paragraphs"]), len(T[x["part"]]))
    for k, (ru, en) in enumerate(zip(x["paragraphs"], T[x["part"]]), 1):
        a, b = len(ru.split()), len(en.split())
        if a > 8 and not 0.95 <= b / a <= 1.9:
            print("CHECK length", x["part"], k, a, b, ru[:50], "|", en[:50])

# ---- the Russian rows: the source paragraph cut where the speaker changes
rurows = []
for x in source:
    for k, text in enumerate(x["paragraphs"], 1):
        key = (x["part"], k)
        base = "SILVIO" if key in BASE_S else "COUNT" if key in BASE_C else "NARRATOR"
        cuts = CUTS.get(key)
        if not cuts or (len(cuts) == 1 and cuts[0][1] is None):
            pieces = [(SPK[cuts[0][0]] if cuts else base, text)]
        else:
            pos, at = [], 0
            for i, (c, anchor) in enumerate(cuts):
                if anchor is None:
                    pos.append(0); continue
                j = text.find(anchor, at + 1 if i else 0)
                assert j >= 0, (key, anchor)
                while j > 0 and text[j - 1] in "„«":
                    j -= 1
                pos.append(j); at = j
            assert pos == sorted(pos) and pos[0] == 0, (key, pos)
            pieces = [(SPK[c], text[a:b]) for (c, _), a, b in zip(cuts, pos, pos[1:] + [len(text)])]
        merged = []
        for s, t in pieces:
            if merged and merged[-1][0] == s:
                merged[-1][1] += t
            else:
                merged.append([s, t])
        for s, t in merged:
            rurows.append({"id": len(rurows) + 1, "part": x["part"], "paragraph": k, "speaker": s, "text": t.strip()})
        assert "".join("".join(r["text"].split()) for r in rurows if (r["part"], r["paragraph"]) == key) == "".join(text.split()), key


def seq(rr):
    out = {}
    for r in rr:
        out.setdefault((r["part"], r["paragraph"]), []).append(r["speaker"])
    return out


a, b = seq(rows), seq(rurows)
bad = [(k, a[k], b.get(k)) for k in a if a[k] != b.get(k)]
for x in bad:
    print("MISMATCH", x)
assert not bad
assert all(any(c.isalnum() for c in r["text"]) for r in rows + rurows)


def dump(o, f):
    json.dump(o, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


dump({k: [("§ " + p if (k, i) in EPI else p) for i, p in enumerate(v, 1)] for k, v in T.items()}, "translation_en.json")
dump(scenes, "scenes.json")
dump(rows, f"{P}_voice_script.json")
dump(rurows, f"{P}_voice_script_ru.json")
with open(f"{P}_voice_script.md", "w", encoding="utf-8") as f:
    cur = None
    for r in rows:
        if r["part"] != cur:
            cur = r["part"]; f.write(f"\n## {cur}\n\n")
        f.write(f"**{r['speaker']}**: {r['text']}\n\n")

assert {r["speaker"] for r in rows} == set(VOICES) == {r["speaker"] for r in rurows}
for fn in ("voices_gemini_en.json", "voices_gemini.json"):
    if not os.path.exists(fn):                       # hand-set voice tables are never overwritten
        dump({k: {"voice": v, "style": ""} for k, v in VOICES.items()}, fn)
    else:
        assert set(json.load(open(fn))) == set(VOICES), fn

W = r"[^\W\d_]+(?:[-’'][^\W\d_]+)*"
we = sum(len(re.findall(W, p)) for k in T for p in T[k])
wr = sum(len(re.findall(W, p)) for x in source for p in x["paragraphs"])
print("RU words", wr, "| EN words", we, "| about", round(we / 150), "min | paragraphs", sum(map(len, T.values())), "| rows", len(rows), len(rurows), "| scenes", len(scenes), "| pictures", len({s["art"] for s in scenes}))
cum, cw = {}, 0
for r in rows:
    cum[r["id"]] = cw; cw += len(r["text"].split())
marks = [cum[s["id"]] for s in scenes] + [cw]
print("scene minutes:", [(s["art"], round((b - a) / 150, 1)) for s, a, b in zip(scenes, marks, marks[1:])])
from collections import Counter
print(Counter(r["speaker"] for r in rows), Counter(r["speaker"] for r in rurows))
