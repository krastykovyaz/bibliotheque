#!/usr/bin/env python3
"""The Enchanted Wanderer: from source_clean.json (the Russian) and tr/0*.txt (the English: "== I" opens a chapter; one line per paragraph, in the order of the Russian;
every line is a row of |TAG| segments; a line with several segments is followed by "#RU anchor ¦ anchor", the exact opening words of the Russian pieces 2, 3, ...)
and art_meta_*.json (the scenes: name, part, para) writes translation_en.json, scenes.json, the English and the Russian voice scripts and (only when missing or incomplete)
the Gemini voice tables. The Russian text is only cut into rows, never changed. Hand-set voices in voices_gemini*.json are never overwritten: a speaker already there keeps its entry."""
import glob, json, os, re, sys
sys.dont_write_bytecode = True

P = "The_Enchanted_Wanderer"
ALIAS = {"DEMONS": "DEMON", "OLD_TATAR": "TATARS", "VILLAGER": "PEASANT", "SON": "NATASHA_SON"}
V = {  # voice, style
    "NARRATOR": ("Iapetus", "educated gentleman on a steamer, calm, ironic, unhurried; slightly amused"),
    "FLYAGIN": ("Algenib", "a huge, simple, shrewd and devout old monk telling his life aloud: bluff, warm, humorous, unhurried storytelling, sudden pathos; gravelly bass"),
    "PHILOSOPHER": ("Puck", "ironic, clever traveller with political jokes"),
    "MERCHANT": ("Orus", "solid, pious, slightly pompous merchant"),
    "PASSENGER": ("Achird", "curious passenger asking questions"),
    "FILARET": ("Rasalgethi", "elderly metropolitan, solemn, weighty"),
    "SERGIUS": ("Umbriel", "old saint, gentle and solemn, soft"),
    "DEMON": ("Fenrir", "proud, commanding, sinister"),
    "SHADES": ("Sadachbia", "plaintive chorus of souls, moaning"),
    "PRIEST": ("Zubenelgenubi", "timid, drunken little village priest"),
    "GROOM": ("Alnilam", "rough riding-school grooms"),
    "RAREY": ("Enceladus", "English horse-tamer with a foreign accent, fussy"),
    "MONK": ("Umbriel", "old monk, weepy, almost womanly voice"),
    "COUNT": ("Algieba", "elderly lordly count, kindly and abrupt"),
    "PEASANT": ("Sadaltager", "hefty plain-spoken peasant"),
    "FOOTMAN": ("Puck", "young footman"),
    "MAID": ("Despina", "young maid, shrill and quick"),
    "GYPSY": ("Charon", "cunning gypsy horse-dealer, smooth and laughing"),
    "CROWD": ("Alnilam", "crowd, loud and mixed"),
    "CLERK": ("Schedar", "sly clerk, dry"),
    "OFFICIAL": ("Orus", "huge tearful official, big voice"),
    "DOCTOR": ("Schedar", "dry, sardonic doctor"),
    "VOICE": ("Umbriel", "ethereal voice in a dream, calling"),
    "LADY": ("Vindemiatrix", "young woman, tearful, then lively"),
    "OFFICER": ("Sadachbia", "young uhlan officer, dashing, careless"),
    "MASTER": ("Alnilam", "middle-aged master, curt"),
    "ACQUAINTANCE": ("Achird", "shrewd middle-aged man explaining the horse fair"),
    "DZHANGAR": ("Algieba", "old Tatar khan, staid, broken Russian"),
    "BAKSHEY": ("Puck", "fat Tatar horse-breeder, loud, broken Russian"),
    "CHEPKUN": ("Alnilam", "lean Tatar horse-breeder, broken Russian"),
    "TATARS": ("Enceladus", "Tatars together, broken Russian"),
    "SAVAKIREI": ("Fenrir", "stocky Tatar champion, proud, broken Russian"),
    "ILYA": ("Rasalgethi", "old village priest, kindly, then stern"),
    "MISSIONARY": ("Schedar", "clerical missionary, preaching tone"),
    "GOD": ("Rasalgethi", "solemn, vast"),
    "KHIVAN": ("Enceladus", "sly, threatening stranger with an accent"),
    "CHUVASH": ("Zubenelgenubi", "simple talkative herdsman, broken Russian"),
    "FISHERMAN": ("Achird", "joking fisherman"),
    "PRINCE": ("Charon", "ironic, impulsive, theatrical nobleman of forty, bantering; softer when moved"),
    "MAGNETISER": ("Fenrir", "ruined nobleman, theatrical, drunkard, grand phrases"),
    "NATASHA_SON": ("Zephyr", "small child"),
    "TALL_GYPSY": ("Algieba", "smooth wheedling gypsy host"),
    "VASILY": ("Rasalgethi", "old gypsy choir master, dignified and shrewd"),
    "GYPSIES": ("Alnilam", "gypsy choir and voices together"),
    "GRUSHA": ("Callirrhoe", "young gypsy singer, proud, passionate; later distraught"),
    "HUSSAR": ("Sadaltager", "dashing hussar captain"),
    "PRINCESS": ("Vindemiatrix", "calm, kind, wise, gently ironic woman of thirty"),
    "NURSE": ("Laomedeia", "old talkative grumbling nurse"),
    "BEEKEEPER": ("Umbriel", "very old forest beekeeper, mumbling"),
    "OLD_MAN": ("Zubenelgenubi", "old peasant"),
    "OLD_WOMAN": ("Erinome", "little old woman"),
    "COLONEL": ("Orus", "bluff colonel, Suvorov manner, 'Lord have mercy'"),
    "ELDER": ("Rasalgethi", "old elder, quiet and authoritative"),
    "DIOMID": ("Achird", "sly practical bell-ringer monk"),
    "SYSOY": ("Umbriel", "very old blind schemamonk"),
    "GERONTY": ("Sadaltager", "well-read monk"),
}
SPEC = {}
EN = {}
meta = []
for f in sorted(glob.glob("art_meta_*.json"), key=lambda f: f):
    meta += json.load(open(f, encoding="utf-8"))
