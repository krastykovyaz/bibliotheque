#!/usr/bin/env python3
"""raw/il1..il7.html (ilibrary.ru/text/480, from the Russian Virtual Library edition) -> source_clean.json. The epigraphs are "§ " paragraphs
(the epigraph, then its source); the verse epigraph of chapter I keeps its lines. The one obvious scanning error is fixed here (FIXES);
the editor's footnotes (translations of the French) are left out. epigraphs.json lists which "§ " paragraphs are source lines."""
import html, json, re

FIXES = [("Германца", "Германна"), ("*** ского", "***ского")]          # chapter VI, first paragraph
# the French epigraph of chapter II is a dialogue: ilibrary dropped the two dashes that the academy edition (feb-web.ru) has
DASHES = ("Il paraît", "Que voulez-vous")
parts = ["I", "II", "III", "IV", "V", "VI", "VII"]


def clean(s):
    s = re.sub(r"<sup>.*?</sup>", "", s, flags=re.S)
    s = re.sub(r"<[^>]+>", "", s)
    s = html.unescape(s).replace("\x97", "—").replace("\x96", "–").replace("\x85", "…")
    s = re.sub(r"[ \t\r\n]+", " ", s.replace("\xa0", " ")).strip()
    for a, b in FIXES:
        s = s.replace(a, b)
    return s


out, sources = [], []
for i, p in enumerate(parts, 1):
    t = open(f"raw/il{i}.html", encoding="cp1251").read()
    t = re.sub(r"<script.*?</script>", "", t, flags=re.S)
    t = t[t.index('<div id="text"'):]
    t = t[:min(x for x in (t.find('<div class="fns"'), t.find("<iframe")) if x > 0)]
    paras = []
    for m in re.finditer(r'<div class="epigraf">(.*?)</div><br clear=all>|<z>(.*?)</z>', t, re.S):
        if m.group(1) is None:
            paras.append(clean(m.group(2)))
            continue
        body = m.group(1)
        lines = []
        for z in re.findall(r"<z>(.*?)</z>", body, re.S):
            vs = re.findall(r"<v[^>]*>(.*?)</v>", z, re.S)
            lines.append("\n".join(map(clean, vs)) if vs else clean(z))
        if not lines:               # chapter IV: ilibrary has the line without markup and without the date that heads it
            lines = ["7 Mai 18**", clean(re.sub(r'<div class="epigraf_source">.*?</div>', "", body, flags=re.S))]
        lines = ["— " + x if x.startswith(DASHES) else x for x in lines]
        paras.append("§ " + "\n".join(lines))
        src = re.search(r'<div class="epigraf_source">(.*?)</div>', body, re.S)
        if src:
            paras.append("§ " + clean(src.group(1)))
            sources.append([p, len(paras)])
    out.append({"part": p, "paragraphs": paras})

json.dump(out, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(sources, open("epigraphs.json", "w"))
print({x["part"]: len(x["paragraphs"]) for x in out}, "| words", sum(len(q.replace("§ ", "").split()) for x in out for q in x["paragraphs"]))
