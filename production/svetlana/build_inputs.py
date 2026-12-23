#!/usr/bin/env python3
"""Writes source_clean.json (from raw/wikisource.wiki, the ru.wikisource wikitext, unchanged) and translation_en.json (from
translation_lines.txt, our English, line for line).  Lines indented in the source are indented with an em space in both."""
import json, re
EM = "\u2003"
# four editorial parts (stanza numbers, counted from 0); the source itself only has a rule before its last two stanzas
PARTS = {"I": range(0, 5), "II": range(5, 11), "III": range(11, 15), "IV": range(15, 20)}
RULE_BEFORE = 18

wiki = open("raw/wikisource.wiki", encoding="utf-8").read()
body = wiki.split("{{v|Светлана|\n", 1)[1].split("\n|1812}}")[0]
ru, cur, ind = [], [], []
for line in body.split("\n") + [""]:
    line = re.sub(r"\{\{№\|\d+\}\}|\{\{---[^}]*\}\}", "", line).rstrip()
    if not line:
        if cur:
            ru.append(cur); cur = []
        continue
    indented = "{{indent|5}}" in line
    line = line.replace("{{indent|5}}", "")
    assert "{" not in line and "[" not in line, line
    cur.append((EM if indented else "") + line)
en = [b.split("\n") for b in open("translation_lines.txt", encoding="utf-8").read().strip().split("\n\n")]
assert len(ru) == len(en) == 20
for i, (a, b) in enumerate(zip(ru, en)):
    assert len(a) == len(b) == 14, (i, len(a), len(b))
en = [[(EM if r.startswith(EM) else "") + e for r, e in zip(a, b)] for a, b in zip(ru, en)]


def paragraphs(S, part):
    out = []
    for i in PARTS[part]:
        if i == RULE_BEFORE:
            out.append("§ ———")
        out.append("\n".join(S[i]))
    return out


json.dump([{"part": p, "paragraphs": paragraphs(ru, p)} for p in PARTS], open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump({p: paragraphs(en, p) for p in PARTS}, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("stanzas:", len(ru), "lines:", sum(map(len, ru)))
