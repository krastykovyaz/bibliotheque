#!/usr/bin/env python3
"""The Gambler: from source_clean.json (the Russian) and tr/*.txt (the English: one paragraph a line, in the order of the Russian; "== I" opens a part,
"|X|" switches the speaker, text before the first mark is the narrator's; "§ " marks a heading line)
writes translation_en.json, scenes.json, the English and the Russian voice scripts and (only when missing or incomplete) the Gemini voice tables.
The Russian text is only cut into rows, never changed. Hand-set voices in voices_gemini*.json are never overwritten: a speaker already there keeps its entry."""
import glob, json, os, re, sys
sys.path.insert(0, "../pipeline")
sys.dont_write_bytecode = True
import ru_split

P = "The_Gambler"
SPK = {"N": "NARRATOR", "G": "THE GENERAL", "P": "POLINA", "S": "MR ASTLEY", "B": "MLLE BLANCHE", "D": "DES GRIEUX", "W": "BABUSHKA", "T": "POTAPYCH", "M": "MARFA",
       "C": "CROUPIER", "X": "OTHER MAN", "Y": "OTHER WOMAN"}
VOICES = {"NARRATOR": ("Sulafat", "Alexei Ivanovich, a young tutor telling his own story: restless, ironic, proud, feverish when he plays, unhurried when he reflects"),
          "THE GENERAL": ("Orus", "pompous, fussy, ageing Russian general, anxious and blustering"),
          "POLINA": ("Vindemiatrix", "proud, tense, contemptuous young woman, controlled, sudden warmth"),
          "MR ASTLEY": ("Algenib", "shy, reserved, slow-spoken Englishman, few words, honest, a slight English accent"),
          "MLLE BLANCHE": ("Leda", "mocking, sparkling, hard and greedy young Frenchwoman, a light French accent"),
          "DES GRIEUX": ("Charon", "smooth, condescending, insolent Frenchman, a light French accent"),
          "BABUSHKA": ("Gacrux", "old, rich, imperious, bossy Moscow lady, hoarse and loud, fearless"),
          "POTAPYCH": ("Zubenelgenubi", "old serf manservant, humble, grumbling, devoted"),
          "MARFA": ("Callirrhoe", "middle-aged village maidservant, timid and respectful"),
          "CROUPIER": ("Alnilam", "cold, professional French croupier calling the game, clipped"),
          "OTHER MAN": ("Sadaltager", "a minor man: a baron, a Pole, a waiter, a gambler; varied"),
          "OTHER WOMAN": ("Laomedeia", "a minor woman: a maid, Madame Cominges, the baroness")}
