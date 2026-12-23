#!/usr/bin/env python3
"""raw/ch1.wiki ... ch23.wiki (ru.wikisource.org, «Поединок (Куприн)», chapters I-XXIII; the text of lib.ru) -> source_clean.json.
Compared with raw/az_lib_ru_text_0150.html (see compare_source.py): the differences are ё/е, spaces, dash/quote marks and the scan/typing errors listed in FIXES.
Wikisource editors' footnotes (2), templates and links are removed; every poem/song is one paragraph, its lines joined by a space; the postscript table in
chapter III (a verse and the initial) is one paragraph, its cells joined by a space; the picture-letter table («Я здесь поцеловала.») is one paragraph;
the date and the address lines of the report (XXIII) are paragraphs of their own.
The author numbers the chapters I-XXII, and the report of Captain Diz that closes the story is numbered XXIII in both lib.ru and Wikisource; it is kept as XXIII.
The title line and the chapter numbers are not paragraphs. Fixes (the only ones): fixes.json, made by make_fixes.py from the comparison with lib.ru (a Wikisource scan error corrected, or a word Wikisource had lost restored)."""
import json, os, re

ROM = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII", "XVIII", "XIX", "XX", "XXI", "XXII", "XXIII"]
FIXES = json.load(open("fixes.json", encoding="utf-8")) if os.path.exists("fixes.json") else []      # made by make_fixes.py: {"part", "old", "new"}


def clean(raw):
    raw = re.sub(r"<ref>.*?</ref>", "", raw, flags=re.S)
    raw = re.sub(r"\A\{\{Поединок \(Куприн\).*?\n\}\}", "", raw, flags=re.S)
    raw = re.sub(r"\{\{(?:PD-old-70|примечания|fsp)\}\}", lambda m: " " if m.group(0) == "{{fsp}}" else "", raw)
    raw = re.sub(r"(?m)^== Примечания ==\s*$", "", raw)
    raw = re.sub(r"<section [^>]*/>", "", raw)
    raw = re.sub(r"\{\{---[^}]*\}\}", "", raw)
    raw = re.sub(r"\{\{roman\|(\d+)\}\}", r"\1", raw)
    raw = raw.replace("{{Акут}}", "").replace("{{нп}}", " ")
    raw = re.sub(r"\{\{lang(?:-\w+)?\|(?:\w+\|)?([^}]*)\}\}", r"\1", raw)
    raw = re.sub(r"\{\{(?:right2?|razr)\|([^}]*)\}\}", r"\1", raw)
    raw = re.sub(r"\{\{right\|([^}]*)\}\}", r"\1", raw)
    raw = re.sub(r"<poem[^>]*>\n(.*?)\n</poem>", lambda m: re.sub(r"\s*\n\s*", " ", m.group(1)), raw, flags=re.S)
    def table(m):
        cells = []
        for l in m.group(0).split("\n")[1:-1]:
            l = l.strip()
            if not l.startswith("|") or l == "|-":
                continue
            l = re.sub(r"^\|(?:[a-z]+=[^|]*\|)?", "", l.replace("<br />", " ")).strip()
            if l:
                cells.append(l)
        return " ".join(cells)
    raw = re.sub(r"(?m)^\{\|.*?^\s*\|\}", table, raw, flags=re.S)
    raw = re.sub(r"<br\s*/?>", " ", raw)
    raw = re.sub(r"</?(?:div|small|big)[^>]*>", "", raw)
    raw = raw.replace("'''", "").replace("''", "").replace("&nbsp;", " ")
    m = re.search(r".{0,30}(?:\{\{|\[\[|<|\|\}).{0,30}", raw)
    assert not m, m and m.group(0)
    return [p for p in (re.sub(r"\s+", " ", p).strip() for p in raw.split("\n")) if p]


if __name__ == "__main__":
    parts = []
    for i, r in enumerate(ROM, 1):
        ps = clean(open(f"raw/ch{i}.wiki", encoding="utf-8").read())
        if i == 1:
            assert ps[0] == "ПОЕДИНОК" and ps[1] == "1", ps[:2]
            ps = ps[2:]
        else:
            assert ps[0].rstrip(".") == str(i), (i, ps[0])
            ps = ps[1:]
        for f in FIXES:
            if f["part"] == r:
                hits = [k for k, p in enumerate(ps) if f["old"] in p]
                assert len(hits) == 1 and ps[hits[0]].count(f["old"]) == 1, (r, f["old"])
                ps[hits[0]] = ps[hits[0]].replace(f["old"], f["new"])
        parts.append({"part": r, "paragraphs": ps})
    json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print([len(x["paragraphs"]) for x in parts], sum(len(p.split()) for x in parts for p in x["paragraphs"]), "words")
