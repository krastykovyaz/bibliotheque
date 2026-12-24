#!/usr/bin/env python3
"""raw/pg66790.txt (Marian Fell, Russian Silhouettes, 1915) -> translation_en.json. Only the typography is changed. Fell's paragraphs follow
the Russian ones; where they are divided differently it is reported here. Run in this folder."""
import re, json
L = open("raw/pg66790.txt", encoding="utf-8-sig").read().replace("\r\n", "\n")
i = [m.end() for m in re.finditer(r"^ *A HORSEY NAME\n", L, re.M)][-1]
body = L[i:L.index("THE PETCHENEG[1]", i)]
out = [" ".join(p.split()) for p in body.split("\n\n") if p.strip()]
def typo(t):
    t = t.replace("_", "")
    t = re.sub(r'(^|[\s(—])"', r"\1“", t).replace('"', "”")
    t = re.sub(r"(^|[\s(—“])'", r"\1‘", t).replace("'", "’")
    return t
out = [typo(p) for p in out]
# Fell divides one Russian paragraph in two ("...went on thinking aloud." / "Steed—Charger..."): joined again
k = next(n for n, p in enumerate(out) if p.startswith("“Steed—"))
out[k - 1:k + 1] = [out[k - 1] + " " + out[k]]
assert len(out) == len(json.load(open("source_clean.json", encoding="utf-8"))[0]["paragraphs"])
json.dump({"I": out}, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(out), "paragraphs")
