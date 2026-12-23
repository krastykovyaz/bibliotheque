#!/usr/bin/env python3
"""raw/ws/<part>.<chapter>.wiki (ru.wikisource.org, «Анна Каренина (Толстой)», text of the Nauka 1970 edition via FEB) -> source_clean.json:
[{"part": "1.I", "paragraphs": [...]}] 239 chapters in 8 parts, keys part.chapter. Mechanical changes only: wiki markup removed, language templates unwrapped,
editors' footnotes (<ref>, Russian renderings of French/German/English) removed, "Смерть"/"Конец" ornaments dropped, stress marks removed, the epigraph added in front of 1.I.
Then FIXES (raw/source_fixes.json)."""
import json, re, os, html
def R(n):
    s = ''
    for a, b in [(100,'C'),(90,'XC'),(50,'L'),(40,'XL'),(10,'X'),(9,'IX'),(5,'V'),(4,'IV'),(1,'I')]:
        while n >= a: s += b; n -= a
    return s
KEYS = [f"{p}.{R(c)}" for p, n in ((1,34),(2,35),(3,32),(4,23),(5,33),(6,32),(7,31),(8,19)) for c in range(1, n+1)]
EPIGRAPH = "Мне отмщение, и аз воздам."
out, stats = [], {"refs": 0, "stress": 0}
for k in KEYS:
    t = open(f"raw/ws/{k}.wiki", encoding="utf-8").read().replace("\r", "")
    t = re.sub(r"<noinclude>.*?</noinclude>", "", t, flags=re.S)
    stats["refs"] += len(re.findall(r"<ref[^>]*>.*?</ref>", t, flags=re.S))
    t = re.sub(r"<ref[^>]*/>", "", t); t = re.sub(r"<ref[^>]*>.*?</ref>", "", t, flags=re.S)
    t = re.sub(r"=== ?Примечания ?===|<references\s*/>|\{\{СодержаниеБН\}\}", "", t)
    t = re.sub(r"<div style=\"text-align: ?center;\">\{\{Razr\|[^}]*\}\}</div>", "", t, flags=re.I)
    t = re.sub(r"\{\{right\|(.*?)\}\}", r"\1", t)
    t = re.sub(r"\{\{poemx1\|\|(.*?)\|\}\}", r"\1", t, flags=re.S)
    for _ in range(3):
        t = re.sub(r"\{\{lang(?:-\w+)?\|(?:\w+\|)?([^{}]*)\}\}", r"\1", t)
    t = re.sub(r"<br\s*/?>", "\n", t)
    t = re.sub(r"</?div[^>]*>|</?poem>", "\n\n", t)
    paras = []
    for b in re.split(r"\n\s*\n", t):
        b = " ".join(x.strip() for x in b.split("\n"))
        b = re.sub(r"'''(.*?)'''", r"\1", b); b = re.sub(r"''(.*?)''", r"\1", b)
        b = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", b)
        b = html.unescape(b).replace("\xa0", " ")
        stats["stress"] += b.count("\u0301"); b = b.replace("\u0301", "")
        b = re.sub(r"\s+", " ", b).strip()
        if b: paras.append(b)
    out.append({"part": k, "paragraphs": paras})
out[0]["paragraphs"] = [EPIGRAPH] + out[0]["paragraphs"]
FIXES = json.load(open("raw/source_fixes.json", encoding="utf-8")) if os.path.exists("raw/source_fixes.json") else []
for ch, a, b in FIXES:
    p = next(x for x in out if x["part"] == ch)
    hit = [n for n, t in enumerate(p["paragraphs"]) if a in t]
    assert len(hit) == 1, (ch, a, hit)
    p["paragraphs"][hit[0]] = p["paragraphs"][hit[0]].replace(a, b)
json.dump(out, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(stats, len(out), "chapters", sum(len(x["paragraphs"]) for x in out), "paragraphs", sum(len(p.split()) for x in out for p in x["paragraphs"]), "words")
for x in out:
    for p in x["paragraphs"]:
        if re.search(r"[{}<>|\[\]]|''", p): print("MARKUP?", x["part"], p[:100])
