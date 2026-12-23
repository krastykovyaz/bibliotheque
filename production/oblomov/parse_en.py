#!/usr/bin/env python3
"""raw/pg54700.txt (Project Gutenberg #54700, Goncharov, Oblomov, translated by C. J. Hogarth, George Allen & Unwin, London, 1915) -> raw/en_paras.json {"1": [paragraphs]} (one stream per Part; Hogarth's
own chapters are marked in raw/en_chapters.json: index of the first paragraph of each of his chapters) and raw/en_notes.json (the translator's footnotes, kept apart).
Only mechanical changes: line breaks joined, _italics_ marks removed, the footnote asterisks and footnote blocks cut out of the text, double spaces collapsed."""
import json, re
t = open("raw/pg54700.txt", encoding="utf-8").read().replace("\r", "")
t = t[t.index("\nPART I\n"):t.index("*** END OF")]
blocks = [b for b in re.split(r"\n\s*\n", t) if b.strip()]
paras, chap, notes = {}, {}, []
part = 0; cur = None
for b in blocks:
    s = " ".join(x.strip() for x in b.strip().split("\n"))
    m = re.fullmatch(r"PART (I|II|III|IV)", s)
    if m: part = {"I": 1, "II": 2, "III": 3, "IV": 4}[m.group(1)]; paras[part] = []; chap[part] = []; continue
    if re.fullmatch(r"[IVXL]+", s) and part: chap[part].append(len(paras[part])); continue
    if re.fullmatch(r"\*{5}", s):                       # a row of five asterisks between sections (Hogarth's break mark)
        notes.append({"part": part, "after_paragraph": len(paras[part]), "note": "[row of asterisks: section break in Hogarth]"}); continue
    if re.match(r"^\*{1,3}\s", b.strip()):              # a footnote block
        notes.append({"part": part, "after_paragraph": len(paras[part]), "note": re.sub(r"\s+", " ", s.lstrip("* "))}); continue
    s = s.replace("_", "")
    s = re.sub(r"\s\*{1,3}(?=\s|$|[,.;:!?”’)])", "", s)         # footnote marks in the text
    s = re.sub(r"\s+", " ", s).strip()
    if s: paras[part].append(s)
json.dump({str(k): v for k, v in paras.items()}, open("raw/en_paras.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump({str(k): v for k, v in chap.items()}, open("raw/en_chapters.json", "w"))
json.dump(notes, open("raw/en_notes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for k, v in paras.items(): print("Part", k, len(v), "paragraphs", sum(len(p.split()) for p in v), "words", len(chap[k]), "Hogarth chapters")
print(len(notes), "footnotes")
bad = [p[:80] for v in paras.values() for p in v if "*" in p or re.search(r"\[|\]", p)]
print(bad[:10])
