#!/usr/bin/env python3
"""raw/pg2638.txt (Project Gutenberg #2638, Dostoevsky, The Idiot, translated by Eva Martin) -> raw/en_paras.json {"1.I": [paragraphs]} and raw/en_notes.json (the translator's bracketed notes).
Only mechanical changes: line breaks joined, _italics_ markers removed, bracketed translator notes [..] cut out of the text (kept apart), double spaces collapsed."""
import json, re
t = open("raw/pg2638.txt", encoding="utf-8").read().replace("\r", "")
t = t[t.index("\nPART I\n\n\nI.\n"):t.index("*** END OF")]
paras, notes, part, cur = {}, {}, 0, None
blocks = [b for b in re.split(r"\n\s*\n", t) if b.strip()]
for b in blocks:
    s = " ".join(x.strip() for x in b.strip().split("\n"))
    m = re.fullmatch(r"PART (I|II|III|IV)", s)
    if m: part = {"I": 1, "II": 2, "III": 3, "IV": 4}[m.group(1)]; continue
    m = re.fullmatch(r"([IVXL]+)\.", s)
    if m: cur = f"{part}.{m.group(1)}"; paras[cur] = []; notes[cur] = []; continue
    if cur is None: continue
    s = s.replace("_", "")
    for n in re.findall(r"\[([^\]]*)\]", s): notes[cur].append(n)
    s = re.sub(r"\s*\[[^\]]*\]", "", s)
    s = re.sub(r"\s+", " ", s).strip()
    if s: paras[cur].append(s)
json.dump(paras, open("raw/en_paras.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(notes, open("raw/en_notes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(paras), sum(len(v) for v in paras.values()), "paragraphs", sum(len(p.split()) for v in paras.values() for p in v), "words", sum(len(v) for v in notes.values()), "notes")
