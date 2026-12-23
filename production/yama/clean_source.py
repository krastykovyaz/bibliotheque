#!/usr/bin/env python3
"""raw/ws/<part>.<chapter>.wiki (ru.wikisource.org "Яма (Куприн)", raw wikitext; text of the 1958 Collected Works vol. 5 via lib.ru) -> source_clean.json
(38 chapters, keys "1.I".."3.IX"). Mechanical changes only: wiki markup, page template, categories removed; verse blocks of 4+ lines keep one line per paragraph,
shorter ones are joined into one paragraph; no-break spaces -> spaces. The author's dedication (absent from wikisource, present in lib.ru) is added as the first
paragraph of 1.I. Obvious scan errors fixed: FIXES (listed in source_fixes.json)."""
import glob, json, re, os
RV = {"I":1,"V":5,"X":10,**{str(i):i for i in range(10)}}
def rn(s):
    t=0
    for i,c in enumerate(s): t += -RV[c] if i+1<len(s) and RV[s[i+1]]>RV[c] else RV[c]
    return t
files = sorted(glob.glob("raw/ws/*.wiki"), key=lambda f: tuple(rn(x) for x in os.path.basename(f)[:-5].split(".")))
assert len(files) == 38
DEDIC = "Знаю, что многие найдут эту повесть безнравственной и неприличной, тем не менее от всего сердца посвящаю ее матерям и юношеству. А. К."
FIXES = json.load(open("fixes_list.json", encoding="utf-8")) if os.path.exists("fixes_list.json") else []
if os.path.exists("review/ru_fixes_accepted.json"): FIXES += json.load(open("review/ru_fixes_accepted.json", encoding="utf-8"))   # found by the second readers
src = []
for f in files:
    key = os.path.basename(f)[:-5]
    t = open(f, encoding="utf-8").read().replace("\xa0", " ").replace("\r", "")
    t = re.sub(r"^\{\{Отексте.*?\n\}\}\n", "", t, count=1, flags=re.S)
    t = re.split(r"\n\[\[Категория:", t)[0]
    t = re.sub(r"</?div[^>]*>", "\n", t)
    t = t.replace("'''", "").replace("''", "")
    def poem(m):
        body = m.group(1)
        lines = [re.sub(r"\s*<br\s*/?>\s*", " ", l).strip() for l in body.split("\n") if l.strip()]
        return "\n\n" + ("\n\n".join(lines) if len(lines) >= 4 else " ".join(lines)) + "\n\n"
    t = re.sub(r"<poem>(.*?)</poem>", poem, t, flags=re.S)
    t = re.sub(r"<br\s*/?>", " ", t)
    assert "<" not in t and "{{" not in t and "[[" not in t, (key, re.findall(r"<[^>]*>|\{\{[^}]*|\[\[[^\]]*", t)[:3])
    paras = [re.sub(r"\s+", " ", x).strip() for x in re.split(r"\n+", t)]
    paras = [x for x in paras if x and x != "----"]
    if key == "1.I": paras.insert(0, DEDIC)
    src.append({"part": key, "paragraphs": paras})
log = []
for ch, old, new in FIXES:
    x = next(x for x in src if x["part"] == ch)
    hit = [i for i, p in enumerate(x["paragraphs"]) if old in p]
    assert len(hit) == 1 and x["paragraphs"][hit[0]].count(old) == 1, (ch, old, hit)
    x["paragraphs"][hit[0]] = x["paragraphs"][hit[0]].replace(old, new)
    log.append([ch, hit[0], old, new])
json.dump(src, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(log, open("source_fixes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
w = sum(len(p.split()) for x in src for p in x["paragraphs"])
print(len(src), "chapters", sum(len(x["paragraphs"]) for x in src), "paragraphs", w, "words", len(log), "fixes")
