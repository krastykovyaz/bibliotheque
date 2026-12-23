#!/usr/bin/env python3
"""raw/act1.wiki ... act4.wiki (ru.wikisource.org, «Чайка (Чехов)/Действие первое…четвёртое»; the text of the Complete Works, vol. 13 (М., 1978), via feb-web.ru)
-> raw/units.json (one unit = one speech paragraph or one stage direction) and source_clean.json (parts I-IV = Acts I-IV; the list of characters is part I's opening,
"§ " lines are headings that the narrator reads).  Compared word for word with raw/az_lib_ru.html (az.lib.ru, cp1251; see compare_source.py): only ё/е, dashes and
the parentheses/italics of stage directions differ.
Conventions (the same as pipeline plays: the-little-tragedies):
  * "§ " paragraph = heading line (Act title; "Characters"; the character list is one such paragraph per character, the narrator reads them);
  * speech paragraph = "Name (remark). text (inline direction) text"; a further paragraph of the same speech has no name (kept as published);
  * stage direction paragraph (standalone, italic in print) = "(text)" in parentheses, since plain text has no italics.
Fixes (the only ones, all in inline()): the stress marks (U+0301) in «бо́льшего», «во́локом», «це́лую» are removed; two Latin «c» in «Ну-c, c чего» (Act II) become Cyrillic; the HTML entities
&bdquo; &ldquo; &rsquo; (Act II «Отцы и дети», Act IV «L’homme») are turned into the characters; the doubled punctuation «.:» after the remark of «Голос Аркадиной (из дому)» (Act II) is written «:» as in az.lib.ru; nothing else (the Wikisource text is proofread); the wiki italics marks '' round quoted titles and the footnote marks are removed;
the foreign phrases inside {{lang}} stay in the text, as printed."""
import html, json, re

PARTS = ["I", "II", "III", "IV"]
HEAD = ["Действие первое", "Действие второе", "Действие третье", "Действие четвёртое"]


def inline(t):
    t = re.sub(r"<ref>.*?</ref>", "", t, flags=re.S)
    t = re.sub(r"<ref[^>]*/>", "", t)
    t = re.sub(r"<!--.*?-->", "", t, flags=re.S)
    t = re.sub(r"\{\{lang(?:-\w+)?\|(?:\w+\|)?([^}]*)\}\}", r"\1", t)
    t = re.sub(r"\{\{razr\|([^}]*)\}\}", r"\1", t)
    t = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", t)
    t = re.sub(r"<small>\s*''(.*?)''\s*</small>", r"\1", t)
    t = re.sub(r"</?small>", "", t)
    t = re.sub(r"<br\s*/?>", " ", t)
    t = html.unescape(t.replace("''", "").replace("&nbsp;", " "))      # fix: &bdquo; &ldquo; &rsquo; are written as entities in the wiki text
    t = t.replace("\u0301", "")      # fix: stray stress marks (бо́льшего, во́локом, це́лую)
    t = t.replace("Ну-c, c чего", "Ну-с, с чего")      # fix: two Latin "c" instead of the Cyrillic "с" (Act II)
    assert not re.search(r"[{}<>\[\]]|''", t), t
    return re.sub(r"\s+", " ", t).strip()


units = []
front = open("raw/front.wiki", encoding="utf-8").read()
cast = [inline(m) for m in re.findall(r"^\{\{razr\|.*\}\}.*$", front, flags=re.M)]
cast = [re.sub(r"\.$", "", c) + "." for c in cast]
note = re.search(r"\{\{rem\|(.*)\}\}", front).group(1)
units.append({"part": "I", "k": "head", "t": "Чайка"})
units.append({"part": "I", "k": "head", "t": "Комедия в четырёх действиях"})
units.append({"part": "I", "k": "head", "t": "Действующие лица"})
for c in cast:
    units.append({"part": "I", "k": "cast", "t": c})
units.append({"part": "I", "k": "dir", "t": inline(note)})
for p, h in zip(PARTS, HEAD):
    raw = open(f"raw/act{PARTS.index(p) + 1}.wiki", encoding="utf-8").read()
    body = raw.split(f"== {h} ==", 1)[1].split("== Примечания ==")[0].split("[[Категория")[0].split("__NOEDITSECTION__")[0]
    units.append({"part": p, "k": "head", "t": h})
    who = None
    for line in body.split("\n"):
        line = line.strip()
        if not line or line.startswith("<references"):
            continue
        m = re.match(r"^\{\{rem\|(.*)\}\}$", line)
        if m:
            units.append({"part": p, "k": "dir", "t": inline(m.group(1))})
            continue
        m = re.match(r"^<small>(.*)</small>$", line)
        if m and "''(" not in line[:12]:
            units.append({"part": p, "k": "dir", "t": inline(m.group(1))})
            continue
        m = re.match(r"^\{\{razr\|([^}]*)\}\}\s*(?:<small>''(\([^()]*\))\.?''</small>)?\s*\.?\s*(.*)$", line)
        if m:
            name, rem, rest = m.group(1), m.group(2), m.group(3)
            who = name
            sep = "."
            if rest.startswith(":"):      # «Голос Аркадиной (из дому).: «Борис Алексеевич!»» is «(из дому): «…»» in az.lib.ru and in print
                sep, rest = ":", rest[1:].strip()
            units.append({"part": p, "k": "sp", "name": name, "rem": inline(rem) if rem else "", "sep": sep, "t": inline(rest)})
            continue
        units.append({"part": p, "k": "cont", "name": who, "t": inline(line)})

json.dump(units, open("raw/units.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)


def para(u):
    if u["k"] in ("head",):
        return "§ " + u["t"]
    if u["k"] == "cast":
        return "§ " + u["t"]
    if u["k"] == "dir":
        return u["t"] if u["t"].startswith("(") else f"({u['t']})"
    if u["k"] == "sp":
        return u["name"] + (" " + u["rem"] if u["rem"] else "") + u["sep"] + " " + u["t"]
    return u["t"]


out = [{"part": p, "paragraphs": [para(u) for u in units if u["part"] == p]} for p in PARTS]
json.dump(out, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print([len(x["paragraphs"]) for x in out], sum(len(q.split()) for x in out for q in x["paragraphs"]), "words")
