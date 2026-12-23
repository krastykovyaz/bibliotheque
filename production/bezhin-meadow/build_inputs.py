#!/usr/bin/env python3
"""Bezhin Meadow: from source_clean.json (the Russian) and tr/bezhin.txt (the English: one paragraph a line, "N. " paragraph number, speaker marks |F| etc.,
picture marks @name on their own line, "== I" part headings) writes translation_en.json, scenes.json, the English and Russian voice scripts and (only if they do
not exist: they are hand-set) the Gemini voice tables. The Russian text is cut, never changed. Unmarked text belongs to the NARRATOR (the hunter who tells the story);
every line a boy speaks is tagged to that boy; what the dead and the spirits say inside a boy's tale is his retelling and stays in his voice."""
import json, os, re, sys
sys.path.insert(0, "../pipeline")
sys.dont_write_bytecode = True
import ru_split

P = "Bezhin_Meadow"
SPK = {"N": "NARRATOR", "F": "FEDYA", "P": "PAVLUSHA", "I": "ILYUSHA", "K": "KOSTYA", "V": "VANYA"}
source = json.load(open("source_clean.json", encoding="utf-8"))
T, rows, scenes, part, art, n = {}, [], [], None, None, 0
for line in open("tr/bezhin.txt", encoding="utf-8").read().split("\n"):
    if not line.strip():
        continue
    if line.startswith("== "):
        part = line[3:].strip(); T[part] = []; continue
    if line.startswith("@"):
        art = line[1:].strip(); continue
    m = re.match(r"(\d+)\. (.*)$", line)
    n += 1
    assert m and int(m.group(1)) == n, (n, line[:40])
    bits = re.split(r"\|([A-Z])\|", m.group(2))
    segs = ([("N", bits[0])] if bits[0].strip() else []) + list(zip(bits[1::2], bits[2::2]))
    T[part].append(" ".join(t.strip() for _, t in segs))
    merged = []
    for s, t in segs:
        if merged and merged[-1][0] == s:
            merged[-1][1] += " " + t.strip()
        else:
            merged.append([s, t.strip()])
    for s, t in merged:
        rows.append({"id": len(rows) + 1, "part": part, "paragraph": len(T[part]), "speaker": SPK[s], "text": t})
        if art:
            scenes.append({"id": rows[-1]["id"], "art": art}); art = None

assert list(T) == [x["part"] for x in source], list(T)
for x in source:
    assert len(T[x["part"]]) == len(x["paragraphs"]), (x["part"], len(x["paragraphs"]), len(T[x["part"]]))
    for k, (ru, en) in enumerate(zip(x["paragraphs"], T[x["part"]]), 1):
        a, b = len(ru.split()), len(en.split())
        if a > 8 and not 0.75 <= b / a <= 1.9:
            print("CHECK length", x["part"], k, a, b, ru[:50], "|", en[:50])

# ---- the Russian rows. Dash paragraphs are cut by ru_split (speech / the author's words); the exceptions are listed here.
# KINDS: kinds of the pieces (Q speech, N the hunter's words) where the verb of attribution is not one ru_split knows.
# MANUAL: paragraphs with the hunter's parenthesis inside a speech: (speaker kind, first words of the piece) in order.
KINDS = {("IV", 1): "QNQ", ("IV", 36): "QNQ", ("V", 4): "QNQNQ", ("V", 20): "QNQQ", ("V", 51): "QNQ", ("V", 55): "QN", ("V", 60): "QNQ"}
WHOLE = {("IV", 5), ("IV", 15)}      # a boy's long tale, the quoted words of the dead inside it are his retelling: one row
MANUAL = {("III", 32): [("Q", "— Эх вы, вороны!"), ("N", "— крикнул Павел."), ("Q", "— Чего всполохнулись?"), ("N", "(Все пододвинулись"), ("Q", "Что же ты?"), ("N", "— сказал Павел.")],
          ("V", 10): [("Q", "— Лягушки?"), ("N", "(Цапля опять"), ("Q", "Эк ее!"), ("N", "— невольно произнес Костя,"), ("Q", "— словно леший кричит.")]}


