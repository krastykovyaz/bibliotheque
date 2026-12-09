#!/usr/bin/env python3
"""raw/rvb_NN.html (rvb.ru, F. M. Dostoevsky, «Двойник» = Complete Works in 15 vols, Nauka, Leningrad 1988, vol. 1, pp. 147-294: the text of the 1866 revision)
-> source_clean.json: 13 parts (chapters), each a list of paragraphs, exactly as published (a paragraph cut by a page break is joined; page numbers, italics marks
and footnote links dropped). Plain scan errors are repaired through fixes.json (list of [wrong, right]); every fix is printed.
raw/ws_*.wiki (ru.wikisource.org) is a second copy, used by compare.py to find scan errors."""
import html, json, re
ROM = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII"]
norm = lambda s: re.sub(r"[^\w]", "", s.replace("ё", "е").lower())
FIXES = json.load(open("fixes.json", encoding="utf-8"))
parts, applied = [], []
for n, r in enumerate(ROM, 1):
    d = open(f"raw/rvb_{n:02d}.html", encoding="utf-8").read()
    d = d[d.index("</h2>"):d.index("Начало нижней навигации")]
    paras = []
    wk = open(f"raw/ws_{r}.wiki", encoding="utf-8").read().split('<section begin="main" />')[1]
    wstarts = {norm(re.sub(r"\s+", " ", re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]|<[^>]*>|''|\{\{[^}]*\}\}", lambda m: m.group(1) or "", p)).strip())[:25] for p in wk.split("\n") if p.strip()}
    d = re.sub(r"<br\s*/?>", " ", d)
    d = d.replace('<div align="center"><p>', "<p>")      # the door plate of the doctor
    last = None                                     # kind of the previous block
    for m in re.finditer(r'<(p|div)(?: class="([^"]*)")?[^>]*>(.*?)</(?:p|div)>', d, flags=re.S):
        tag, cls, t = m.group(1), m.group(2) or "", m.group(3)
        if tag == "div" and cls not in ("poem", "adressee", "signature"):
            continue                                # page numbers, advertising
        t = html.unescape(re.sub(r"<[^>]*>", "", t)).replace("\xa0", " ")
        t = re.sub(r"\s+", " ", t).strip()
        if not t:
            continue
        if cls == "poem":                           # verse quoted inside a paragraph: stays in it
            paras[-1] += " " + t
        elif last == "poem" and "continuation" in cls:
            paras[-1] += " " + t
        elif "continuation" in cls and norm(t)[:25] not in wstarts and last not in ("adressee", "signature"):
            paras[-1] += " " + t
        elif last == "p" and cls not in ("adressee", "signature") and re.match(r"[а-яё]", t) and not re.search(r"[.!?…»:]\s*$", paras[-1]):
            paras[-1] += " " + t                    # a paragraph cut by a page break where the site did not mark the continuation
        else:
            paras.append(t)
        last = cls if cls in ("poem", "adressee", "signature") else "p"
    out = []
    for p in paras:
        for f, t in FIXES:
            if f in p:
                p = p.replace(f, t); applied.append((r, f, t))
        p = re.sub(r"(?:\s*\.){6,}\s*$", "", p)           # a printed row of dots after the last words of a chapter
        out.append(p)
    parts.append({"part": r, "paragraphs": out})
for a in applied:
    print("fix", a)
bad = [(x["part"], p[:60]) for x in parts for p in x["paragraphs"] if re.search(r"[<>{}\[\]]|&\w+;|\d{3}\b", p)]
print("suspicious:", bad)
json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
W = lambda s: len(re.findall(r"[^\W\d_]+(?:[-’'][^\W\d_]+)*", s))
print([len(x["paragraphs"]) for x in parts], [sum(W(p) for p in x["paragraphs"]) for x in parts], sum(W(p) for x in parts for p in x["paragraphs"]), "words")
