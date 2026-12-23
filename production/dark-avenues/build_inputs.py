#!/usr/bin/env python3
"""Dark Avenues: from source_clean.json (the Russian) and tr/NN_slug.txt (the English, format in STYLE.md) writes translation_en.json, scenes.json (+ scenes_meta.json),
glossary_raw.json, Dark_Avenues_voice_script.json (EN) and Dark_Avenues_voice_script_ru.json (RU, the same cuts, text unchanged), the .md script and (only what is missing)
voices_gemini_en.json / voices_gemini.json. Hand-set voices that are already in the tables are never overwritten.
Scene thinning: the translators marked about 250 pictures; a scene is kept when at least MIN_WORDS English words lie between it and the last kept scene (a story always starts one)."""
import json, os, re, sys
sys.dont_write_bytecode = True
import split, trparse
from stories import STORIES

P = "Dark_Avenues"
MIN_WORDS = int(os.environ.get("MIN_SCENE_WORDS", "400"))
NARR_VOICE = "Sulafat"
MALE = ["Charon", "Fenrir", "Orus", "Rasalgethi", "Algieba", "Achird", "Alnilam", "Iapetus", "Umbriel", "Enceladus", "Sadaltager", "Zubenelgenubi", "Puck", "Schedar"]
FEMALE = ["Aoede", "Kore", "Leda", "Despina", "Gacrux", "Vindemiatrix", "Callirrhoe", "Laomedeia", "Autonoe", "Erinome", "Achernar", "Pulcherrima"]


