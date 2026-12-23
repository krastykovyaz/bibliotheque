#!/usr/bin/env python3
"""raw/wikisource.wiki (ru.wikisource.org, "Архиерей (Чехов)", from ilibrary.ru/text/1185 after PSS vol. 10) -> source_clean.json.
Compared with raw/ilibrary_p1-4.html (the same text; the author's four parts I-IV and 123 paragraphs agree). Differences between the two copies:
ё/е, the ellipsis character and one scanning error in the ilibrary copy ("Скоро я служба" for "Скоро и служба", Wikisource has it right).
Wikisource footnotes and link markup are removed. Fixes made by us (obvious scanning errors, both copies agree on them):
  I.14   "Си-сой" (line-break hyphen)   -> "Сисой"
  IV.46  "казалось, то он худее"        -> "казалось, что он худее"
"""
import html, json, re

FIX = [("I", 14, "Си-сой", "Сисой"), ("IV", 46, "казалось, то он худее", "казалось, что он худее")]
raw = open("raw/wikisource.wiki", encoding="utf-8").read()
parts = []
for sec in re.split(r"\n== ", raw)[1:]:
    h, body = sec.split(" ==\n", 1)
    if h not in ("I", "II", "III", "IV"):
        continue
    body = body.split('<div class="indent">')[1].split("</div>")[0]
    body = re.sub(r"<ref>.*?</ref>", "", body, flags=re.S)
    body = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", body)
    assert not re.search(r"\{\{|\[\[|<|''", body), h
    ps = [p for p in (re.sub(r"\s+", " ", html.unescape(p)).strip() for p in body.split("\n")) if p]
    parts.append({"part": h, "paragraphs": ps})
for part, n, a, b in FIX:
    x = next(p for p in parts if p["part"] == part)["paragraphs"]
    assert x[n - 1].count(a) == 1, (part, n)
    x[n - 1] = x[n - 1].replace(a, b)
assert [len(p["paragraphs"]) for p in parts] == [29, 33, 7, 54]
# check against the ilibrary copy
import os
if os.path.exists("raw/ilibrary_p1.html"):
    il, cur = {}, None
    for i in range(1, 5):
        b = open(f"raw/ilibrary_p{i}.html", "rb").read().decode("cp1251")
        b = b[b.find('<div id="text"'):]
        for m in re.finditer(r"<h2>(.*?)</h2>|<z><o></o>(.*?)</z>", b, flags=re.S):
            if m.group(1):
                cur = m.group(1); il[cur] = []
            elif cur:
                il[cur].append(re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", m.group(2)))).strip())
    N = lambda s: s.replace("ё", "е").replace("…", "...").replace("-", "")
    diff = [(p["part"], k) for p in parts for k, (a, b) in enumerate(zip(p["paragraphs"], il[p["part"]]), 1) if N(a) != N(b)]
    print("paragraphs differing from ilibrary after ё/…/hyphen normalising:", diff)   # expect [('I', 3), ('IV', 46)]
json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print([len(p["paragraphs"]) for p in parts], sum(len(x.split()) for p in parts for x in p["paragraphs"]), "words")
