#!/usr/bin/env python3
"""The Portrait: from source_clean.json (the Russian, 1842 text) and tr/*.txt (the English: one paragraph a line, in the order of the Russian; "== II" opens a part,
"@name" before a line starts a picture there, "|X|" switches the speaker, text before the first mark is the narrator's) writes translation_en.json, scenes.json,
the English and the Russian voice scripts and (only when missing or incomplete) the Gemini voice tables.
The Russian text is only cut into rows, never changed (ru_split.build asserts that). Hand-set voices in voices_gemini*.json are never overwritten:
a speaker already there keeps its entry."""
import glob, json, os, re, sys
sys.path.insert(0, "../pipeline")
sys.dont_write_bytecode = True
import ru_split

P = "The_Portrait"
SPK = {"N": "NARRATOR", "C": "CHARTKOV", "D": "DEALER", "W": "WOMAN", "K": "NIKITA", "P": "PROFESSOR", "L": "LANDLORD", "Q": "QUARTER_OFFICER", "A": "LADY",
       "S": "ARTIST_B", "F": "OLD_PAINTER", "M": "MONEYLENDER", "V": "FRIEND", "B": "ABBOT"}
VOICES = {"NARRATOR": ("Sulafat", ""), "CHARTKOV": ("Fenrir", "a young, nervous painter, proud and easily swayed"), "DEALER": ("Umbriel", "a fast-talking street dealer"),
          "WOMAN": ("Callirrhoe", "startled"), "NIKITA": ("Zubenelgenubi", "a sleepy, dull servant"), "PROFESSOR": ("Algenib", "an old teacher, warm and stern"),
          "LANDLORD": ("Alnilam", "a gruff retired captain"), "QUARTER_OFFICER": ("Sadaltager", "a self-important police officer"),
          "LADY": ("Vindemiatrix", "an affected society lady"), "ARTIST_B": ("Charon", "a calm storyteller of about thirty-five"),
          "OLD_PAINTER": ("Iapetus", "a stern, honest man; later a gentle old monk"), "MONEYLENDER": ("Rasalgethi", "cold, slow, uncanny, with a foreign weight"),
          "FRIEND": ("Puck", "a jolly, easy-going painter"), "ABBOT": ("Gacrux", "a kind, grave churchman")}
# Russian paragraphs the automatic cut cannot place: kinds of the pieces ("N" the author's words, "Q" speech) in the order of ru_split.cut
CUTS = {("I", 3): ["— Тут купец", "— Прикажете связать"], ("I", 5): ["— и, наклонившись", "«Авось", "Он слышал не раз"], ("I", 35): ["— произнес он", "— Есть же"],
        ("I", 36): ["«Глядит, глядит", "Ему пришла вдруг", "«Что это?", "— невольно вопрошал", "— Ведь это"], ("I", 43): ["— сказал он, тяжело"],
        ("I", 54): ["— сказал квартальный", "— а это чей портрет", "продолжал он, подходя", "— уж страшен"], ("I", 72): ["Сказавши это, дама", "— А где же ваши"],
        ("I", 78): ["(дама была любительница", "Однако мсьё Ноль"],
        ("II", 13): ["«Что на них глядеть", "— обыкновенно говорил он", "— ведь я не для них", "Он работал за небольшую", "«Вот бы с кого", "Судите же об его"],
        ("II", 17): ["«Чего лучше", "Дал слово", "«Черт побери", "сказал он про себя и принялся", "«Экая сила", "— повторил он про себя", "— Если я хотя", "— повторял он беспрестанно"]}
KINDS = {("II", 7): "QNQQ"}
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
        a, b = len(ru.split()), len(en.split())
        if a > 8 and not 0.95 <= b / a <= 1.75:
            print("CHECK length", x["part"], n, a, b, ru[:50], "|", en[:50])

# ---- Russian: cut where the speaker changes (the cutting itself is ru_split's; every letter of the source is kept and asserted)
# In Part II the painter B tells the story: from paragraph 9 to 39 the author's-words pieces ("N") are his, in paragraphs 3, 5, 7 his speech is the quoted piece.
def nspk(key):
    return "ARTIST_B" if key[0] == "II" and 8 <= key[1] <= 39 else "NARRATOR"
