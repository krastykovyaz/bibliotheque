#!/usr/bin/env python3
"""raw/pg47935.txt (Project Gutenberg #47935, Turgenev, Fathers and Sons, tr. C. J. Hogarth, Dent/Dutton 1921) -> raw/en_paras.json {chapter: [paragraphs]} and raw/en_notes.json (translator's footnotes).
Only mechanical changes: line breaks joined, _italics_ markers removed, footnote marks [n] removed (the notes are kept apart)."""
import json, re
t = open("raw/pg47935.txt", encoding="utf-8").read().replace("\r", "")
t = t[t.index("\n#/\n"):t.index("*** END OF")]
blocks = [b for b in re.split(r"\n\s*\n", t) if b.strip()]
paras, notes, cur = {}, {}, None
for b in blocks:
    s = " ".join(x.strip() for x in b.strip().split("\n"))
    if re.fullmatch(r"[IVXL]+", s) and "\n" not in b.strip():
        cur = s; paras[cur] = []; notes[cur] = []; continue
    if cur is None: continue
    if re.match(r"\[\d+\] ", s):
        notes[cur].append(s); continue
    if notes[cur] and not re.match(r"\[\d+\]", s) and False: pass
    s = re.sub(r"\[\d+\]", "", s).replace("_", "")
    s = re.sub(r"\s+", " ", s).strip()
    if s: paras[cur].append(s)
json.dump(paras, open("raw/en_paras.json", "w"), ensure_ascii=False, indent=1)
json.dump(notes, open("raw/en_notes.json", "w"), ensure_ascii=False, indent=1)
print(len(paras), [len(v) for v in paras.values()], sum(len(p.split()) for v in paras.values() for p in v))
