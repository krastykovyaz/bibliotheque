#!/usr/bin/env python3
"""raw/pg4706.txt (Project Gutenberg #4706, Guerney 1922) -> raw/en_paras.json {"1.I": [paragraphs]}, raw/en_notes.json (translator's footnotes, left out of the text).
Left out: introduction, translator's note, title matter, footnote blocks '[n] ...' and their markers; _italics_ marks dropped; line breaks joined."""
import re, json
lines = open("raw/pg4706.txt", encoding="utf-8").read().replace("\r", "").split("\n")
a = next(i for i, l in enumerate(lines) if l.strip() == "PART ONE" and i > 200)
b = next(i for i, l in enumerate(lines) if l.strip() == "THE END")
body = "\n".join(lines[a:b])
RV = {"I": 1, "V": 5, "X": 10}
def rn(s):
    t = 0
    for i, c in enumerate(s): t += -RV[c] if i + 1 < len(s) and RV[s[i + 1]] > RV[c] else RV[c]
    return t
part = 0; key = None; out = {}; notes = {}
blocks = re.split(r"\n\s*\n", body)
for blk in blocks:
    t = blk.strip()
    if not t: continue
    m = re.fullmatch(r"PART (ONE|TWO|THREE)", t)
    if m: part = {"ONE": 1, "TWO": 2, "THREE": 3}[m.group(1)]; continue
    m = re.fullmatch(r"CHAPTER ([IVX]+)\.?", re.sub(r"\s+", " ", t))
    if m: key = f"{part}.{m.group(1)}"; out[key] = []; continue
    if key is None: continue
    txt = re.sub(r"\s*\n\s*", " ", t)
    m = re.match(r"\[(\d+)\] (.*)", txt)
    if m: notes.setdefault(key, []).append(m.group(2)); continue
    out[key].append(txt)
for k in out:
    out[k] = [re.sub(r"\[\d+\]", "", re.sub(r"(?<![A-Za-z0-9])_|_(?![A-Za-z0-9])", "", p)) for p in out[k]]
out["1.I"].insert(0, "I know that many will find this novel immoral and indecent; nevertheless, I dedicate it with all my heart to MOTHERS AND YOUTHS—A. K.")   # author's dedication (front matter of the Gutenberg file)
json.dump(out, open("raw/en_paras.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(notes, open("raw/en_notes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
ru = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
tw = tr = 0
for k in ru:
    e = out.get(k, []); w = sum(len(p.split()) for p in e); r = sum(len(p.split()) for p in ru[k]); tw += w; tr += r
    print(k, len(e), len(ru[k]), w, r, round(w / r, 2))
print(tw, tr, sum(len(v) for v in notes.values()), "notes")