def cut_manual(text, spec):
    idx = [0]
    for _, first in spec[1:]:
        k = text.find(first, idx[-1] + 1)
        assert k > 0, first
        idx.append(k)
    return [(spec[i][0], text[a:b]) for i, (a, b) in enumerate(zip(idx, idx[1:] + [len(text)]))]


by = {}
for r in rows:
    by.setdefault((r["part"], r["paragraph"]), []).append(r["speaker"])
rurows = []
for x in source:
    for k, text in enumerate(x["paragraphs"], 1):
        key = (x["part"], k)
        S = list(dict.fromkeys(s for s in by[key] if s != "NARRATOR"))
        assert len(S) <= 1, key
        if not S:
            pieces = [("N", text)]
        elif key in WHOLE:
            pieces = [("Q", text)]
        elif key in MANUAL:
            pieces = [(a, b) for a, b in cut_manual(text, MANUAL[key])]
        else:
            pieces = ru_split.cut(text)
            if key in KINDS:
                assert len(KINDS[key]) == len(pieces), (key, len(pieces), [p[1][:30] for p in pieces])
                pieces = [(c, t) for c, (_, t) in zip(KINDS[key], pieces)]
        merged = []
        for c, t in pieces:
            if merged and (not any(ch.isalnum() for ch in t) or merged[-1][0] == c):
                merged[-1] = (merged[-1][0], merged[-1][1] + t)
            else:
                merged.append((c, t))
        for c, t in merged:
            rurows.append({"id": len(rurows) + 1, "part": x["part"], "paragraph": k, "speaker": "NARRATOR" if c == "N" else S[0], "text": t.strip()})


def seq(rr):
    out = {}
    for r in rr:
        out.setdefault((r["part"], r["paragraph"]), []).append(r["speaker"])
    return out


a, b = seq(rows), seq(rurows)
bad = [(k, a[k], b.get(k), [r["text"][:50] for r in rurows if (r["part"], r["paragraph"]) == k]) for k in a if a[k] != b.get(k)]
for x in bad:
    print("MISMATCH", x)
assert not bad, len(bad)
for x in source:
    for k, t in enumerate(x["paragraphs"], 1):
        got = "".join(r["text"] for r in rurows if (r["part"], r["paragraph"]) == (x["part"], k))
        assert "".join(got.split()) == "".join(t.split()), (x["part"], k)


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

V = {"NARRATOR": "Charon", "FEDYA": "Zephyr", "PAVLUSHA": "Fenrir", "ILYUSHA": "Umbriel", "KOSTYA": "Puck", "VANYA": "Leda"}
assert {r["speaker"] for r in rows} == set(V) == {r["speaker"] for r in rurows}
for fn in ("voices_gemini_en.json", "voices_gemini.json"):       # hand-set tables are never overwritten
    if not os.path.exists(fn):
        dump({k: {"voice": v, "style": ""} for k, v in V.items()}, fn)

W = r"[^\W\d_]+(?:[-’'][^\W\d_]+)*"
we = sum(len(re.findall(W, p)) for k in T for p in T[k])
wr = sum(len(re.findall(W, p)) for x in source for p in x["paragraphs"])
print("RU words", wr, "| EN words", we, "| about", round(we / 150), "min | paragraphs", sum(map(len, T.values())), "| rows", len(rows), len(rurows), "| scenes", len(scenes), "| pictures", len({s["art"] for s in scenes}))
cum, cw = {}, 0
for r in rows:
    cum[r["id"]] = cw; cw += len(r["text"].split())
marks = [cum[s["id"]] for s in scenes] + [cw]
print("scene minutes:", [(s["art"], round((b - a) / 150, 1)) for s, a, b in zip(scenes, marks, marks[1:])])
