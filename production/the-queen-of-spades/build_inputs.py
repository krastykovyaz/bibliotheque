#!/usr/bin/env python3
"""The Queen of Spades: from source_clean.json (the Russian) and tr/*.txt (the English, one paragraph a line, speaker marks |H| etc., picture marks
@name, " / " for the lines of an epigraph) writes translation_en.json, scenes.json, the English and Russian voice scripts and the Gemini voices.
Narration and epigraphs are NARRATOR; the Russian dialogue is cut at its dashes (RU below where a paragraph needs it by hand). Nothing in the
Russian text is changed."""
import glob, json, re

P = "The_Queen_of_Spades"
KEYS = ["I", "II", "III", "IV", "V", "VI", "VII"]
SPK = {"N": "NARRATOR", "H": "HERMANN", "T": "TOMSKY", "C": "COUNTESS", "L": "LIZAVETA", "U": "NARUMOV", "S": "SURIN", "K": "CHEKALINSKY",
       "Q": "GUEST", "P": "PLAYER", "W": "WATCHMAN", "V": "VALET", "M": "SHOP GIRL"}

source = json.load(open("source_clean.json", encoding="utf-8"))
T, rows, scenes, part, art = {}, [], [], None, None
for line in "\n".join(open(f, encoding="utf-8").read() for f in sorted(glob.glob("tr/*.txt"))).split("\n"):
    if not line.strip():
        continue
    if line.startswith("== "):
        part = line[3:].strip(); T[part] = []; continue
    if line.startswith("@"):
        art = line[1:].strip(); continue
    if line.startswith("§ "):
        text = line[2:].replace(" / ", "\n")
        T[part].append("§ " + text); segs = [("NARRATOR", text)]
    else:
        bits = re.split(r"\|([A-Z])\|", line)
        segs = ([("N", bits[0])] if bits[0] else []) + list(zip(bits[1::2], bits[2::2]))
        segs = [(SPK[s], t.strip()) for s, t in segs if t.strip()]
        T[part].append(" ".join(t for _, t in segs))
    for s, t in segs:
        rows.append({"id": len(rows) + 1, "part": part, "paragraph": len(T[part]), "speaker": s, "text": t})
        if art:
            scenes.append({"id": rows[-1]["id"], "art": art}); art = None

assert list(T) == KEYS
for x in source:
    e = T[x["part"]]
    assert len(e) == len(x["paragraphs"]), (x["part"], len(x["paragraphs"]), len(e))
    for n, (r_, e_) in enumerate(zip(x["paragraphs"], e), 1):
        assert r_.startswith("§ ") == e_.startswith("§ "), (x["part"], n)
        a_, b_ = len(r_.split()), len(e_.split())
        if a_ > 6 and not (1.0 <= b_ / a_ <= 1.9):
            print("CHECK length", x["part"], n, a_, b_, r_[:60], "|", e_[:60])

# Russian paragraphs that the dash rule cannot cut: the pieces of the source, in order
RU = {
    ("II", 59): ["Анекдот о трех картах сильно подействовал на его воображение и целую ночь не выходил из его головы.", "«Что, если,",
                 "— думал он на другой день вечером, бродя по Петербургу,", "— что, если старая графиня"],
    ("III", 7): ["Она села за письменный столик", "«Я уверена,", "— писала она,", "— что вы имеете"],
    ("VI", 2): ["Две неподвижные идеи", "«Как она стройна!..", "У него спрашивали:", "«без пяти минут семерка».", "Всякий пузастый"],
    ("VI", 11): ["При этих словах", "«Он с ума сошел!»", "— подумал Нарумов."],
    ("VI", 35): ["Чекалинский потянул", "— Славно спонтировал!", "— говорили игроки."],
    ("VII", 1): ["Германн сошел с ума.", "«Тройка, семерка, туз!"],
}


NARR = re.compile(r"— (?:тихо )?(?:спросил|сказал|отвечал|закричал|заметил|подхватил|продолжал|возразил|подумал|говорил|И разорвала)")


def cut(text, starts):
    pos = [0]
    for s in starts[1:]:
        pos.append(text.index(s, pos[-1] + 1))
    assert text.startswith(starts[0]), (starts[0], text[:40])
    return [text[a:b].strip() for a, b in zip(pos, pos[1:] + [len(text)])]


ru = []
for x in source:
    for n, p in enumerate(x["paragraphs"], 1):
        key = (x["part"], n)
        who = [r["speaker"] for r in rows if (r["part"], r["paragraph"]) == key]
        text = p[2:] if p.startswith("§ ") else p
        if key in RU:
            pieces = cut(text, RU[key])
        elif len(who) == 1:
            pieces = [text]
        else:
            # cut before the dash that opens the narrator's words (a speech verb) and before the dash where the speech resumes
            bits = re.split(r"(?<=[,.!?…:»]) (?=— )", text)
            pieces, was = [bits[0]], False
            for q in bits[1:]:
                narr = bool(NARR.match(q))
                if narr or was:
                    pieces.append(q)
                else:
                    pieces[-1] += " " + q
                was = narr
        assert len(pieces) == len(who), (key, who, pieces)
        assert re.sub(r"\s", "", "".join(pieces)) == re.sub(r"\s", "", text), key
        ru += [{"id": len(ru) + i, "part": x["part"], "paragraph": n, "speaker": s, "text": t} for i, (s, t) in enumerate(zip(who, pieces), 1)]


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

V = {"NARRATOR": "Charon", "HERMANN": "Iapetus", "TOMSKY": "Puck", "COUNTESS": "Gacrux", "LIZAVETA": "Aoede", "NARUMOV": "Orus", "SURIN": "Algenib",
     "CHEKALINSKY": "Sadaltager", "GUEST": "Zubenelgenubi", "PLAYER": "Alnilam", "WATCHMAN": "Enceladus", "VALET": "Umbriel", "SHOP GIRL": "Zephyr"}
assert {r["speaker"] for r in rows + ru} == set(V)
voices = {k: {"voice": v, "style": ""} for k, v in V.items()}
dump(voices, "voices_gemini_en.json")
dump(voices, "voices_gemini.json")

wc = lambda t: len([w for w in t.split() if re.search(r"\w", w)])
we = sum(wc(r["text"]) for r in rows)
wr = sum(wc(r["text"]) for r in ru)
print("paragraphs", sum(map(len, T.values())), "| RU words", wr, "| EN words", we, "| about", round(we / 150), "min | rows", len(rows), len(ru), "| scenes", len(scenes))
cum, cw = {}, 0
for r in rows:
    cum[r["id"]] = cw; cw += wc(r["text"])
cuts = [cum[s["id"]] for s in scenes] + [cw]
print("scene minutes:", [(s["art"][:2], round((b - a) / 150, 1)) for s, a, b in zip(scenes, cuts, cuts[1:])])
