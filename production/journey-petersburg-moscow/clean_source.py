#!/usr/bin/env python3
"""raw/main.wiki (ru.wikisource, «Путешествие из Петербурга в Москву (Радищев)») -> source_clean.json.
Only wiki markup and the modern editors' annotations are removed; Radishchev's own footnotes are kept (marked * / † in the text,
printed as a paragraph after the one they belong to). Verse keeps its lines ("\\n" inside a paragraph). "§ " marks a centred subheading."""
import json, re

s = open("raw/main.wiki", encoding="utf-8").read()
head = s[:s.index("=== ВЫЕЗД ===")]
body = s[s.index("=== ВЫЕЗД ==="):s.index("== Примечания автора ==")]

NOTES = []
def refs(m):
    if "group" not in m.group(1):
        return ""                                   # editors' annotation
    t = m.group(2)
    t = re.split(r"\(Прим\.\s*автора\.?\)\.?", t)[0]
    NOTES.append(t.replace("<br />", " ").strip())
    return f"\x01{len(NOTES) - 1}\x02"

def strip(t):
    t = re.sub(r"(&nbsp;)+(?=<ref)", "", t)
    t = re.sub(r"<ref([^>/]*)>(.*?)</ref>", refs, t, flags=re.S)
    t = re.sub(r"\{\{ext\|\d+\|(.*?)\}\}", r"\1", t)
    t = re.sub(r"\{\{noindent\|(.*?)\}\}", r"\1", t, flags=re.S)
    t = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", t)
    return t.replace("&nbsp;\x01", "\x01").replace("&nbsp;", "\u00a0").replace("'''", "").replace("''", "")

def clean(line):
    line = re.sub(r"</?(small|big|center|div)[^>]*>", "", line).replace("<br />", "").replace("<br>", "")
    return re.sub(r"[ \t]+", " ", line).strip()

def paragraphs(t):
    out = []
    def add(p):
        ids = [int(i) for i in re.findall("\x01(\\d+)\x02", p)]
        marks = iter("*†‡§¶")
        ms = [next(marks) for _ in ids]
        it = iter(ms)
        p = re.sub("\x01\\d+\x02", lambda m: next(it), p)
        out.append(p)
        out.extend(f"{m} {re.sub(chr(32) + '+', ' ', NOTES[i])}" for m, i in zip(ms, ids))
    for k, chunk in enumerate(re.split(r"\{\{poemx1\|\|(.*?)\|\|width=\d\}\}", t, flags=re.S)):
        if k % 2:                                   # verse
            stanza = []
            def flush():
                if stanza:
                    add("\n".join(stanza)); stanza.clear()
            for line in chunk.split("\n"):
                num = re.match(r"\s*<div[^>]*>(.*?)</div>\s*$", line)
                if num:
                    flush(); out.append("§ " + num.group(1).strip())
                elif clean(line):
                    stanza.append(clean(line))
                else:
                    flush()
            flush()
            continue
        for line in chunk.split("\n"):
            sub = re.match(r"\s*<(center|div)[^>]*>(.*?)</(?:center|div)>\s*$", line)
            p = clean(line)
            if not p or p in ("==", ):
                continue
            if sub:
                add("§ " + p)
            else:
                add(p)
    return out

# dedication and epigraph
epi = re.search(r"\{\{эпиграф2\|(.*?)\n\|(.*?)\|50\}\}", head, re.S)
ded = head[head.index("<center>''А. М. К.''"):]
parts = [("✦", "ПОСВЯЩЕНИЕ", paragraphs(strip(epi.group(1))) + paragraphs(strip(epi.group(2))) + paragraphs(strip(ded)))]
body = re.sub(r"<div[^>]*>\s*(СЛОВО О ЛОМОНОСОВЕ)\s*</div>", r"=== \1 ===", body)
pieces = re.split(r"^===\s*(.+?)\s*===\s*$", strip(body), flags=re.M)
def roman(n):
    r = ""
    for v, c in ((10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")):
        while n >= v:
            r += c; n -= v
    return r
for i, (name, text) in enumerate(zip(pieces[1::2], pieces[2::2]), 1):
    parts.append((roman(i), name, paragraphs(text)))

for _, name, ps in parts:
    for p in ps:
        assert not re.search(r"[{}<>\[\]|]|''|&\w+;|\x01", p), (name, p[:200])
json.dump([{"part": k, "title": n, "paragraphs": p} for k, n, p in parts], open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for k, n, p in parts:
    print(k, n, len(p), sum(len(x.split()) for x in p))
print("author's notes:", len(NOTES), "| words:", sum(len(x.split()) for _, _, p in parts for x in p))