# Russian paragraphs the automatic cut cannot place: the strings at which a new piece starts (the speakers come from the English rows)
CUTS = {("II", 11): ["— сказала она задумываясь", "— А потому вы", "— Тут она ушла"], ("V", 66): ["— Она так серьезно"],
        ("VI", 35): ["— резко и с сдержанным", "— довольно! Я постараюсь"],
        ("VI", 45): ["— бормотал генерал", "— Ну, представьте", "— вскричал он отчаянно", "— Алексей Иванович, Алексей Иванович!.."],
        ("VII", 26): ["— начал он строго", "— то позвольте"],
        ("VII", 29): ["— начал он совершенно", "— оставьте всё это", "— заключил он", "— я пришел вам передать"],
        ("VIII", 42): ["— спокойно отвечал", "— А впрочем, и о чем", "(спохватился", ", я уже сказал"],
        ("IX", 40): ["— тоже поскорей", "— каким образом вы, однако", "(он начал", " постараемся изо"],
        ("IX", 65): ["Полина перевела."],
        ("IX", 67): ["— заметила она", "— Я почему-то", "— обратилась она опять", "— Постараюсь вас", "— повторяла она"],
        ("X", 21): ["— обратилась она вдруг", "— да еще его"],
        ("X", 25): ["— опять обратилась", "(А ты, батюшка", "— обратилась она тоже", "— нечего разиня", "— Тот откланялся"],
        ("X", 41): ["— повторял Де-Грие", "— seule elle", "Далее я не расслышал"],
        ("X", 48): ["— вдруг засуетилась", "— скажи ему, чтоб", "— захлопотала", "— Где Потапыч", "— толкала она", "— да где же", "— начала было"],
        ("XI", 8): ["Потапыч и Марфа бросились"], ("XI", 47): ["— заботливо", "— и передайте"],
        ("XI", 58): ["— подхватил генерал", "— тогда вы погубите", "(генерал оглянулся", "— со мною!", "(Он поглядел", "Алексей Иванович, спасите"],
        ("XI", 67): ["— шагнула ко мне"], ("XI", 69): ["— умолял он"],
        ("XII", 24): ["— Поставили и проиграли", "— Ставь, ставь"], ("XII", 37): ["Я откатил кресла"],
        ("XII", 41): ["— кричала бабушка", "— ну, чего вам", "Я шел сзади"], ("XII", 62): ["— замахала она", "скорей, скорей, скорей"],
        ("XII", 64): ["«Ну, вот! Ну, вот!", "— начинала она толкать", "— ну вот, выиграли"],
        ("XII", 99): ["— начала бабушка", "— правда ли"],
        ("XII", 101): ["— энергически прервала бабушка", "— всё понимаю!", "— прервала бабушка начинавшую", "— я еще не докончила"],
        ("XII", 109): ["(Полина и не", "— и для цыплят"], ("XII", 113): ["Полина поцеловала"],
        ("XII", 134): ["«куда сравнить", "— рассказывал Потапыч", "— С вами она точно", "— заключил Потапыч", "— говорил, что не к добру"],
        ("XIII", 9): ["«Вы срамите", "— кричал генерал", "— и что на то", " Бабушка прогнала его наконец"],
        ("XIII", 37): ["— но тотчас", "и тогда — что же", "— обращался он", "— Клянусь богом"],
        ("XIII", 45): ["«Спасибо тебе", "— простилась она", "— да передай Прасковье"],
        ("XIV", 10): ["— отвечала она", "— я давно всё порешила", "(Она остановилась", " Я нарочно удвоила", "— начала она опять", "— я ждала, что"],
        ("XIV", 30): ["«Les trois derniers", ", то они готовы"], ("XIV", 33): ["— прокричал крупер"], ("XIV", 35): ["— крикнул крупер"],
        ("XV", 24): ["— приходило ей", "— ну… (и она", "(и она задумалась)", "— ну, а догоним", "(Она захохотала)", "Ну, послушай: знаешь", "— вдруг повторила она", "— Бедные они", "— прибавила она, вдруг засмеявшись", "— О, как ты был", "— прибавила она хохоча"],
        ("XV", 52): ["Я изумился"], ("XV", 90): ["— вскрикивала Blanche", "— Ну да, ну"],
        ("XVI", 2): ["— говорила она иногда", "«Вот что с расчетом", " Этот мизер стоил", "«C’est un outchitel,", "— говорила обо мне Blanche", "— il a gagné", " К шампанскому я стал"],
        ("XVI", 18): ["— вскричала она в восторге", "— Eh bien, je t’aimerai"],
        ("XVI", 23): ["«Ты умный", "— говаривала", "— и… и… жаль"],
        ("XVI", 24): ["Она несколько раз посылала", "«Да-да! дети-дети", " Однажды только он расчувствовался", "«Это несчастные дети!", "— заговорил он вдруг", "— да, сударь, да, это не-с-счастные",
                      " И потом несколько раз", "«Это неблагодарная женщина", "— воскликнул он", "— она зла и неблагодарна", " Что же касается до Де-Грие", "«Он погубил меня",
                      "— говорил он, ", "— он обокрал меня"],
        ("XVI", 26): ["— тараторила она мне", "— babouchka теперь", "(Blanche мечтала", "впоследствии буду"],
        ("XVI", 31): ["— объявила мне", "«Mademoiselle Blanche du-Placet!", " И некоторое самодовольствие"],
        ("XVII", 2): ["trente et un, rouge", " или: ", "quatre, noir", " С какою алчностью смотрю"],
        ("XVII", 41): ["— произнес мистер", "— знайте же, неблагодарный"], ("XVII", 45): ["— вскричал он", "— Я убежден"]}
source = json.load(open("source_clean.json", encoding="utf-8"))
KEYS = [x["part"] for x in source]

PLAN = json.load(open("scenes_plan.json")) if os.path.exists("scenes_plan.json") else {}   # "PART:paragraph" -> picture name (a scene starts there)
T, rows, scenes, part, art = {}, [], [], None, None
for f in sorted(glob.glob("tr/*.txt")):
    for line in open(f, encoding="utf-8").read().split("\n"):
        if not line.strip():
            continue
        if line.startswith("== "):
            part = line[3:].strip(); T[part] = []; continue
        if line.startswith("§ "):
            T[part].append(line); segs = [("N", line[2:])]
        else:
            bits = re.split(r"\|(\w)\|", line)
            segs = ([("N", bits[0])] if bits[0].strip() else []) + [(bits[i], bits[i + 1]) for i in range(1, len(bits) - 1, 2)]
            T[part].append(" ".join(t.strip() for _, t in segs))
        art = PLAN.get(f"{part}:{len(T[part])}")
        segs = [(c, t) for c, t in segs if t.strip()]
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
    new = {k: {"voice": VOICES[k][0], "style": VOICES[k][1]} for k in VOICES if k in used and k not in have}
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
