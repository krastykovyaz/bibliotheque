#!/usr/bin/env python3
"""raw/lib_0100/0110/0120/0130.html (az.lib.ru, the four parts, cp1251) -> raw/lib_paras.json {key: [paragraphs]} with the same keys as source_clean.json (0.I preface, book.chapter, E.chapter)."""
import re, json, html
ORD = {"ПЕРВАЯ": 1, "ВТОРАЯ": 2, "ТРЕТЬЯ": 3, "ЧЕТВЕРТАЯ": 4, "ПЯТАЯ": 5, "ШЕСТАЯ": 6, "СЕДЬМАЯ": 7, "ВОСЬМАЯ": 8, "ОСЬМАЯ": 8, "ДЕВЯТАЯ": 9, "ДЕСЯТАЯ": 10, "ОДИННАДЦАТАЯ": 11, "ДВЕНАДЦАТАЯ": 12}
out, book, cur = {}, 0, "0.I"; out[cur] = []
for n in ("0100", "0110", "0120", "0130"):
    t = open(f"raw/lib_{n}.html", "rb").read().decode("cp1251", "ignore").replace("\r", "")
    t = t[t.index("<!--Section Begins-->") if "<!--Section Begins-->" in t else 0:]
    toks = re.split(r'(<div align="center" >.*?</div>|<dd>)', t, flags=re.S)
    i = 0
    while i < len(toks):
        tk = toks[i]
        if tk.startswith('<div align="center"'):
            h = html.unescape(re.sub(r"<[^>]+>", " ", tk)); h = re.sub(r"\s+", " ", h).strip()
            m = re.match(r"КНИГА ([А-Я]+)", h)
            if m: book = ORD[m.group(1)]
            elif h.startswith("ЭПИЛОГ"): book = "E"
            else:
                m = re.match(r"([IVXL]+)\. ", h)
                if m and book:
                    cur = f"{book}.{m.group(1)}"; out[cur] = []
                    # the title may be followed directly by text
        elif tk == "<dd>" and i + 1 < len(toks):
            body = toks[i + 1]; i += 1
            body = body.split("<div")[0]
            p = html.unescape(re.sub(r"<[^>]+>", "", body)).replace("\xa0", " ")
            p = re.sub(r"\s+", " ", p).strip()
            if p: out[cur].append(p)
        i += 1
json.dump(out, open("raw/lib_paras.json", "w", encoding="utf-8"), ensure_ascii=False)
print(len(out), "chapters", sum(len(v) for v in out.values()), "paragraphs", sum(len(p.split()) for v in out.values() for p in v), "words")
