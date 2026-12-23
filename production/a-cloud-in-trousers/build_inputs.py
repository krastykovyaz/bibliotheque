#!/usr/bin/env python3
"""From raw/wikisource.txt (ru.wikisource, raw wikitext of «Облако в штанах») and translation_lines.txt (our English, line for line)
writes source_clean.json and translation_en.json.  The editors' footnotes and line numbers are removed; the verse lines are unchanged.
Run in this folder."""
import json, re

PARTS = ["*", "1", "2", "3", "4"]

raw = open("raw/wikisource.txt", encoding="utf-8").read()
body = raw[raw.index("<poem>"):raw.index("</poem>{{poem-off")]
body = re.sub(r"<ref[^>]*>.*?</ref>", "", body, flags=re.S)
chunks = re.split(r"=== <div[^>]*>(\d)</div> ===", body)
assert chunks[1::2] == PARTS[1:]
ru, num = {}, 0
for part, chunk in zip(PARTS, chunks[0::2]):
    stanzas, cur = [], []
    for line in chunk.split("\n") + [""]:
        m = re.match(r"\{\{№\|(\d+)\}\}", line)
        t = re.sub(r"^\{\{№\|\d+\}\}", "", line).strip()
        if t in ("<poem>", "</poem>"):
            t = ""
        if t:
            num += 1
            assert not m or int(m[1]) == num, (m[1], num, t)      # the source's own line numbers: nothing lost
            assert not re.search(r"[{}<>\[\]]", t), t
            cur.append(t)
        elif cur:
            stanzas.append(cur)
            cur = []
    ru[part] = stanzas
assert num == 724, num

en, part, cur = {}, None, []
for line in open("translation_lines.txt", encoding="utf-8").read().split("\n") + [""]:
    if line.startswith("## ") or not line.strip():
        if cur:
            en[part].append(cur)
            cur = []
        if line.startswith("## "):
            part = line[3:]
            en[part] = []
    else:
        cur.append(line.strip())
for p in PARTS:
    a, b = [len(s) for s in ru[p]], [len(s) for s in en[p]]
    assert a == b, (p, len(a), len(b), next(((i, ru[p][i], en[p][i]) for i, (x, y) in enumerate(zip(a, b)) if x != y), None))

json.dump([{"part": p, "paragraphs": ["\n".join(s) for s in ru[p]], "other_blocks": []} for p in PARTS],
          open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump({p: ["\n".join(s) for s in en[p]] for p in PARTS}, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(num, "lines;", {p: len(ru[p]) for p in PARTS}, "stanzas")
