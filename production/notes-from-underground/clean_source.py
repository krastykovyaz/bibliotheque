#!/usr/bin/env python3
"""raw/p1c1.wiki ... p2c10.wiki (ru.wikisource.org, «Записки из подполья (Достоевский)», Часть 1 Глава 1-11 and Часть 2 Глава 1-10) -> source_clean.json.
Compared word for word with az.lib.ru (raw/az_text_0290.html, text of the Collected Works in ten volumes, Moscow 1957): see compare_source.py.
Part keys: "I.1" ... "I.11" (Part I «Подполье», chapters 1-11) and "II.1" ... "II.10" (Part II «По поводу мокрого снега», chapters 1-10), as numbered by Dostoevsky.
Heading lines are marked "§ " (voiced and typeset as headings): the heading of each Part, the author's note signature, the epigraph attributions, the epigraph of chapter II.9.
The author's footnote to the title «Подполье» is the first paragraph after the Part I heading; the Nekrasov epigraph of Part II is one paragraph (its lines joined by a space).
Removed: wiki markup, the editors' French translations in footnotes (aux animaux domestiques, droit de seigneur, Silence!, à la Napoléon), the wiki italics.
Fixes: see FIXES below (the only ones, each restores or normalises a word, none deletes one)."""
import json, re

NOTE = ("И автор записок и самые «Записки», разумеется, вымышлены. Тем не менее такие лица, как сочинитель таких записок, не только могут, но даже должны существовать в нашем обществе, "
        "взяв в соображение те обстоятельства, при которых вообще складывалось наше общество. Я хотел вывести перед лицо публики, повиднее обыкновенного, один из характеров протекшего "
        "недавнего времени. Это — один из представителей еще доживающего поколения. В этом отрывке, озаглавленном «Подполье», это лицо рекомендует самого себя, свой взгляд, и как бы хочет "
        "выяснить те причины, по которым оно явилось и должно было явиться в нашей среде. В следующем отрывке придут уже настоящие «записки» этого лица о некоторых событиях его жизни.")
FIXES = []          # filled by hand after the comparison, see PROGRESS.md


def clean(raw):
    raw = re.sub(r"^\{\{Отексте.*?\}\}__NOTOC____NOEDITSECTION__\s*", "", raw, flags=re.S)
    raw = re.sub(r"<div class=text>", "", raw)
    raw = re.sub(r"\n----\n<div style=\"font-size:90%\"><references /></div>\n</div>", "\n", raw)
    raw = re.sub(r"\[\[Категория:[^\]]*\]\]", "", raw)
    raw = re.sub(r"(?:&nbsp;)?<ref>(?:(?!</ref>).)*</ref>", "", raw, flags=re.S)       # editors' translations of the French (the Part I note is added by hand)
    raw = raw.replace("=== I. Подполье<small></small> ===", "")
    raw = raw.replace("''", "")
    return raw


def paragraphs(raw):
    return [p for p in (re.sub(r"\s+", " ", p).strip() for p in raw.split("\n")) if p and p != "&nbsp;"]


out = []
for part, n in ((1, 11), (2, 10)):
    for c in range(1, n + 1):
        raw = clean(open(f"raw/p{part}c{c}.wiki", encoding="utf-8").read())
        key = ("I." if part == 1 else "II.") + str(c)
        head = []
        if c == 1 and part == 1:
            raw = re.sub(r"^\s*(?:=== I\. Подполье.*?===)", "", raw, flags=re.S)
            head = ["§ Часть I. Подполье", NOTE, "§ Федор Достоевский"]
        if c == 1 and part == 2:
            m = re.search(r"=== II\. По поводу мокрого снега ===\s*\{\{эпиграф2\|<poem>\s*<p[^>]*>(.*?)</p></poem>\|(.*?)\}\}", raw, flags=re.S)
            poem = " ".join(l.strip() for l in m.group(1).split("\n") if l.strip())
            head = ["§ Часть II. По поводу мокрого снега", poem, "§ " + m.group(2).strip()]
            raw = raw[:m.start()] + raw[m.end():]
        if c == 9 and part == 2:
            m = re.search(r"\{\{эпиграф2\|1=<p[^>]*>(.*?)</p>\|2=(.*?)\}\}", raw, flags=re.S)
            head = ["§ " + " ".join(re.sub(r"<br />", " ", m.group(1)).split()), "§ " + m.group(2).strip()]
            raw = raw[:m.start()] + raw[m.end():]
        if c == 8 and part == 2:
            raw = re.sub(r"\{\{poem1\|1=\|2=<p[^>]*>(.*?)</p>\|3=\}\}", lambda m: " ".join(re.sub(r"<br />", " ", m.group(1)).split()), raw, flags=re.S)
        raw = re.sub(r"(?m)^== [IVX]+ ==\s*$", "", raw)
        body = paragraphs(raw)
        for k, v in FIXES:
            body = [p.replace(k, v) for p in body]
        out.append({"part": key, "paragraphs": head + body})
for x in out:
    for p in x["paragraphs"]:
        assert not re.search(r"[{}<>\[\]|]|&[a-z]+;|''", p), (x["part"], p[:80])
        assert "́" not in p
json.dump(out, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print([len(x["paragraphs"]) for x in out], sum(len(p.split()) for x in out for p in x["paragraphs"]), "words")
