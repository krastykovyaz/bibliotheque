#!/usr/bin/env python3
"""raw/lib_u.html (az.lib.ru, I. S. Turgenev, "Nakanune. Otcy i deti", Khudozhestvennaya literatura, Moscow, 1979; OCR & SpellCheck Zmiy, 2001; converted from cp1251 to UTF-8)
-> source_clean.json: 28 chapters, keys "I".."XXVIII". Only mechanical changes: HTML removed, the OCR dashes "--" become the em dash "—" (Russian dialogue dash),
"..." kept, "&nbsp;" removed. The lib.ru copy has no letter yo (ё); it is kept as it is. Obvious scan errors fixed: see FIXES (listed in FIXES.md after review)."""
import html, json, re
raw = open("raw/lib_u.html", encoding="utf-8").read()
body = raw[raw.index("<!--Section Ends-->") - 400000 if False else raw.index('<b>I</b>') - 200: raw.index("<!--Section Ends-->")]
chunks = re.split(r'<h4><div align="center" >\s*<p >\s*<b>([IVXL]+)</b>\s*</p>\s*</div></h4>', body)
assert len(chunks) == 1 + 28 * 2, len(chunks)
FIXES = [  # lib.ru lost the accents of the French words (the book prints them): restored; nothing else is changed
 ("IV", "s'est degourdi", "s'est dégourdi"), ("V", "Vous avez change tout cela", "Vous avez changé tout cela"),
 ("XII", "l'energie est la premiere qualite d'un homme d'etat", "l'énergie est la première qualité d'un homme d'état"), ("XII", "emancipee", "émancipée"),
 ("XVII", "Pelouse et Fremy, Notions generales de Chimie", "Pelouse et Frémy, Notions générales de Chimie"),
 ("XVIII", "Traite elementaire de physique experimentale", "Traité élémentaire de physique expérimentale"),
 ("XXIV", "au dixneuvieme siecle", "au dix-neuvième siècle"), ("XXIV", "C'est de la meme famille", "C'est de la même famille"),
 ("XXIV", "belle-soeur", "belle-sœur"), ("XXIV", "Quelle idee", "Quelle idée"), ("XIV", '"Enchante"', '"Enchanté"')]

parts = []
for key, text in zip(chunks[1::2], chunks[2::2]):
    paras = []
    for m in re.finditer(r"<dd>(.*?)(?=<dd>|$)", text, flags=re.S):
        t = re.sub(r"<[^>]+>", "", m.group(1))
        t = html.unescape(t).replace("\xa0", " ")
        t = re.sub(r"\s+", " ", t).strip()
        t = t.replace(" -- ", " — ").replace("-- ", "— ").replace(" --", " —").replace("--", "—")
        t = re.sub(r"\s*\{[^{}]*\}", "", t)       # editors' translations of foreign words in braces are removed (not Turgenev's text)
        t = re.sub(r"\s+([.,;:!?)])", r"\1", t) if False else t
        if t:
            paras.append(t)
    parts.append({"part": key, "paragraphs": paras})
import os
if os.path.exists('review/ru_fixes_accepted.json'):   # fixes accepted after the second reading (see apply_review.py)
    FIXES += [tuple(x) for x in json.load(open('review/ru_fixes_accepted.json', encoding='utf-8'))]
for ch, a, b in FIXES:
    p = next(x for x in parts if x["part"] == ch)
    hit = [n for n, t in enumerate(p["paragraphs"]) if a in t]
    assert len(hit) == 1, (ch, a, hit)
    p["paragraphs"][hit[0]] = p["paragraphs"][hit[0]].replace(a, b)
json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print([len(x["paragraphs"]) for x in parts], sum(len(p.split()) for x in parts for p in x["paragraphs"]), "words")
