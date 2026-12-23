#!/usr/bin/env python3
"""raw/pg28054.txt (Project Gutenberg #28054, Dostoevsky, The Brothers Karamazov, translated by Constance Garnett) -> raw/en_paras.json {"1.I": [paragraphs]}, raw/en_titles.json (Garnett's book and chapter titles),
raw/en_notes.json (her 9 numbered footnotes). Keys: <book number 1-12 | E for the Epilogue>.<chapter numeral>. Only mechanical changes: line breaks joined, _italics_ marks removed, footnote markers [n] cut out (the notes kept apart), double spaces collapsed."""
import json, re
t = open("raw/pg28054.txt", encoding="utf-8").read().replace("\r", "")
a = re.search(r"\nPART I\s+Book I\.[^\n]*\s+Chapter I\.", t).start()
t0 = t[a:t.index("\nTHE END")]
fn = {}
for m in re.finditer(r"^ \[(\d+)\] (.*?)(?=\n \[\d+\]|\Z)", t[t.index("\nFOOTNOTES"):t.index("*** END")], flags=re.S | re.M):
    fn[m.group(1)] = re.sub(r"\s+", " ", m.group(2)).strip()
RB = {"I": 1, "II": 2, "III": 3, "IV": 4, "V": 5, "VI": 6, "VII": 7, "VIII": 8, "IX": 9, "X": 10, "XI": 11, "XII": 12}
paras, notes, titles, book, cur = {}, {}, {"books": {}, "chapters": {}}, None, None
blocks = [b for b in re.split(r"\n\s*\n", t0) if b.strip()]
i = 0
while i < len(blocks):
    s = " ".join(x.strip() for x in blocks[i].strip().split("\n")); i += 1
    if re.fullmatch(r"PART (I|II|III|IV)", s): continue
    m = re.fullmatch(r"Book ([IVX]+)\. (.*)", s)
    if m: book = str(RB[m.group(1)]); titles["books"][book] = m.group(2); continue
    if s == "EPILOGUE": book = "E"; titles["books"]["E"] = "Epilogue"; continue
    m = re.fullmatch(r"Chapter ([IVXL]+)\.\s*(.*)", s)
    if m:
        cur = f"{book}.{m.group(1)}"; paras[cur] = []; notes[cur] = []
        title = m.group(2)
        if not title: title = " ".join(x.strip() for x in blocks[i].strip().split("\n")); i += 1   # title in the following block
        titles["chapters"][cur] = title; continue
    if cur is None: continue
    head = re.match(r"^(_\([a-i]\)_|\(_[a-i]_\)|_\([a-i]\))\s+_?(.*?)_?$", s) or re.fullmatch(r"(BIOGRAPHICAL NOTES)", s)
    s = s.replace("_", "")
    if head: s = "§ " + ("Biographical Notes" if s == "BIOGRAPHICAL NOTES" else s)
    for n in re.findall(r"\[(\d+)\]", s): notes[cur].append([n, fn[n]])
    s = re.sub(r"\[\d+\]", "", s)
    s = re.sub(r"\s+", " ", s).strip()
    if s: paras[cur].append(s)
# Book VI: Garnett cuts the book differently (her Chapter I carries the beginning of Zosima's life, a-b; her Chapter II is c-d; Chapter III e-i), the Russian chapters are
# 6.I = the guests and the elder's talk, 6.II = the life (Biographical notes, a-d), 6.III = the teachings (e-i). Her paragraph "Notes of the Life of the deceased Priest and Monk ..."
# is the Russian chapter title of 6.II. The English paragraphs are re-sorted into the Russian chapters; no word is changed.
a = paras["6.I"]; j = next(i for i, x in enumerate(a) if x.startswith("Notes of the Life of the deceased Priest"))
titles["chapters"]["6.II"] = a[j].rstrip(".").replace("taken from his own words by Alexey Fyodorovitch Karamazov", "taken from his own words by Alexey Fyodorovitch Karamazov")
paras["6.II"] = a[j + 1:] + paras["6.II"]; paras["6.I"] = a[:j]
titles["chapters"]["6.III"] = "From the Conversations and Exhortations of Father Zossima"
paras = {("0.I" if False else k): v for k, v in paras.items()}
paras = {"0.I": [], **paras}; titles["chapters"]["0.I"] = "From the Author"; titles["books"]["0"] = "From the Author"
json.dump(paras, open("raw/en_paras.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(notes, open("raw/en_notes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(titles, open("raw/en_titles.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(paras), "chapters", sum(len(v) for v in paras.values()), "paragraphs", sum(len(p.split()) for v in paras.values() for p in v), "words", sum(len(v) for v in notes.values()), "notes", len(fn), "footnotes")
