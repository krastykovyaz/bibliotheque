#!/usr/bin/env python3
"""raw/ws/<part>.<chapter>.wiki (ru.wikisource.org, «Воскресение (Толстой)», text of the Komarov library / Collected Works in 8 volumes)
-> source_clean.json: [{"part": "1.I", "paragraphs": [...]}] 129 chapters (59 + 42 + 28), keys part.chapter.
Mechanical changes only: wiki markup and html removed, editors' footnotes (<ref>, Russian renderings of French) removed, section-break dot lines and
the "Конец" lines dropped, the epigraph of Part One kept apart (raw/epigraph_part1.txt) and the author's date line kept as the last paragraph.
Then FIXES (list in raw/source_fixes.json)."""
import json, re, os, html
KEYS = [f"1.{r}" for r in []]
def R(n):
    s = ''
    for a, b in [(100,'C'),(90,'XC'),(50,'L'),(40,'XL'),(10,'X'),(9,'IX'),(5,'V'),(4,'IV'),(1,'I')]:
        while n >= a: s += b; n -= a
    return s
KEYS = [f"{p}.{R(c)}" for p, n in ((1,59),(2,42),(3,28)) for c in range(1, n+1)]
out, epi, stats = [], "", {"refs": 0, "breaks": 0}
for k in KEYS:
    t = open(f"raw/ws/{k}.wiki", encoding="utf-8").read()
    t = t.replace("\r", "")
    t = re.sub(r"\{\{Отексте.*?\n\}\}", "", t, flags=re.S)
    if k == "1.I":
        m = re.search(r"\{\|.*?\n\|\}", t, flags=re.S)
        epi = re.sub(r"<[^>]+>|\{\||\|\}|\|width=40%\||^\|$", "", m.group(0), flags=re.M).replace("''", "").strip()
        t = t.replace(m.group(0), "")
    stats["refs"] += len(re.findall(r"<ref>.*?</ref>", t, flags=re.S))
    t = re.sub(r"<ref>.*?</ref>", "", t, flags=re.S)
    t = re.sub(r"\[\[Категория:.*", "", t).replace("__NOEDITSECTION__", "")
    t = re.sub(r"\{\{примечания\}\}|<references\s*/>", "", t)
    t = re.sub(r"^==.*?==\s*$", "", t, flags=re.M)
    # break markers and the end lines
    stats["breaks"] += len(re.findall(r"\.{20,}", t))
    t = re.sub(r"<br\s*/>\s*<div[^>]*>\{\{razr\|<big>'''\.+'''</big>\}\}</div>\s*<br\s*/>", "", t)
    t = re.sub(r"<div[^>]*>(?:<big>)?\{\{razr\|(?:<big>)?'*Конец[^}]*\}\}(?:</big>)?</div>", "", t)
    t = re.sub(r"<br\s*/>", "\n", t)
    t = re.sub(r"</?div[^>]*>|</?big>", "\n\n", t)
    paras = []
    for b in re.split(r"\n\s*\n", t):
        b = " ".join(x.strip() for x in b.split("\n"))
        b = re.sub(r"'''(.*?)'''", r"\1", b); b = re.sub(r"''(.*?)''", r"\1", b)
        b = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", b)
        b = html.unescape(b).replace("\xa0", " ")
        stats["stress"] = stats.get("stress", 0) + b.count("\u0301"); b = b.replace("\u0301", "")   # Wikisource stress marks (editorial) removed
        b = re.sub(r"\s+", " ", b).strip()
        if b: paras.append(b)
    out.append({"part": k, "paragraphs": paras})
# Tolstoy's four Gospel epigraphs of Part One go in front of chapter 1.I as their own paragraphs
out[0]["paragraphs"] = [re.sub(r"\s+", " ", e).strip() for e in epi.split("\n\n")] + out[0]["paragraphs"]
FIXES = json.load(open("raw/source_fixes.json", encoding="utf-8")) if os.path.exists("raw/source_fixes.json") else []
for ch, a, b in FIXES:
    p = next(x for x in out if x["part"] == ch)
    hit = [n for n, t in enumerate(p["paragraphs"]) if a in t]
    assert len(hit) == 1, (ch, a, hit)
    p["paragraphs"][hit[0]] = p["paragraphs"][hit[0]].replace(a, b)
open("raw/epigraph_part1.txt", "w", encoding="utf-8").write(epi)
json.dump(out, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(stats, len(out), "chapters", sum(len(x["paragraphs"]) for x in out), "paragraphs", sum(len(p.split()) for x in out for p in x["paragraphs"]), "words")
for x in out:
    for p in x["paragraphs"]:
        if re.search(r"[{}<>|\[\]]|''", p): print("MARKUP?", x["part"], p[:100])
