#!/usr/bin/env python3
"""raw/wikisource_1915_yo.txt (Russian Wikisource, 1915 Collected Works, vol. 2, modern orthography) -> source_clean.json.
Page numbers are removed, paragraphs split by a page break are joined, verse lines are kept apart with a newline."""
import json, re

s = open("raw/wikisource_1915_yo.txt", encoding="utf-8").read()
s = s[s.index("]АНТОНОВСКИЕ ЯБЛОКИ") + 1:]
s = s[s.index("\n") + 1:re.search(r"1900\s+г\.", s).start()].replace("\u200e", "")

lines = []
for raw in s.split("\n"):
    cont = bool(re.match(r"\s*\[\d+\]", raw))
    t = re.sub(r"\[\d+\]", "", raw).strip()
    if not t:
        continue
    if cont and lines and not re.fullmatch(r"[IV]+", t):
        lines[-1] += " " + t
    else:
        lines.append(t)

# obvious errors of the transcription, checked against the old-orthography transcription of the same edition
FIXES = [("Что{ ж", "Что ж"), ("споконъ веку", "спокон веку"), ("На сливании все", "На сливаньи все"), ("зимой в воске", "зимой в возке"),
         # the next two stand in both transcriptions; read as misprints (the later editions have the corrected form)
         ("помчишься но лесу", "помчишься по лесу"), ("играя, глазами", "играя глазами")]
VERSE = [("Пора, пора седлать проворного донца", "И звонкий рог за плечи перекинуть! —"),
         ("На сумерки буен ветер загулял,", "Широки мои ворота растворял —"),
         ("Широки мои ворота растворял,", "Белым снегом путь-дорогу заметал…")]

parts, used = [], set()
for t in lines:
    t = re.sub(r"[ \t\xa0]+", " ", t)
    if re.fullmatch(r"[IV]+", t):
        parts.append({"part": t, "paragraphs": []})
        continue
    for a, b in FIXES:
        if a in t:
            t = t.replace(a, b); used.add(a)
    p = parts[-1]["paragraphs"]
    if p and (p[-1], t) in VERSE:
        p[-1] += "\n" + t
    else:
        p.append(t)
assert used == {a for a, _ in FIXES}, set(a for a, _ in FIXES) - used
assert [x["part"] for x in parts] == ["I", "II", "III", "IV"]
json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
if __name__ == "__main__":
    for x in parts:
        print(x["part"], len(x["paragraphs"]), "paragraphs", sum(len(p.split()) for p in x["paragraphs"]), "words")
    for x in parts:
        for i, p in enumerate(x["paragraphs"]):
            print(x["part"], i, p[:60].replace("\n", " / "))
