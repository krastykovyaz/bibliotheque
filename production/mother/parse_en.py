#!/usr/bin/env python3
"""raw/en.txt (Project Gutenberg #3783, D. Appleton 1907/1911) -> en_chapters.json: [{"part":"1","chapter":"I","paragraphs":[...]}] (hard-wrapped lines joined,
illustration tags and the Gutenberg licence cut off; nothing else changed)."""
import json, re
t = open("raw/en.txt", encoding="utf-8").read()
t = t[t.index("*** START"):t.index("*** END")]
t = re.sub(r"\[Illustration:.*?\]", "", t, flags=re.S)
chs, part, cur = [], None, None
for blk in re.split(r"\n\s*\n", t):
    b = re.sub(r"\s*\n\s*", " ", blk).strip()
    if not b:
        continue
    if re.fullmatch(r"PART (I|II)", b):
        part = "1" if b == "PART I" else "2"; cur = None; continue
    m = re.fullmatch(r"CHAPTER ([IVXL]+)", b)
    if m:
        cur = {"part": part, "chapter": m.group(1), "paragraphs": []}; chs.append(cur); continue
    if cur is not None:
        cur["paragraphs"].append(b)
json.dump(chs, open("en_chapters.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(chs), [len(c["paragraphs"]) for c in chs], sum(len(p.split()) for c in chs for p in c["paragraphs"]))
