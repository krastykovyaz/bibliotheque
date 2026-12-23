#!/usr/bin/env python3
"""raw/pg7307.txt (Project Gutenberg #7307, 'The Precipice', translator unknown, 'condensed from the original') -> raw/en_paras.json
{"I".."XXXVII": [paragraphs]} (the translator's chapters) and raw/en_sents.json (flat list of sentences with global id, chapter, paragraph).
Only mechanical changes: line breaks joined, _italic_ marks removed, '--' -> em dash, the '* * *' section marks of the file dropped (listed in raw/en_marks.json).
The Gutenberg preface (an introduction about Goncharov, not part of the novel) is left out."""
import json, re
t = open("raw/pg7307.txt", encoding="utf-8").read().replace("\r", "")
body = t[t.index("\nCHAPTER I\n"):t.index("*** END OF")]
paras, cur, marks = {}, None, []
for b in re.split(r"\n\s*\n", body):
    s = " ".join(x.strip() for x in b.strip().split("\n")).strip()
    if not s: continue
    m = re.fullmatch(r"CHAPTER ([IVXL]+)", s)
    if m: cur = m.group(1); paras[cur] = []; continue
    if re.fullmatch(r"(\*\s*)+", s): marks.append([cur, len(paras[cur])]); continue
    s = s.replace("_", "").replace("--", "—").replace("{", "").replace("}", "")
    s = re.sub(r"\s+", " ", s)
    paras[cur].append(s)
json.dump(paras, open("raw/en_paras.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(marks, open("raw/en_marks.json", "w"), indent=0)
END = r"[.!?…]+[”’\"')]*"
def split_sents(p):
    out, last = [], 0
    for m in re.finditer(END + r"(?=\s+[“‘\"'A-Z0-9(—])", p):
        out.append(p[last:m.end()].strip()); last = m.end()
    if p[last:].strip(): out.append(p[last:].strip())
    return out
sents, gp = [], 0
for ch, ps in paras.items():
    for k, p in enumerate(ps):
        for s in split_sents(p):
            sents.append({"id": len(sents), "ch": ch, "par": k, "gpar": gp, "text": s})
        gp += 1
json.dump(sents, open("raw/en_sents.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(paras), "chapters,", sum(len(v) for v in paras.values()), "paragraphs,", len(sents), "sentences,", sum(len(p.split()) for v in paras.values() for p in v), "words;", len(marks), "marks")
