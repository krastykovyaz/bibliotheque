#!/usr/bin/env python3
"""raw/wikisource_pages.json (the wikitext of the pages on ru.wikisource.org) -> raw/wikisource_text.txt.
Words, punctuation, stanza breaks and line indents are kept as on the page. Taken out: only the wiki markup, line numbers and footnotes.
File format: "## n" starts a poem; "= text" a heading line inside it (the 1-е января of no. 15); "@ text" its date; ">" per step of indent."""
import json, re

ORDER = ["Нищий", "Ангел", "Парус", "Нет, я не Байрон", "Смерть поэта", "Узник", "Когда волнуется", "Молитва (Я", "Дума", "Поэт (", "Казачья",
         "Три пальмы", "Молитва (В", "И скучно", "Как часто", "Тучи", "Родина", "Сон (", "Утес", "На севере", "Выхожу", "Пророк"]
pages = {p["title"]: p for p in json.load(open("raw/wikisource_pages.json", encoding="utf-8"))["r"]["query"]["pages"] if not p.get("missing")}


def clean(s):
    s = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", s, flags=re.S)
    s = re.sub(r"\{\{(?:nr|№)\|\d+\}\}[ \t]*", "", s)
    s = re.sub(r"</?small>", "", s).replace("&nbsp;", "\u00a0")
    return re.sub(r"<br\s*/?>", "\n", s)


def parse(title):
    c = pages[title]["revisions"][0]["slots"]["main"]["content"]
    c = re.sub(r"<!--.*?-->", "", c, flags=re.S)
    date = None
    c = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", c, flags=re.S)
    m = re.search(r"\{\{poemx1\|[^|\n]*?(?:<br/><small>''[^']*''</small>)?\|(.*?)\s\|([^|{}\n]*)\}\}", c, re.S)
    if m:
        body = clean(m.group(1))
        date = m.group(2).strip() or None
    else:
        m = re.search(r"<poem>(.*?)</poem>", c, re.S)
        body = clean(m.group(1))
        d = re.match(r"(?:\|\s*|\s*\{\{poem-off\|)(\d{4})\}\}", c[m.end():])
        date = d.group(1)
    out = []
    for raw in body.split("\n"):
        line = raw.rstrip()
        ind = 0
        k = re.match(r"\s*\{\{indent\|(\d+)\}\}[ \t]*", line)
        if k:
            ind = int(k.group(1)); line = line[k.end():]
        else:
            lead = len(line) - len(line.lstrip(" \u00a0"))
            if lead >= 3:
                ind = lead if lead < 7 else 6
            line = line.lstrip()
        line = line.replace("{{right|''1-е января''}}", "= 1-е января")
        d = re.match(r"''([^']+)''$", line)
        if d:
            date = d.group(1); line = ""
        assert "{{" not in line and "[[" not in line and "<" not in line and "''" not in line, (title, line)
        level = 0 if not ind else 1 if ind <= 5 else 2
        out.append(">" * level + line)
    text = re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip("\n")
    assert date, title
    return text, date


with open("raw/wikisource_text.txt", "w", encoding="utf-8") as f, open("raw/sources.txt", "w", encoding="utf-8") as s:
    for n, key in enumerate(ORDER, 1):
        hits = [t for t in pages if t.startswith(key)]
        hits = [t for t in hits if t.endswith("ПСС 1989 (СО)")] or hits
        assert len(hits) == 1, (key, hits)
        text, date = parse(hits[0])
        f.write(f"## {n}\n{text}\n@ {date}\n\n")
        s.write(f"{n}\t{hits[0]}\trevision {pages[hits[0]]['revisions'][0]['revid']}\n")
