#!/usr/bin/env python3
"""raw/pg1081.txt (Project Gutenberg #1081, Gogol, Dead Souls, tr. D. J. Hogarth; Part I and the surviving chapters of Part II)
-> raw/en_paras.json {chapter: [paragraphs]} and raw/en_notes.json (translator's footnotes by number).
Chapter keys: "I".."XI" (Part I), "2.I".."2.IV", "2.V" (Hogarth's Part II chapter IV is cut at his [hiatus] line: its second half is the surviving
last chapter, wikisource "Одна из последних глав"). Only mechanical changes: line breaks joined, _italics_ marks and footnote marks [n] removed, '--' -> em dash;
the translator's bracketed remarks about gaps in the Russian manuscript are kept as separate '§ ' lines."""
import json, re
t = open("raw/pg1081.txt", encoding="utf-8").read().replace("\r", "")
body = t[t.index("\nPART I\n"):t.index("\nFOOTNOTES:\n")]
foot = t[t.index("\nFOOTNOTES:\n"):t.index("*** END OF")]
notes = {int(n): re.sub(r"\s+", " ", x).strip() for n, x in re.findall(r"\[Footnote (\d+): (.*?)\]\s*(?=\n\n\[Footnote|\n*\Z|\n\n\*\*\*)", foot + "\n\n[Footnote 999: x]", flags=re.S) if int(n) != 999}
blocks = [b for b in re.split(r"\n\s*\n", body) if b.strip()]
paras, order, cur, part = {}, [], None, 1
for b in blocks:
    s = " ".join(x.strip() for x in b.strip().split("\n"))
    if s == "PART I": part = 1; continue
    if s == "PART II": part = 2; continue
    m = re.fullmatch(r"CHAPTER ([IVXL]+)", s)
    if m:
        cur = m.group(1) if part == 1 else "2." + m.group(1); paras[cur] = []; continue
    if re.fullmatch(r"\*+", s) or re.fullmatch(r"\d{4}\.", s):
        if re.fullmatch(r"\d{4}\.", s): paras[cur].append("§ " + s)
        continue
    if re.fullmatch(r"\[(?:Here|At this point)[^\]]*\]", s):
        paras[cur].append("§ " + s); continue
    s = re.sub(r"\s?\[\d+\]", "", s).replace("_", "")
    s = s.replace("--", "—")
    s = re.sub(r"\s+", " ", s).strip()
    if s: paras[cur].append(s)
# split Hogarth's II.IV at the hiatus
p4 = paras["2.IV"]; k = next(i for i, x in enumerate(p4) if x.startswith("§ [Here there occurs a hiatus"))
paras["2.V"] = p4[k + 1:]; paras["2.IV"] = p4[:k + 1]
json.dump(paras, open("raw/en_paras.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(notes, open("raw/en_notes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print({k: len(v) for k, v in paras.items()}, sum(len(p.split()) for v in paras.values() for p in v), "words", len(notes), "notes")
