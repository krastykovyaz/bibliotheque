#!/usr/bin/env python3
"""raw/pg1944.txt (Constance Garnett, The Witch and Other Stories) -> translation_en.json, one paragraph per Russian paragraph.
Only the typography is changed. Run in this folder."""
import re, json
L = open("raw/pg1944.txt", encoding="utf-8-sig").read().replace("\r\n", "\n")
i = [m.end() for m in re.finditer(r"^A MALEFACTOR\n", L, re.M)][-1]
body = L[i:L.index("\nPEASANTS\n", i)]
out = [" ".join(p.split()) for p in body.split("\n\n") if p.strip()]
def typo(t):
    t = t.replace("--", "—")
    t = re.sub(r"([.!?])\.\.\.", r"\1…", t).replace("....", "…").replace("...", "…")
    t = re.sub(r'(^|[\s(—])"', r"\1“", t).replace('"', "”")
    t = re.sub(r"(^|[\s(—“])'", r"\1‘", t).replace("'", "’")
    return re.sub(r"^AN ", "An ", t)
out = [typo(p) for p in out]
ru = json.load(open("source_clean.json", encoding="utf-8"))[0]["paragraphs"]
assert len(ru) == len(out), (len(ru), len(out))
json.dump({"I": out}, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(out), "paragraphs")
