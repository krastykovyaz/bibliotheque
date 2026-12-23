#!/usr/bin/env python3
"""raw/wikisource.wiki (ru.wikisource.org, «Повести покойного Ивана Петровича Белкина (Пушкин)/Выстрел», the text of the Complete Works of 1977-79, vol. 6)
-> source_clean.json. Compared token by token with raw/az_belkin.html (az.lib.ru/p/pushkin_a_s/text_0422.shtml, cp1251, the «Выстрел» section): the differences are
printed and listed in PROGRESS.md. Editors' footnotes, links and wiki markup are dropped; the two epigraphs (text and source, four paragraphs, each marked "§ " for the PDF layout) open part I; the two parts
are kept as published. FIXES lists corrections of plain scanning/typing errors (each one restores a word, none deletes one)."""
import difflib, html, json, re

FIXES = []
raw = open("raw/wikisource.wiki", encoding="utf-8").read()
t = raw[raw.index("<onlyinclude>") + 13:raw.index("</onlyinclude>")]
t = re.sub(r"<ref[^>]*>.*?</ref>", "", t, flags=re.S)
t = re.sub(r"\{\{lang(?:-\w+)?\|(?:\w+\|)?([^{}]*)\}\}", r"\1", t)
t = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", t)
t = t.replace("''", "").replace("<br />", " ").replace("&nbsp;", " ")
for a, b in FIXES:
    assert a in t; t = t.replace(a, b)
out = []
for m in re.finditer(r"\{\{Эпиграф2\|(.*?)\|(.*?)\}\}\n", t, flags=re.S):
    out += ["§ " + " ".join(m.group(1).split()), "§ " + m.group(2).strip()]   # "§ " marks an epigraph line: the PDF sets it as a small centred line, the voice scripts drop the mark
t = re.sub(r"\{\{Эпиграф2\|.*?\}\}\n", "", t, flags=re.S)
parts = []
for line in t.split("\n"):
    line = " ".join(line.split())
    if not line:
        continue
    m = re.fullmatch(r"=+ ([IVX]+) =+", line)
    if m:
        parts.append({"part": m.group(1), "paragraphs": []})
        if len(parts) == 1:
            parts[0]["paragraphs"] += out
        continue
    parts[-1]["paragraphs"].append(line)
body = "\n".join(p[2:] if p.startswith("§ ") else p for x in parts for p in x["paragraphs"])
bad = re.findall(r".{0,25}(?:\{\{|\}\}|<|>|\[\[|\]\]|&\w+;|\|).{0,25}", body)
assert not bad, bad[:10]


def tok(s):
    s = s.replace("ё", "е").replace("Ё", "Е").replace("’", "'")
    s = re.sub(r"[—–]|--", " - ", s)
    return re.findall(r"[^\W_]+", s.lower())


d = open("raw/az_belkin.html", "rb").read().decode("cp1251", errors="replace")
i = d.index("<b>ВЫСТРЕЛ</b>"); d = d[i:d.index("<b>МЕТЕЛЬ</b>", i)]
d = re.sub(r'<font color="Blue"><u>\d+</u></font>', " ", d)        # az footnote marks
d = html.unescape(re.sub(r"<[^>]*>", " ", d))
d = d.replace("ВЫСТРЕЛ", "", 1)
a, w = tok(d), tok(body)
print("tokens wiki", len(w), "az", len(a))
for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, w, a, autojunk=False).get_opcodes():
    if op != "equal":
        print(op, "| wiki:", " ".join(w[max(0, i1 - 3):i2 + 3]), "| az:", " ".join(a[max(0, j1 - 3):j2 + 3]))
json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
W = r"[^\W\d_]+(?:[-’'][^\W\d_]+)*"
print([len(x["paragraphs"]) for x in parts], [len(re.findall(W, " ".join(x["paragraphs"]))) for x in parts], len(re.findall(W, body)), "words")
