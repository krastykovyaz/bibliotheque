#!/usr/bin/env python3
"""The Government Inspector: from raw/units.json (the Russian, made by clean_source.py), tr/0*.txt (the English: one line per paragraph, the marks |MA| ... |N| (...) ...)
and scenes_plan.json (make_art.py) writes translation_en.json, drama.json (what the PDFs are set from), scenes.json, the English and the Russian voice scripts, the Gemini
voice tables (only when missing or incomplete: hand-set voices are never overwritten, a new speaker is added) and glossary_all.txt. source_clean.json is made by clean_source.py.
The Russian text is only cut into rows, never changed: a speech is cut at every stage direction in brackets (CUTS lists the paragraphs where the cut is made by hand: the strings
at which a new piece starts); the speaker's name is not part of any row (the row's speaker says it); directions are read by the narrator."""
import glob, json, os, re, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
from playlib import *

P = "The_Government_Inspector"
PARTS = ["I", "II", "III", "IV", "V"]
CUTS = {}      # (part, paragraph number) -> [strings where a new piece starts]; none needed: every direction is in brackets

VOICES = {
    "NARRATOR": ("Charon", "a calm, dry, clear stage-manager reading the stage directions, the settings and the headings, a touch of irony"),
    "MAYOR": ("Orus", "Anton Antonovich, the Mayor: a stout, gruff, shrewd old official, blustering to his inferiors, fawning and panicky before a superior"),
    "ANNA ANDREYEVNA": ("Vindemiatrix", "the Mayor's wife: a vain, curious, provincial coquette, quick, bossy and gushing"),
    "MARYA ANTONOVNA": ("Leda", "the Mayor's daughter: a young, bright, flirtatious, naive provincial girl"),
    "KHLESTAKOV": ("Puck", "a light, quick, empty-headed young man of twenty-three: babbling, boastful, breaking off, utterly sincere in his lies"),
    "OSIP": ("Algenib", "Khlestakov's servant: a dry, level, gravelly, sullen, moralising middle-aged man"),
    "BOBCHINSKY": ("Sadachbia", "a short, plump, breathless, eager town landowner, quicker and brighter than his friend, always interrupting"),
    "DOBCHINSKY": ("Achird", "a short, plump, breathless town landowner, a little taller and more earnest than his friend, gabbling"),
    "LYAPKIN-TYAPKIN": ("Alnilam", "the Judge: a deep, slow, wheezing bass, pompous, a self-styled freethinker, gives weight to every word"),
    "ZEMLYANIKA": ("Zubenelgenubi", "the Trustee of Charitable Institutions: a fat, oily, fussy, servile schemer"),
    "KHLOPOV": ("Enceladus", "Luka Lukich, Superintendent of Schools: a timid, anxious, trembling, soft-spoken man"),
    "POSTMASTER": ("Iapetus", "Shpekin, the Postmaster: simple to the point of innocence, cheerful, a little slow"),
    "KOROBKIN": ("Umbriel", "Stepan Ivanovich Korobkin, a retired official: a respectable, pompous provincial, malicious underneath"),
    "KOROBKINA": ("Despina", "Korobkin's wife: a gushing, spiteful provincial lady"),
    "MISHKA": ("Schedar", "the Mayor's servant: a rough, quick young man of the people"),
    "UKHOVERTOV": ("Rasalgethi", "the Police Superintendent: a gruff, blunt, deferential policeman"),
    "INN SERVANT": ("Sadaltager", "an inn servant: sly, lazy, impudent, drawling"),
    "MERCHANTS": ("Fenrir", "town merchants: plain, heavy, whining, wheedling, humble voices"),
    "A MERCHANT": ("Algieba", "a town merchant: plain, heavy, whining, humble"),
    "POSHLEPKINA": ("Gacrux", "the locksmith's wife: an old, shrill, indignant woman of the people, tearful, wailing"),
    "SERGEANT'S WIFE": ("Laomedeia", "a woman of the people: loud, wronged, indignant, tearful"),
    "COACHMAN": ("Zephyr", "a coachman shouting to his horses: hearty, gruff"),
    "CONSTABLE": ("Alnilam", "a constable: stiff, obedient, military"),
    "RASTAKOVSKY": ("Orus", "Ivan Lazarevich Rastakovsky, a retired official: pompous and obsequious, a touch of an old man's tremor"),
    "SVISTUNOV": ("Sadaltager", "a policeman: rough, obedient, military"),
    "DERZHIMORDA": ("Rasalgethi", "a policeman: a huge gruff roaring voice, brutal and obedient"),
    "LYULYUKOV": ("Umbriel", "a retired official, an honoured citizen: pompous, a little drunk with joy"),
    "KHLOPOVA": ("Aoede", "Luka Lukich's wife: a fussy, gushing provincial lady"),
    "GUESTS": ("Zephyr", "guests at the Mayor's house: a chorus of excited provincial voices"),
    "A LADY GUEST": ("Kore", "a provincial lady, gossiping, spiteful, excited"),
    "GENDARME": ("Alnilam", "a gendarme: stiff, loud, formal, announcing an order"),
    "ALL": ("Umbriel", "a crowd: several voices together, excited and startled"),
    "WOMEN'S VOICES": ("Autonoe", "women's voices together: startled, shrill"),
    "PUGOVITSYN": ("Schedar", "a policeman (named in the play, he has no lines)"),
}
ORD_EN = ["", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen"]
ORD_RU = ["", "первое", "второе", "третье", "четвертое", "пятое", "шестое", "седьмое", "восьмое", "девятое", "десятое", "одиннадцатое", "двенадцатое",
          "тринадцатое", "четырнадцатое", "пятнадцатое", "шестнадцатое", "семнадцатое", "восемнадцатое"]
ROMAN = {"I": 1, "II": 2, "III": 3, "IV": 4, "V": 5, "VI": 6, "VII": 7, "VIII": 8, "IX": 9, "X": 10, "XI": 11, "XII": 12, "XIII": 13, "XIV": 14, "XV": 15, "XVI": 16, "XVII": 17, "XVIII": 18}

U = units()
EN = {}
for f in sorted(glob.glob("tr/0*.txt")):
    part = None
    for line in open(f, encoding="utf-8").read().split("\n"):
        if not line.strip():
            continue
        if line.startswith("== "):
            part = line[3:].strip(); EN[part] = []; continue
        EN[part].append(line.rstrip())
by = {a: [u for u in U if u["part"] == a] for a in PARTS}
for a in PARTS:
    assert len(EN[a]) == len(by[a]), (a, len(EN[a]), len(by[a]))

plan = json.load(open("scenes_plan.json")) if os.path.exists("scenes_plan.json") else []


def spoken(t, lang, scene=False):
    """text of a row read by the narrator: brackets off; English: capital and a full stop; heading numerals in words"""
    t = t.strip()
    if t.startswith("(") and t.endswith(")"):
        t = t[1:-1].strip()
    elif t.startswith("(") and re.search(r"\)\W*$", t):
        t = re.sub(r"^\(|\)(\W*)$", lambda m: "" if m.group(0) == "(" else m.group(1), t).strip()
    if scene:
        m = re.fullmatch(r"(Scene|Явление) ([IVX]+)", t)
        if m:
            n = ROMAN[m.group(2)]
            t = f"Scene {ORD_EN[n]}" if lang == "en" else f"Явление {ORD_RU[n]}"
    if lang == "en":
        t = t[0].upper() + t[1:]
        if t[-1] not in ".!?…":
            t += "."
    return t


def en_pieces(u, line):
    ps = pieces_en(line, None)
    return ps


rows, rows_ru, T_EN, blocks = [], [], {}, {"ru": [], "en": []}
unit_row = {}      # (part, unit number) -> id of its first row
scene_unit = {}    # (part, scene number or "front"/"silent") -> unit number
first_scene_ids = {}


def add(lst, part, n, speaker, text):
    lst.append({"id": len(lst) + 1, "part": part, "paragraph": n, "speaker": speaker, "text": text})
    return lst[-1]["id"]


add(rows, "I", 0, "NARRATOR", "The Government Inspector. A comedy in five acts, by Nikolai Gogol.")
add(rows_ru, "I", 0, "NARRATOR", "Николай Гоголь. Ревизор. Комедия в пяти действиях.")
for a in PARTS:
    T_EN[a] = []
    for n, (u, line) in enumerate(zip(by[a], EN[a]), 1):
        k = u["k"]
        rid = len(rows) + 1
        unit_row[(a, n)] = rid
        if k == "scene":
            w = u["text"].split()[1]
            scene_unit[(a, ROMAN[w] if w in ROMAN else max(x for (p, x) in scene_unit if p == a and isinstance(x, int)) + 1)] = n
        if k == "act":
            scene_unit[(a, "act")] = n
        if k == "epi":
            scene_unit[(a, "front")] = n
        if u["text"] == "Немая сцена":
            scene_unit[(a, "silent")] = n
        # --- the reading text and the blocks of the PDF
        if k in ("speech", "cont"):
            code, name_en = LABELS[u["label"]]
            ru_p, en_p = pieces_ru(u), pieces_en(line, code)
            assert [x for x, _ in ru_p] == [x for x, _ in en_p], (a, n)
            if (a, n) in CUTS:
                at = [0] + [u["text"].index(w) for w in CUTS[(a, n)]]
                ru_p = [("Q", u["text"][x:y].strip()) for x, y in zip(at, at[1:] + [len(u["text"])])]
            rem_ru = u.get("rem", "")
            rem_en = en_p[0][1] if rem_ru else ""
            body_en, body_ru = en_p[1:] if rem_ru else en_p, ru_p[1:] if rem_ru else ru_p
            for lst, ps, body, rem, name in ((rows_ru, ru_p, body_ru, rem_ru, u["label"]), (rows, en_p, body_en, rem_en, name_en)):
                lang = "ru" if lst is rows_ru else "en"
                first = True
                for kind, t in ps:
                    if kind == "N":
                        add(lst, a, n, "NARRATOR", spoken(t, lang))
                    else:
                        add(lst, a, n, SPK[code], t.strip())
            for lang, body, rem, name in (("ru", body_ru, rem_ru, u["label"]), ("en", body_en, rem_en, name_en)):
                items = [{"dir": t} if kind == "N" else {"t": t} for kind, t in body]
                blocks[lang].append({"part": a, "type": "speech", "who": code, "name": name if k == "speech" else "", "rem": rem, "items": items})
            en_text = " ".join(t for _, t in (en_p[1:] if rem_ru else en_p)).replace(" ,", ",")
            T_EN[a].append((f"{name_en}{' ' + rem_en if rem_en else ''}. " if k == "speech" else "") + en_text)
        else:
            txt_en = re.sub(r"\s*//\s*", "\n", line) if k == "epi" else line
            txt_ru = u["text"]
            for lang, lst, t in (("en", rows, txt_en), ("ru", rows_ru, txt_ru)):
                voice = re.sub(r"\s*\n\s*", " ", t)
                add(lst, a, n, "NARRATOR", spoken(voice, lang, scene=k in ("scene",)))
                typ = {"epi": "epi", "head": "head", "act": "act", "scene": "scene", "dir": "dir", "cast": "cast", "note": "note", "together": "dir"}[k]
                blocks[lang].append({"part": a, "type": typ, "t": t})
            T_EN[a].append({"epi": txt_en, "head": "§ " + line, "act": "§ " + line, "scene": "§ " + line, "dir": line if line.startswith("(") else f"({line})",
                            "cast": line, "note": line, "together": line}[k])
# the Russian rows are made in the same loop; they must match the English ones one for one
assert [(r["part"], r["paragraph"], r["speaker"]) for r in rows] == [(r["part"], r["paragraph"], r["speaker"]) for r in rows_ru]


def dump(o, f):
    json.dump(o, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


# ---- scenes: where each picture starts
scenes = [{"id": unit_row[(s["part"], s["unit"])], "art": s["art"]} for s in plan]
scenes.sort(key=lambda x: x["id"])
ids = [s["id"] for s in scenes]
assert len(ids) == len(set(ids)), "two scenes start on the same row"

dump(T_EN, "translation_en.json")
dump(scenes, "scenes.json")
dump(rows, f"{P}_voice_script.json")
dump(rows_ru, f"{P}_voice_script_ru.json")
dump(blocks, "drama.json")
with open(f"{P}_voice_script.md", "w", encoding="utf-8") as f:
    cur = None
    for r in rows:
        if r["part"] != cur:
            cur = r["part"]; f.write(f"\n## Act {cur}\n\n")
        f.write(f"**{r['speaker']}**: {r['text']}\n\n")

used = {r["speaker"] for r in rows + rows_ru}
assert used <= set(VOICES), used - set(VOICES)
for fn in ("voices_gemini_en.json", "voices_gemini.json"):
    have = json.load(open(fn, encoding="utf-8")) if os.path.exists(fn) else {}
    new = {k: {"voice": VOICES[k][0], "style": VOICES[k][1]} for k in VOICES if k not in have}
    if new or not have:
        dump({**have, **new}, fn)
        print(fn, "written" if not have else f"added {list(new)}")
    else:
        print(fn, "kept as it is")

seen, lines = set(), []
for f in sorted(glob.glob("tr/gloss_*.txt")):
    for l in open(f, encoding="utf-8").read().split("\n"):
        if "|" in l and l.split("|")[0].strip().lower() not in seen:
            seen.add(l.split("|")[0].strip().lower()); lines.append(l.strip())
open("glossary_all.txt", "w", encoding="utf-8").write("\n".join(lines) + "\n")

W = r"[^\W\d_]+(?:[-’'][^\W\d_]+)*"
words = lambda s: len(re.findall(W, s))
we = {a: sum(words(r["text"]) for r in rows if r["part"] == a) for a in PARTS}
wr = {a: sum(words(r["text"]) for r in rows_ru if r["part"] == a) for a in PARTS}
print("rows", len(rows), len(rows_ru), "| spoken words RU", sum(wr.values()), "EN", sum(we.values()), "| about", round(sum(we.values()) / 150), "min | scenes", len(scenes),
      "| pictures", len({s["art"] for s in scenes}), "| gloss", len(lines))
cum = 0
for a in PARTS:
    cum += we[a]
    print(f"  Act {a:>3}  RU {wr[a]:5}  EN {we[a]:5}  {we[a] / 150:5.1f} min   cumulative {cum / 150:6.1f}")
cw, cumw = 0, {}
for r in rows:
    cumw[r["id"]] = cw; cw += words(r["text"])
marks = [cumw[s["id"]] for s in scenes] + [cw]
if scenes:
    mins = [(s["art"], round((b - a) / 150, 1)) for s, a, b in zip(scenes, marks, marks[1:])]
    print("longest scenes:", sorted(mins, key=lambda m: -m[1])[:8], "; shortest:", sorted(mins, key=lambda m: m[1])[:5], "; average", round(sum(m for _, m in mins) / len(mins), 2))
# scene table for planning
if "--table" in sys.argv:
    for a in PARTS:
        ks = sorted(k for (p, k) in scene_unit if p == a and isinstance(k, int))
        for k in ks:
            n0 = scene_unit[(a, k)]
            n1 = scene_unit[(a, k + 1)] if (a, k + 1) in scene_unit else len(by[a]) + 1
            w = sum(words(r["text"]) for r in rows if r["part"] == a and n0 <= r["paragraph"] < n1)
            print(f"{a} sc{k:>2}: units {n0}-{n1 - 1}  {w / 150:4.1f} min")