def dump(o, f):
    json.dump(o, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


src = trparse.load_source()
W = r"[^\W\d_]+(?:[-’'][^\W\d_]+)*"
words = lambda s: len(re.findall(W, s))

T, rows, ru_rows, scenes_all, meta, gloss = {}, [], [], [], {}, []
story_speakers = {}                      # part -> {code: (name, gender, count)}
used_names = {}                          # NAME -> part that first used it
key_of = {}                              # (part, code) -> speaker key
for s in STORIES:
    part = s["part"]
    path = f"tr/{s['file']}.txt"
    r = trparse.parse_file(path, src)
    assert not r["errors"], (path, r["errors"][:5])
    assert r["part"] == part, (path, r["part"])
    sp = r["speakers"]
    for code, (name, g) in sp.items():
        key = name if name not in used_names else f"{name} ({s['en']})"
        used_names.setdefault(name, part)
        key_of[(part, code)] = key
    key_of[(part, "N")] = "NARRATOR"
    story_speakers[part] = {c: [n, g, 0] for c, (n, g) in sp.items()}
    gloss += [(t, e, part) for t, e in r["glossary"]]
    T[part] = [p["en"] for p in r["paragraphs"]]
    for n, p in enumerate(r["paragraphs"], 1):
        if p["pieces"] is None:                                   # a section mark: no row
            continue
        ps_ru = p["ru_pieces"]
        for k, ((en, code), (ru, kind)) in enumerate(zip(p["pieces"], ps_ru), 1):
            if code is None:
                if kind == "S" and p.get("para_sp"):
                    idx = sum(1 for _, kk in ps_ru[:k - 1] if kk == "S")
                    code = p["para_sp"][idx % len(p["para_sp"])]
                else:
                    code = "N"
            key = key_of[(part, code)]
            if code != "N":
                story_speakers[part][code][2] += 1
            spk = key if k == 1 else f"{key} {k}"
            rows.append({"id": len(rows) + 1, "part": part, "paragraph": n, "speaker": spk, "text": en})
            ru_rows.append({"id": len(ru_rows) + 1, "part": part, "paragraph": n, "speaker": spk, "text": ru})
        if p["scene"]:
            first = next(x["id"] for x in rows if x["part"] == part and x["paragraph"] == n)
            scenes_all.append({"id": first, "art": p["scene"][0], "part": part})
            meta[p["scene"][0]] = {"alt": p["scene"][1], "part": part}
    assert len(rows) == len(ru_rows)

# scene thinning
cum, c = {}, 0
for r in rows:
    cum[r["id"]] = c; c += words(r["text"])
total = c
scenes, last, last_part = [], None, None
for sc in scenes_all:
    if sc["part"] != last_part or last is None or cum[sc["id"]] - cum[last["id"]] >= MIN_WORDS:
        scenes.append(sc); last = sc; last_part = sc["part"]
dropped = [s["art"] for s in scenes_all if s not in scenes]
meta = {k: v for k, v in meta.items() if k in {s["art"] for s in scenes}}
scenes = [{"id": s["id"], "art": s["art"]} for s in scenes]
assert [s["id"] for s in scenes] == sorted(s["id"] for s in scenes) and len({s["art"] for s in scenes}) == len(scenes)

dump(T, "translation_en.json")
dump(scenes, "scenes.json")
dump(meta, "scenes_meta.json")
dump([{"term": t, "text": e, "part": p} for t, e, p in gloss], "glossary_raw.json")
dump(rows, f"{P}_voice_script.json")
dump(ru_rows, f"{P}_voice_script_ru.json")
with open(f"{P}_voice_script.md", "w", encoding="utf-8") as f:
    cur = None
    for r in rows:
        if r["part"] != cur:
            cur = r["part"]; f.write(f"\n## {cur}\n\n")
        f.write(f"**{r['speaker']}**: {r['text']}\n\n")

# voice tables
used = {r["speaker"] for r in rows}
base = lambda s: re.sub(r" \d+$", "", s)
voice_of = {"NARRATOR": NARR_VOICE}
for s in STORIES:
    part = s["part"]; taken = {NARR_VOICE}
    for code, (name, g, cnt) in sorted(story_speakers[part].items(), key=lambda kv: -kv[1][2]):
        key = key_of[(part, code)]
        if key in voice_of:
            taken.add(voice_of[key]); continue
        pool = MALE if g == "m" else FEMALE
        i0 = (s["n"] * 3 + len(taken)) % len(pool)
        v = next(pool[(i0 + j) % len(pool)] for j in range(len(pool)) if pool[(i0 + j) % len(pool)] not in taken)
        voice_of[key] = v; taken.add(v)
order = list(voice_of)
for fn in ("voices_gemini_en.json", "voices_gemini.json"):
    have = json.load(open(fn, encoding="utf-8")) if os.path.exists(fn) else {}
    new = {k: {"voice": voice_of[base(k)], "style": ""} for k in sorted(used, key=lambda x: (order.index(base(x)), x)) if k not in have}
    if new or not have:
        dump({**have, **new}, fn); print(fn, "written" if not have else f"added {len(new)} speakers")
    else:
        print(fn, "kept as it is")

# statistics
src_words = {x["part"]: sum(words(p) for p in x["paragraphs"] if not p.startswith("§ ")) for x in src.values()}
en_words = {k: sum(words(p) for p in v if not p.startswith("§ ")) for k, v in T.items()}
print("RU words", sum(src_words.values()), "| EN words", sum(en_words.values()), "| about", round(sum(en_words.values()) / 150), "min at 150 wpm | rows", len(rows),
      "| speakers", len(used), "| scenes", len(scenes), f"(of {len(scenes_all)} marked; dropped {len(dropped)})")
cumw = 0
for s in STORIES:
    cumw += en_words[s["part"]]
    n_sc = sum(1 for x in scenes if next(r for r in rows if r["id"] == x["id"])["part"] == s["part"])
    print(f"  {s['part']:>6} {s['en'][:26]:26} RU {src_words[s['part']]:5} EN {en_words[s['part']]:5} {en_words[s['part']] / 150:5.1f} min  scenes {n_sc:2}  cum {cumw / 150:6.1f}")
marks = [cum[s["id"]] for s in scenes] + [total]
mins = [round((b - a) / 150, 1) for a, b in zip(marks, marks[1:])]
print("scene minutes: min", min(mins), "max", max(mins), "mean", round(sum(mins) / len(mins), 1), "| over 4.5 min:", sum(1 for m in mins if m > 4.5))
