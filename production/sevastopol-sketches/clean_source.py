#!/usr/bin/env python3
"""raw/dec.wiki, may.wiki, aug.wiki (ru.wikisource.org, «Севастополь в декабре месяце / в мае / в августе 1855 года (Толстой)»; December from the 12-volume
«Собрание сочинений» 1972-76, May and August from lib.ru) -> source_clean.json. Compared with lib.ru (raw/lib_0260/0270/0280.html) by compare_source.py.
Part keys: "I" = Sevastopol in December (no numbered chapters), "II.1".."II.16" = Sevastopol in May, "III.1".."III.27" = Sevastopol in August 1855.
Removed: the Wikisource header, notes, categories; the editors' Russian translations of French/Polish/Latin phrases (footnotes in the wiki, bracketed italics in lib.ru);
the dotted rules (rows of dots, as separate lines or at the end of a paragraph, which becomes «…»), among them the one that ends the December walk (before «Итак, вы видели защитников»). Kept in square brackets: the author's own footnotes (Tolstoy's notes).
Fixes (the only ones, see FIXES below): scanning/typing errors found by comparing the wiki with lib.ru, each restoring a word and never deleting one."""
import json, re, html as H

AUTHOR_NOTES = ("«Роскошь и убожество куртизанок»", "Наши солдаты, воюя", "Корабль «Константин»", "Моряки все говорят", "Мортира")
FIXES = [("I", "Чтo", "Что"),                                  # Latin o inside a Russian word
         ("II.6", "Pójdç na ulicę zobaczyć, со tam", "Pójdę na ulicę zobaczyć, co tam")]      # ç for ę; Cyrillic с,о for Latin c,o (lib.ru: "Pojde na ulicze zobaczyc co tam")


def body_of(raw):
    raw = raw.split("== Примечания ==")[0]
    i = re.search(r"(?m)^\}\}", raw).end()
    raw = raw[i:]
    raw = re.sub(r"\{\{Главы\|\d+\}\}", "", raw).replace("__NOTOC__", "")
    raw = re.sub(r"\[\[Категория:[^\]]*\]\]", "", raw)
    raw = re.sub(r"(?m)^\{\{ext\|2\|\.+\}\}\s*$", "", raw)
    def ref(m):
        t = m.group(1).strip()
        if t.startswith(AUTHOR_NOTES):
            t = re.sub(r"\s*''\(Прим\. Л\. Н\. Толстого\.\)''", "", t)
            return " [" + t + "]"
        return ""
    raw = re.sub(r"(?:\s|&nbsp;)*<ref>(.*?)</ref>", ref, raw, flags=re.S)
    raw = re.sub(r"\{\{fsp\}\}", " ", raw)
    raw = re.sub(r"\{\{акут\}\}", "", raw)
    raw = re.sub(r"\{\{nobr\|([^}]*)\}\}", r"\1", raw)
    raw = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", raw)
    raw = raw.replace("&nbsp;", " ").replace("''", "").replace("́", "").replace("­", "")
    raw = H.unescape(raw)
    m = re.search(r".{0,30}(?:\{\{|\[\[|<|\|\}).{0,30}", raw)
    assert not m, m and m.group(0)
    return raw


def paras(t):
    out = []
    for p in (re.sub(r"\s+", " ", p).strip() for p in t.split("\n")):
        if not p or re.fullmatch(r"[.\s]+", p):      # a row of dots on a line of its own is a typographic rule between sections: left out
            continue
        out.append(re.sub(r"\s*(?:\.\s*){6,}$", "…", p))      # a row of dots after a sentence ("— Молодцом, барон . . . . .") becomes one ellipsis
    return out


parts = []
parts.append({"part": "I", "paragraphs": paras(body_of(open("raw/dec.wiki", encoding="utf-8").read()))})
for key, f in (("II", "may"), ("III", "aug")):
    raw = body_of(open(f"raw/{f}.wiki", encoding="utf-8").read())
    chunks = re.split(r"(?m)^== (\d+) ==\s*$", raw)
    assert chunks[0].strip() == "", chunks[0][:100]
    for n, t in zip(chunks[1::2], chunks[2::2]):
        parts.append({"part": f"{key}.{n}", "paragraphs": paras(t)})
for x in parts:
    for i, p in enumerate(x["paragraphs"]):
        for part, a, b in FIXES:
            if part == x["part"] and a in p:
                assert p.count(a) == 1
                x["paragraphs"][i] = p = p.replace(a, b)
json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(parts), "parts;", sum(len(x["paragraphs"]) for x in parts), "paragraphs;", sum(len(p.split()) for x in parts for p in x["paragraphs"]), "words")
