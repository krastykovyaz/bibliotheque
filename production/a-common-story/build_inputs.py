#!/usr/bin/env python3
"""A Common Story: the translation (tr/en_<chapter>.py, the complete novel, paragraph for paragraph),
source_clean.json, the voice script, voices and the scene list -> book.json. Inline <<SPEAKER>> and @@SCENE key@@ markers are removed from the text."""
import json, re, sys, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, "tr"); sys.path.insert(0, ".")
from pic_merge import M
KEYS = ["p1c%d" % i for i in range(1, 7)] + ["p2c%d" % i for i in range(1, 7)] + ["epi"]
RU = json.load(open("paras_chapters.json", encoding="utf-8"))
TAG = re.compile(r"<<([^>]+)>>"); SC = re.compile(r"@@SCENE (\w+)@@")
def _roman(n):
    out = ""
    for v, r in ((50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")):
        while n >= v: out += r; n -= v
    return out
ROMAN = [_roman(i) for i in range(1, 61)]
def clean(t): return re.sub(r"\s+", " ", SC.sub("", TAG.sub("", t))).strip()

def pieces(t):
    out, spk, pos = [], "NARRATOR", 0
    for m in TAG.finditer(t):
        out.append((spk, t[pos:m.start()])); spk = m.group(1); pos = m.end()
    out.append((spk, t[pos:]))
    res = []
    for s, x in out:
        x = re.sub(r"\s+", " ", x).strip()
        if not x: continue
        if res and res[-1][0] == s: res[-1] = (s, res[-1][1] + " " + x)
        else: res.append((s, x))
    return res

def chunks(x, lim=200):
    if len(x.split()) <= lim: return [x]
    sents = re.split(r"(?<=[.!?])\s+(?=[A-Z“\"‘'])", x)
    out, cur = [], []
    for s_ in sents:
        cur.append(s_)
        if sum(len(t.split()) for t in cur) >= 130: out.append(" ".join(cur)); cur = []
    if cur:
        if out and sum(len(t.split()) for t in cur) < 50: out[-1] += " " + " ".join(cur)
        else: out.append(" ".join(cur))
    return out

CORE = {"NARRATOR": ("bm_george", .95), "ALEXANDER": ("bm_daniel", 1.04), "PYOTR": ("bm_fable", .90), "ANNA": ("bf_isabella", .90),
        "YEVSEY": ("bm_lewis", .86), "AGRAFENA": ("bf_emma", 1.12), "LIZAVETA": ("bf_isabella", 1.0), "NADENKA": ("bf_emma", 1.0),
        "SOFYA": ("bf_emma", 1.06), "YULIA": ("bf_isabella", 1.05), "COUNT": ("bm_lewis", 1.0), "SURKOV": ("bm_lewis", 1.1), "POSPELOV": ("bm_lewis", .95)}
VOICES = dict(CORE)
parts, T, S, rows, scenes, glossary, pics = [], {}, {}, [], [], [], {}
nid = 0; pending = None
for k in KEYS:
    m = __import__("en_" + k)
    for tag, v in m.NEW_VOICES.items(): VOICES.setdefault(tag, tuple(v))
    for term, d in m.GLOSS:
        if term.lower() not in {g[0].lower() for g in glossary}: glossary.append((term, d))
    for p, d in m.PICS.items(): pics.setdefault(M(p), d)
    ru, EN, BR = RU[k], dict(m.EN), dict(getattr(m, "BRIDGE", {}))
    if k == "p1c1":                      # paragraph 0 is the editors' note on the source text: left out, its scene marker moves to paragraph 1
        EN[1] = SC.search(EN[0]).group(0) + " " + EN[1]; del EN[0]
        ru = ru[1:]; EN = {i - 1: v for i, v in EN.items()}; m_sections = [(max(0, s[0] - 1),) + tuple(s[1:]) for s in m.SECTIONS]
    else: m_sections = list(m.SECTIONS)
    n = len(ru)
    for si, sec in enumerate(m_sections):
        a = sec[0]; b = m_sections[si + 1][0] if si + 1 < len(m_sections) else n + 1
        pn = ROMAN[len(parts)]; parts.append((pn, sec[1], sec[2], M(sec[3])))
        T[pn], S[pn] = [], []
        for i in range(a, b):
            if i in BR:
                S[pn].append(BR[i][0]); items = [(BR[i][1])]
                items += [EN[i]] if i in EN and i < n else []
                srcs = [None] + ([ru[i]] if i in EN and i < n else [])
            elif i in EN: items = [EN[i]]; srcs = [ru[i]]
            else: continue
            for it, src in zip(items, srcs):
                if src is not None: S[pn].append(src)
                T[pn].append(clean(it))
                segs = SC.split(it)            # [text, key, text, key, text ...]
                chunk_list = [(None, segs[0])] + [(segs[j], segs[j + 1]) for j in range(1, len(segs), 2)]
                for key, txt in chunk_list:
                    if key: pending = M(key)
                    first = True
                    for spk, x in pieces(txt):
                        for y in (chunks(x) if spk == "NARRATOR" else [x]):
                            nid += 1; rows.append({"id": nid, "part": pn, "paragraph": len(T[pn]), "speaker": spk, "text": y})
                            if pending: scenes.append({"id": nid, "art": pending}); pending = None
assert not pending
speakers = {r["speaker"] for r in rows}
assert speakers <= set(VOICES), speakers - set(VOICES)
assert all(sc["art"] in pics for sc in scenes), [sc for sc in scenes if sc["art"] not in pics]
assert all(p[3] in pics for p in parts)
json.dump(T, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump([{"part": p, "paragraphs": S[p], "other_blocks": []} for p, *_ in parts], open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(rows, open("A_Common_Story_voice_script.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
NAMES = {p: n for p, n, _, _ in parts}
with open("A_Common_Story_voice_script.md", "w", encoding="utf-8") as f:
    cur = None
    for r in rows:
        if r["part"] != cur: cur = r["part"]; f.write(f"\n## {cur} · {NAMES[cur]}\n\n")
        f.write(f"**{r['speaker']}**: {r['text']}\n\n")
json.dump({k: {"voice": v[0], "speed": v[1], "lang": "en-gb"} for k, v in VOICES.items() if k in speakers}, open("voices_kokoro.json", "w"), indent=1)
B = json.load(open("book.json", encoding="utf-8")) if os.path.exists("book.json") else {}
B.update({"parts": [p for p, *_ in parts], "names": NAMES, "art": {p: a for p, _, _, a in parts}, "scenes": scenes,
          "glossary": glossary[:14], "art_pool_keys": sorted(pics)})
B.setdefault("ru", {})["names"] = {p: r for p, _, r, _ in parts}
B["art_desc"] = pics
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
wc = {r["id"]: len(r["text"].split()) for r in rows}
pm = {}
for r in rows: pm[r["part"]] = pm.get(r["part"], 0) + wc[r["id"]]
print(len(rows), "rows,", sum(wc.values()), "words =", round(sum(wc.values()) / 150 / 60, 2), "h;", len(scenes), "scenes,", len({s["art"] for s in scenes}), "pictures")
print({p: round(w / 150) for p, w in pm.items()})
print(sorted(speakers))
ids = [x["id"] for x in scenes] + [rows[-1]["id"] + 1]
mins = [sum(w for i, w in wc.items() if a <= i < b) / 150 for a, b in zip(ids, ids[1:])]
print("scene minutes: min %.1f max %.1f mean %.1f" % (min(mins), max(mins), sum(mins) / len(mins)))
