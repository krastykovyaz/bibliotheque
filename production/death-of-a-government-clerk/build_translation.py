#!/usr/bin/env python3
"""raw/pg13414.txt (Garnett) -> translation_en.json, one paragraph per Russian paragraph. Run in this folder."""
import re, json
L = open("raw/pg13414.txt", encoding="utf-8-sig").read().replace("\r\n", "\n")
i = [m.end() for m in re.finditer(r"^THE DEATH OF A GOVERNMENT CLERK\n", L, re.M)][-1]
j = L.index("\nA PINK STOCKING\n", i)
out = [" ".join(p.split()) for p in L[i:j].split("\n\n") if p.strip()]
def split(start):                     # Garnett runs two Russian paragraphs together
    k = [n for n, p in enumerate(out) if start in p]; assert len(k) == 1, start
    a, b = out[k[0]].split(start); out[k[0]:k[0] + 1] = [a.strip(), (start + b).strip()]
split("In the interval, he went up")
def typo(t):
    t = t.replace("--", "—").replace("_", "")
    t = re.sub(r" \. \. \.( \.)?", "…", t)
    t = re.sub(r"\. \. \.( \.)?", "…", t)
    t = re.sub(r'(^|[\s(—])"', r"\1“", t).replace('"', "”")
    t = re.sub(r"(^|[\s(—“])'", r"\1‘", t).replace("'", "’")
    return re.sub(r"^ONE ", "One ", t)
fix = ("What can I do for you,\" said", "What can I do for you?\" said")     # a misprint of the Gutenberg file
assert sum(fix[0] in p for p in out) == 1
out = [typo(p.replace(*fix)) for p in out]
ru = json.load(open("source_clean.json"))[0]["paragraphs"]
print(len(ru), len(out))
for n in range(max(len(ru), len(out))):
    print(n + 1, "|", ru[n][:45] if n < len(ru) else "", "|", out[n][:60] if n < len(out) else "")
assert len(ru) == len(out)
json.dump({"I": out}, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