by = {}
for r in rows:
    by.setdefault((r["part"], r["paragraph"]), []).append(r["speaker"])
norm = ru_split.norm
ru, bad = [], []
for p in source:
    for n, text in enumerate(p["paragraphs"], 1):
        key = (p["part"], n)
        N_ = nspk(key)
        qlist = [s for s in by[key] if s != N_]
        if not qlist:
            pieces = [("N", text)]
        elif key == ("II", 3):
            pieces = [("Q", text)]
        else:
            pieces = ru_split.cut(text)
            if key in KINDS:
                assert len(KINDS[key]) == len(pieces), (key, len(pieces), [x[1][:30] for x in pieces])
                pieces = [(k, t) for k, (_, t) in zip(KINDS[key], pieces)]
        multi = len(set(qlist)) > 1
        merged = []
        for k, t in pieces:
            if merged and (not any(c.isalnum() for c in t) or (merged[-1][0] == k and not multi)):
                merged[-1] = (merged[-1][0], merged[-1][1] + t)
            else:
                merged.append((k, t))
        if key in CUTS:      # explicit cuts: the strings at which a new piece starts; the speakers are those of the English rows of the paragraph
            at = [0] + [text.index(w) for w in CUTS[key]]
            assert all(text.count(w) == 1 for w in CUTS[key]), key
            assert len(at) == len(by[key]), (key, len(at), by[key])
            merged = [(None, text[a:b]) for a, b in zip(at, at[1:] + [len(text)])]
            spks = list(by[key])
        else:
            qs = list(qlist)
            spks = []
            for k, t in merged:
                if k == "N":
                    spks.append(N_)
                else:
                    spks.append(qs.pop(0) if multi else qlist[0])
            if spks != by[key]:
                bad.append((key, by[key], [(s_[:3], t[:34]) for s_, (k, t) in zip(spks, merged)], [t[:34] for k, t in merged]))
                continue
        for spk, (k, t) in zip(spks, merged):
            ru.append({"id": len(ru) + 1, "part": p["part"], "paragraph": n, "speaker": spk, "text": t.strip()})
        assert norm("".join(r["text"] for r in ru if (r["part"], r["paragraph"]) == key)) == norm(text), key
for b_ in bad:
    print("ADD CUTS", b_[0], "EN:", [x[:4] for x in b_[1]], "| RU pieces:", b_[3])
if bad:
    sys.exit(f"{len(bad)} paragraphs need CUTS")
assert norm("".join(r["text"] for r in ru)) == norm("".join(x for p in source for x in p["paragraphs"]))
mine = [(r["part"], r["paragraph"], r["speaker"]) for r in rows]
theirs = [(r["part"], r["paragraph"], r["speaker"]) for r in ru]
if mine != theirs:
    i = next(i for i, (a, b) in enumerate(zip(mine, theirs + [None] * len(mine))) if a != b)
    print("MISMATCH at row", i + 1, mine[i], theirs[i] if i < len(theirs) else None)
    print([x for x in mine[i - 3:i + 4]], [x for x in theirs[i - 3:i + 4]])
    sys.exit(1)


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
            cur = r["part"]; f.write(f"\n## Part {cur}\n\n")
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
cw, cumw = 0, {}
for r in rows:
    cumw[r["id"]] = cw; cw += words(r["text"])
marks = [cumw[s["id"]] for s in scenes] + [cw]
mins = [(s["art"], round((b - a) / 150, 1)) for s, a, b in zip(scenes, marks, marks[1:])]
print("scene minutes:", mins)
print("longest scene:", max(m for _, m in mins), "min; shortest:", min(m for _, m in mins))
# where Part I is at 150 wpm, by paragraph (for the episode cuts)
cum = 0
for r in rows:
    cum += words(r["text"])
    if r["part"] == "I" and r["paragraph"] in (32, 44, 66, 91, 102, 109):
        print("  I", r["paragraph"], round(cum / 150, 1), "min")
print("  total", round(cw / 150, 1), "min")
