#!/usr/bin/env python3
"""Lazarus: from source_clean.json (the Russian) and tr/*.txt (the English, one paragraph a line, speaker marks |E| etc., picture marks @name,
"§ " lines are printed but not read) writes translation_en.json, scenes.json, the English and Russian voice scripts and the Gemini voices."""
import glob, json, re

P = "Lazarus"
SPK = {"N": "NARRATOR", "L": "LAZARUS", "Q": "QUESTIONER", "G": "GUEST", "T": "TOWNSMAN", "A": "AURELIUS", "F": "FRIEND", "V": "SLAVE",
       "D": "DRUNKARD", "Y": "YOUTH", "S": "SAGE", "E": "AUGUSTUS"}

# Russian paragraphs read by more than one voice, or by a character without an opening dash: the exact beginning of every piece.
# The speakers are those of the English paragraph, in the same order; the Russian text is only cut, never changed.
CUTS = {
    ("II", 4): ["— Ты не хочешь", "— удивился", "— Разве"],
    ("II", 6): ["— Ты не хочешь?", "— повторил"],
    ("II", 8): ["— Так ты", "— в третий раз"],
    ("II", 10): ["— Как они", "— сказал кто-то"],
    ("III", 11): ["— Вот еще идет", "— и с сожалением"],
    ("IV", 1): ["В это время", "«Еще лунного", "— говорил он", "— еще солнечным", "И когда в лунные"],
    ("IV", 11): ["— Да, ты некрасив", "— говорил спокойно", "— ты даже страшен"],
    ("IV", 13): ["— У меня", "— сказал он"],
    ("IV", 14): ["— Я немного", "— ответил римлянин", "— Мы зажжем"],
    ("IV", 21): ["— Теперь я твой", "— говорил он", "— Гостеприимство"],
    ("IV", 26): ["— Пойдем", "— сказал Елеазар", "— Ты мой гость"],
    ("IV", 32): ["— Вот что", "— сказал он"],
    ("IV", 34): ["— Зачем эта", "— нерешительно"],
    ("IV", 35): ["— Не знаю", "— ответил"],
    ("V", 7): ["— Пей", "— кричал он", "— Вот посмеется"],
    ("VI", 3): ["— Не поднимай", "— приказал он", "— Слыхал я", "— добавил он"],
    ("VI", 19): ["— Послушай меня", "— сказал император", "— мое царство"],
    ("VI", 25): ["— Мне больно", "— сказал божественный", "— Но смотри"],
    ("VI", 27): ["— Смотри", "— приказал Август"],
    ("VI", 29): ["— Остановись", "— приказал император"],
    ("VI", 30): ["— Убил ты меня", "— сказал он"],
    ("VI", 33): ["— Нет, не убил", "— сказал он твердо", "— но я убью"],
}

source = json.load(open("source_clean.json", encoding="utf-8"))
T, rows, rurows, scenes, part, art = {}, [], [], [], None, None
ru = {x["part"]: x["paragraphs"] for x in source}
for line in "\n".join(open(f, encoding="utf-8").read() for f in sorted(glob.glob("tr/*.txt"))).split("\n"):
    line = line.strip()
    if not line:
        continue
    if line.startswith("== "):
        part = line[3:].strip(); T[part] = []; continue
    if line.startswith("@"):
        art = line[1:].strip(); continue
    bits = re.split(r"\|([A-Z])\|", line)
    segs = ([("N", bits[0])] if bits[0].strip() else []) + list(zip(bits[1::2], bits[2::2]))
    text = " ".join(t.strip() for _, t in segs)
    T[part].append(text)
    n = len(T[part])
    src = ru[part][n - 1]
    assert src.startswith("§ ") == text.startswith("§ "), (part, n, src[:40], text[:40])
    if text.startswith("§ "):
        continue
    assert src.startswith("—") == text.startswith("“"), ("speech", part, n, src[:50], text[:50])
    if art:
        scenes.append({"id": len(rows) + 1, "art": art}); art = None
    for s, t in segs:
        rows.append({"id": len(rows) + 1, "part": part, "paragraph": n, "speaker": SPK[s], "text": t.strip()})
    starts = CUTS.get((part, n))
    if starts:
        pos = [src.index(b) for b in starts]
        assert pos[0] == 0 and pos == sorted(pos) and len(starts) == len(segs), (part, n, len(starts), len(segs))
        pieces = [src[a:b].strip() for a, b in zip(pos, pos[1:] + [len(src)])]
    else:
        assert len(segs) == 1, ("no cut for", part, n)
        pieces = [src]
    assert " ".join(pieces) == src, (part, n)
    for (s, _), t in zip(segs, pieces):
        rurows.append({"id": len(rurows) + 1, "part": part, "paragraph": n, "speaker": SPK[s], "text": t})

assert list(T) == [x["part"] for x in source], list(T)
for x in source:
    assert len(T[x["part"]]) == len(x["paragraphs"]), (x["part"], len(x["paragraphs"]), len(T[x["part"]]))
    for n, (a, b) in enumerate(zip(x["paragraphs"], T[x["part"]]), 1):
        la, lb = len(a.split()), len(b.split())
        if la > 8 and not 1.0 <= lb / la <= 1.9:
            print("CHECK length", x["part"], n, la, lb, a[:50], "|", b[:50])
assert len(rows) == len(rurows)


def dump(o, f):
    json.dump(o, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


dump(T, "translation_en.json")
dump(scenes, "scenes.json")
dump(rows, f"{P}_voice_script.json")
dump(rurows, f"{P}_voice_script_ru.json")
with open(f"{P}_voice_script.md", "w", encoding="utf-8") as f:
    cur = None
    for r in rows:
        if r["part"] != cur:
            cur = r["part"]; f.write(f"\n## {cur}\n\n")
        f.write(f"**{r['speaker']}**: {r['text']}\n\n")

V = {"NARRATOR": "Charon", "LAZARUS": "Algenib", "QUESTIONER": "Achird", "GUEST": "Zubenelgenubi", "TOWNSMAN": "Umbriel", "AURELIUS": "Iapetus",
     "FRIEND": "Schedar", "SLAVE": "Enceladus", "DRUNKARD": "Sadachbia", "YOUTH": "Puck", "SAGE": "Gacrux", "AUGUSTUS": "Orus"}
assert {r["speaker"] for r in rows + rurows} == set(V)
voices = {k: {"voice": v, "style": ""} for k, v in V.items()}
dump(voices, "voices_gemini_en.json")
dump(voices, "voices_gemini.json")

we = sum(len(re.findall(r"[^\W\d_]+(?:[-’'][^\W\d_]+)*", r["text"])) for r in rows)
wr = sum(len(re.findall(r"[^\W\d_]+(?:-[^\W\d_]+)*", r["text"])) for r in rurows)
print("RU words", wr, "| EN words", we, "| about", round(we / 150), "min | rows", len(rows), "| scenes", len(scenes), "| pictures", len({s["art"] for s in scenes}))
cum, cw = {}, 0
for r in rows:
    cum[r["id"]] = cw; cw += len(r["text"].split())
marks = [cum[s["id"]] for s in scenes] + [cw]
print("scene minutes:", [(s["art"], round((b - a) / 150, 1)) for s, a, b in zip(scenes, marks, marks[1:])])
