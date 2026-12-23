#!/usr/bin/env python3
"""raw/pg2554.txt (Project Gutenberg #2554, Dostoevsky, Crime and Punishment, tr. Constance Garnett) -> raw/en_paras.json {chapter: [paragraphs]} (keys as in source_clean.json: "1.I".."6.VIII","E.I","E.II")
and raw/en_notes.json (the translator's three footnotes). Only mechanical changes: line breaks joined, _italics_ marks removed, "--" -> em dash, [*] note marks removed (notes kept apart),
Garnett's translator's preface left out (it is not part of the novel), the "*****" breaks kept as "§ * * *" paragraphs (the aligner and readers decide which stay, see apply_review.py)."""
import json, re
t = open("raw/pg2554.txt", encoding="utf-8").read().replace("\r", "")
t = t[t.index("\nPART I\n", t.index("*** START") + 3000):t.index("*** END OF")]
blocks = [b for b in re.split(r"\n\s*\n", t) if b.strip()]
ROM = {"I": 1, "II": 2, "III": 3, "IV": 4, "V": 5, "VI": 6, "VII": 7, "VIII": 8}
paras, notes, part, cur = {}, [], None, None
for b in blocks:
    s = " ".join(x.strip() for x in b.strip().split("\n"))
    m = re.fullmatch(r"PART ([IVX]+)", s)
    if m: part = str(["", "I", "II", "III", "IV", "V", "VI"].index(m.group(1))); continue
    if s == "EPILOGUE": part = "E"; continue
    m = re.fullmatch(r"CHAPTER ([IVX]+)", s)
    if m or (part == "E" and s in ("I", "II")):
        cur = f"{part}.{m.group(1) if m else s}"; paras[cur] = []; continue
    if cur is None: continue
    if s.startswith("[*]"): notes.append([cur, s]); continue
    if re.fullmatch(r"\*{3,}", s): s = "§ * * *"
    else:
        s = s.replace("[*]", "").replace("_", "").replace("--", "—")
        s = re.sub(r"\s+", " ", s).strip()
    if s: paras[cur].append(s)
KEEP_BREAK = {"1.VI", "4.III"}      # the chapters where the Russian text has the same break (a line of dots)
dropped = []
for k in paras:
    if k not in KEEP_BREAK:
        for i, p in enumerate(paras[k]):
            if p.startswith("§"): dropped.append([k, i])
        paras[k] = [p for p in paras[k] if not p.startswith("§")]
json.dump(dropped, open("raw/en_dropped_breaks.json", "w"))
json.dump(paras, open("raw/en_paras.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(notes, open("raw/en_notes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(paras), [len(v) for v in paras.values()], sum(len(p.split()) for v in paras.values() for p in v), "words;", len(notes), "notes")
