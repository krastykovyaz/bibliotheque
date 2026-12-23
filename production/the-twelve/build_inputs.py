#!/usr/bin/env python3
"""raw/wikisource_versiya2.txt -> source_clean.json, and translation_lines.txt -> translation_en.json.
Each paragraph is one stanza with its line breaks. Words and punctuation of the Russian are unchanged; only the plain-text
conventions of the source are set typographically: the hyphen used as a dash becomes a dash, the apostrophe used as a stress
mark (Что', на', вьюга') becomes a combining acute, the leading space of every line is dropped."""
import json, re

def stanzas(block):
    return [s for s in (x.strip("\n") for x in re.split(r"\n[ \t]*\n", block)) if s.strip()]

raw = open("raw/wikisource_versiya2.txt", encoding="utf-8").read()
body = raw.split("<pre>")[1].split("</pre>")[0]
body = "\n".join(l.strip() for l in body.split("\n"))
chunks = re.split(r"\n(\d{1,2})\n", body)
assert chunks[1::2] == [str(i) for i in range(1, 13)], chunks[1::2]

def typo(t):
    t = re.sub(r"(?<![^ \n])-(?![^ \n])", "—", t)
    return re.sub(r"(?<=[а-яё])'(?![а-яё])", "\u0301", t)

ru = {p: [typo(s) for s in stanzas(b)] for p, b in zip(chunks[1::2], chunks[2::2])}
# nothing but the two conventions may differ from the source
flat = "\n".join(s for p in ru for s in ru[p])
src = "\n".join(s for b in chunks[2::2] for s in stanzas(b))
assert flat.replace("—", "-").replace("\u0301", "'") == src

en_parts = re.split(r"(?m)^## (\d+)\n", open("translation_lines.txt", encoding="utf-8").read())
en = {p: stanzas(b) for p, b in zip(en_parts[1::2], en_parts[2::2])}
assert list(en) == list(ru)
for p in ru:
    a, b = [s.count("\n") + 1 for s in ru[p]], [s.count("\n") + 1 for s in en[p]]
    assert a == b, (p, a, b)

json.dump([{"part": p, "paragraphs": ru[p]} for p in ru], open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(en, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("parts", len(ru), "| stanzas", sum(map(len, ru.values())), "| lines", sum(s.count("\n") + 1 for v in ru.values() for s in v), "(EN matches stanza by stanza)")
