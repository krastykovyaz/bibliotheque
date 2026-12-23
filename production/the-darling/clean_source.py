#!/usr/bin/env python3
"""raw/wikisource.wiki (ru.wikisource.org, "Душечка (Чехов)", from FEB: PSS vol. 10, pp. 102-113) -> source_clean.json, compared with ilibrary.ru/text/995."""
import difflib, html, json, re

raw = open("raw/wikisource.wiki", encoding="utf-8").read()
body = raw.split('<div class="indent">')[1].split("</div>")[0]
ws = [p for p in (re.sub(r"\s+", " ", p).strip() for p in body.split("\n")) if p]
t = open("raw/ilibrary.html", "rb").read().decode("cp1251")
t = t[t.index('<div class="title">'):]
il = [p for p in (re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", m))).strip() for m in re.findall(r"<z>(.*?)</z>", t, re.S)) if p]

n = lambda s: " ".join(s.replace("...", "…").replace("ё", "е").split())
a, b = " ¶ ".join(map(n, ws)).split(), " ¶ ".join(map(n, il)).split()
for op in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
    if op[0] != "equal":
        print("differs from ilibrary:", a[op[1]:op[2]], "| ilibrary", b[op[3]:op[4]])

# no corrections: the three differences are misreadings in the ilibrary copy; "сючала", "хохороны" and "ттебе" are the author's own
STARTS = [("I", "Оленька, дочь"), ("II", "Три месяца спустя"), ("III", "Она ходила в черном"), ("IV", "В один жаркий июльский")]
parts = []
for p in ws:
    if len(parts) < len(STARTS) and p.startswith(STARTS[len(parts)][1]):
        parts.append({"part": STARTS[len(parts)][0], "paragraphs": []})
    parts[-1]["paragraphs"].append(p)
assert len(parts) == len(STARTS)
json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print([len(x["paragraphs"]) for x in parts], len(ws), len(il))