ROM = [x["part"] for x in json.load(open("source_clean.json", encoding="utf-8"))]
meta.sort(key=lambda m: (ROM.index(m["part"]), m["para"]))
source = json.load(open("source_clean.json", encoding="utf-8"))
SRC = {x["part"]: x["paragraphs"] for x in source}
TAG = re.compile(r"\|([A-Z][A-Z_]*)\|")

T, rows, ru = {}, [], []
for f in sorted(glob.glob("tr/0*.txt")):
    part, items = None, []
    for line in open(f, encoding="utf-8").read().split("\n"):
        if not line.strip():
            continue
        if line.startswith("== "):
            part = line[3:].strip(); T[part] = []; items.append([part, []]); continue
        if line.startswith("#RU "):
            items[-1][1][-1]["ru"] = line[4:]; continue
        items[-1][1].append({"line": line})
    for part, paras in items:
        assert len(paras) == len(SRC[part]), (part, len(paras), len(SRC[part]))
        for n, (p, r) in enumerate(zip(paras, SRC[part]), 1):
            bits = TAG.split(p["line"])
            tags = [ALIAS.get(t, t) for t in bits[1::2]]
            texts = [t.strip() for t in bits[2::2]]
            if len(tags) > 1:
                anchors = [a.strip() for a in p["ru"].split("¦")]
                assert len(anchors) == len(tags) - 1, (part, n)
                at = [0]
                for a in anchors:
                    assert r.count(a) == 1, (part, n, a)
                    at.append(r.index(a))
                assert at == sorted(at), (part, n)
                rus = [r[a:b] for a, b in zip(at, at[1:] + [len(r)])]
            else:
                rus = [r]
            assert "".join(rus) == r
            seg = []
            for t, e, u in zip(tags, texts, rus):
                if seg and seg[-1][0] == t:
                    seg[-1][1] += " " + e; seg[-1][2] += u
                else:
                    seg.append([t, e, u])
            T[part].append(" ".join(s[1] for s in seg))
            for t, e, u in seg:
                rows.append({"id": len(rows) + 1, "part": part, "paragraph": n, "speaker": t, "text": e})
                ru.append({"id": len(ru) + 1, "part": part, "paragraph": n, "speaker": t, "text": u.strip()})
assert list(T) == ROM, list(T)
for x in source:
    assert len(T[x["part"]]) == len(x["paragraphs"])
for e, r in zip(rows, ru):
    assert e["speaker"] == r["speaker"] and e["part"] == r["part"] and e["paragraph"] == r["paragraph"]
    assert any(c.isalnum() for c in e["text"]) and any(c.isalnum() for c in r["text"]), (e["id"], e["text"][:30], r["text"][:30])
norm = lambda s: "".join(s.split())
for x in source:
    assert norm("".join(r["text"] for r in ru if r["part"] == x["part"])) == norm("".join(x["paragraphs"])), x["part"]

first = {}
for r in rows:
    first.setdefault((r["part"], r["paragraph"]), r["id"])
scenes = [{"id": first[(m["part"], m["para"])], "art": m["name"]} for m in meta]
assert [s["id"] for s in scenes] == sorted(s["id"] for s in scenes) and len({s["id"] for s in scenes}) == len(scenes)
for p in ROM:
    assert any(m["part"] == p and m["para"] == 1 for m in meta), p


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

used = {r["speaker"] for r in rows}
assert used <= set(V), used - set(V)
for fn in ("voices_gemini_en.json", "voices_gemini.json"):
    have = json.load(open(fn, encoding="utf-8")) if os.path.exists(fn) else {}
    new = {k: {"voice": V[k][0], "style": V[k][1]} for k in V if k in used and k not in have}
    if new or not have:
        dump({**have, **new}, fn)
        print(fn, "written" if not have else f"added {list(new)}")
    else:
        print(fn, "kept as it is")

W = r"[^\W\d_]+(?:[-’'][^\W\d_]+)*"
words = lambda s: len(re.findall(W, s))
we = {k: sum(words(p) for p in T[k]) for k in ROM}
wr = {x["part"]: sum(words(p) for p in x["paragraphs"]) for x in source}
print("RU words", sum(wr.values()), "| EN words", sum(we.values()), "| about", round(sum(we.values()) / 150), "min at 150 wpm | paragraphs", sum(map(len, T.values())),
      "| rows", len(rows), len(ru), "| scenes", len(scenes), "| pictures", len({s["art"] for s in scenes}))
cum = 0
for k in ROM:
    cum += we[k]
    print(f"  {k:>5}  RU {wr[k]:5}  EN {we[k]:5}  {we[k] / 150:5.1f} min   cumulative {cum / 150:6.1f} min")
cw, cumw = 0, {}
for r in rows:
    cumw[r["id"]] = cw; cw += words(r["text"])
marks = [cumw[s["id"]] for s in scenes] + [cw]
mins = [(s["art"], round((b - a) / 150, 1)) for s, a, b in zip(scenes, marks, marks[1:])]
print("longest scene:", max(mins, key=lambda m: m[1]), "; shortest:", min(mins, key=lambda m: m[1]))
spk = {}
for r in rows:
    spk[r["speaker"]] = spk.get(r["speaker"], 0) + 1
print("speakers:", dict(sorted(spk.items(), key=lambda kv: -kv[1])))
