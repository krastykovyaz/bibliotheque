#!/usr/bin/env python3
"""raw/pg1938.txt (Project Gutenberg #1938, Tolstoy, Resurrection, tr. Louise Maude, Dodd, Mead 1900) -> raw/en_paras.json {"1.I": [paragraphs]}, raw/en_titles.json (Maude's chapter titles),
raw/en_notes.json (the translator's bracketed explanations, removed from the text). Mechanical changes only: line breaks joined, _italics_ marks dropped, "--" -> em dash,
bracketed translator's glosses cut out of the text, the transcriber's notes and the Gutenberg wrapper dropped, the translator's preface left out."""
import json, re
t = open("raw/pg1938.txt", encoding="utf-8").read().replace("\r", "")
t = t[t.index("\nCHAPTER I.\n"):t.index("*** END OF")]
t = re.sub(r"\[Transcriber’s Note:.*?\]", "", t, flags=re.S)
t = re.sub(r"\n\s*END OF BOOK I+\.\s*\n", "\n\n", t)
blocks = [b for b in re.split(r"\n\s*\n", t) if b.strip()]
book, paras, titles, notes, cur, breaks = 1, {}, {}, {}, None, []
i = 0
while i < len(blocks):
    s = " ".join(x.strip() for x in blocks[i].strip().split("\n"))
    if s in ("BOOK II.", "BOOK III."):
        book = 2 if s == "BOOK II." else 3; i += 1; continue
    m = re.fullmatch(r"CHAPTER ([IVXL]+)\.", s)
    if m:
        cur = f"{book}.{m.group(1)}"; paras[cur] = []; notes[cur] = []
        titles[cur] = " ".join(x.strip() for x in blocks[i + 1].strip().split("\n")); i += 2; continue
    if re.fullmatch(r"[\s*]+", s): breaks.append(cur); i += 1; continue
    s = s.replace("_", "").replace("--", "—")
    s = re.sub(r"\s+", " ", s).strip()
    paras[cur].append(s); i += 1
# Maude prints no epigraphs. Tolstoy's four Gospel epigraphs of Part One are added in front of 1.I (Matt. 18:21-22 in Maude's own wording from Book III ch. XXVIII, the rest from the King James Bible), see FIXES notes
EPI = ["Matt. 18:21-22. Then came Peter and said to him, How oft shall my brother offend me and I forgive him? Until seven times? Jesus saith unto him, I say not unto thee until seven times, but until seventy times seven.",
       "Matt. 7:3. And why beholdest thou the mote that is in thy brother’s eye, but considerest not the beam that is in thine own eye?",
       "John 8:7. He that is without sin among you, let him first cast a stone at her.",
       "Luke 6:40. The disciple is not above his master: but every one that is perfect shall be as his master."]
paras["1.I"] = EPI + paras["1.I"]
# bracketed glosses: [..] spanning one paragraph (a few run on; the opening and the closing bracket are in the same paragraph or neighbours)
for ch, ps in paras.items():
    for j, p in enumerate(ps):
        for m in re.findall(r"\s?\[[^\[\]]*\]", p): notes[ch].append(m.strip())
        ps[j] = re.sub(r"\s?\[[^\[\]]*\]", "", p)
        if "[" in ps[j] or "]" in ps[j]: print("BRACKET LEFT", ch, j, ps[j][:80])
json.dump(paras, open("raw/en_paras.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(titles, open("raw/en_titles.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump({k: v for k, v in notes.items() if v}, open("raw/en_notes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(paras), sum(len(v) for v in paras.values()), "paragraphs", sum(len(p.split()) for v in paras.values() for p in v), "words; breaks", breaks, "notes", sum(len(v) for v in notes.values()))
