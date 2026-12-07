#!/usr/bin/env python3
"""Clean the raw ru.wikisource wikitext of every chapter into paragraphs: paras_chapters.json {key: [paragraphs]}."""
import re, json
KEYS = ["p1c%d" % i for i in range(1, 7)] + ["p2c%d" % i for i in range(1, 7)] + ["epi"]
out = {}
for k in KEYS:
    t = open("raw/%s.wiki" % k, encoding="utf-8").read()
    i = t.index("\n}}\n") + 4
    t = t[i:]
    t = t[:t.index("== Примечания ==")] if "== Примечания ==" in t else t
    t = re.sub(r"<ref[^>]*>.*?</ref>", "", t, flags=re.S); t = re.sub(r"<ref[^>]*/>", "", t)
    t = re.sub(r"<!--.*?-->", "", t, flags=re.S)
    t = re.sub(r"^==.*==\s*$", "", t, flags=re.M)
    t = re.sub(r"</?div[^>]*>", "", t)
    for _ in range(4):
        t = re.sub(r"\{\{(?:langi|lang|lang-[a-z]+)\|(?:[a-z]+\|)?([^{}]*)\}\}", r"\1", t)
        t = re.sub(r"\{\{(?:nobr|nowrap)\|([^{}]*)\}\}", r"\1", t)
    t = re.sub(r"\{\{poemx1\|\|", "@@P@@", t)
    t = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", t)
    t = re.sub(r"<br\s*/?>", "\n", t)
    t = re.sub(r"<[^>]+>", "", t)
    t = t.replace("'''", "").replace("''", "").replace("&nbsp;", " ").replace("\xa0", " ").replace("@@P@@", "").replace("|}}", "")
    t = t.replace("{{***}}", "\n\n@@BREAK@@\n\n")
    t = t.replace("{{nbhy}}", "-")      # non-breaking hyphen markup -> a plain hyphen
    left = re.findall(r"\{\{[^}]*\}\}", t)
    if left: print(k, "LEFT", left[:5])
    bl = [re.sub(r"\s*\n\s*", " ", b).strip() for b in re.split(r"\n\s*\n", t)]
    out[k] = [b for b in bl if b]
    print(k, len(out[k]), sum(len(b.split()) for b in out[k]))
json.dump(out, open("paras_chapters.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(sum(len(b.split()) for v in out.values() for b in v))
