#!/usr/bin/env python3
"""A Prisoner in the Caucasus (Tolstoy, 1872): source_clean.json (Russian text of ru.wikisource.org, raw/v.wiki, footnotes removed) and
translation_en.json (Louise and Aylmer Maude, raw/maude.txt, cut into the Russian paragraphs). Run from this folder."""
import json, re
t = open("raw/v.wiki", encoding="utf-8").read()
t = t[t.index("== I =="):t.index("== Примечания ==")]
t = re.sub(r"<ref>.*?</ref>", "", t, flags=re.S)                     # footnotes: editorial notes (and Tolstoy's one note on «аул», kept in our glossary)
n_br = len(re.findall(r" \[На полдни[^\]]*\]", t)); assert n_br == 1
t = re.sub(r" \[На полдни[^\]]*\]", "", t).replace("''", "").replace("&nbsp;", " ").replace("\xa0", " ")
KEYS = ["I", "II", "III", "IV", "V", "VI"]
chunks = re.split(r"^== *([IV]+) *==\s*$", t, flags=re.M)[1:]
assert chunks[0::2] == KEYS
RU = {k: [re.sub(r"\s+", " ", p).strip() for p in body.split("\n\n") if p.strip()] for k, body in zip(chunks[0::2], chunks[1::2])}
assert not any(re.search(r"[<>\[\]{}|]", p) for v in RU.values() for p in v)

# ---- the English: the six chapters of Maude, footnote marks and page marks removed
lines = open("raw/maude.txt", encoding="utf-8").read().split("\n")
body = lines[lines.index(next(l for l in lines if l.startswith("An officer named"))):]
body = body[:body.index("(Written in 1870.)")]
EN, cur = {"I": []}, "I"
for l in body:
    if l in ("ii", "iii", "iv", "v", "vi"): cur = l.upper(); EN[cur] = []
    else: EN[cur].append(l)
def clean(s):
    s = re.sub(r"\[\d\]", "", s.replace("\u200b", "").replace("\ufeff", ""))
    for a, b in (("the Nógay,", "the Nogáy,"), ("wagging his tail They", "wagging his tail. They")): s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()
EN = {k: clean(" ".join(v)) for k, v in EN.items()}
assert "wagging his tail. They" in EN["V"]

# ---- one English beginning for every Russian paragraph, in order
A = {}
exec(open("anchors.py", encoding="utf-8").read())
T = {}
for k in KEYS:
    s, pos, at = EN[k], [], 0
    for a in A[k]:
        if a is None: pos.append(None); continue
        i = s.find(a, at)
        if i < 0: raise SystemExit(f"{k}: not found: {a!r} after {s[at-80:at+80]!r}")
        pos.append(i); at = i + len(a)
    real = [p for p in pos if p is not None]
    assert real[0] == 0, k
    ends = dict(zip(real, real[1:] + [len(s)]))
    T[k] = [s[p:ends[p]].strip() if p is not None else None for p in pos]
    assert "".join("".join(x.split()) for x in T[k] if x) == "".join(s.split())

# ---- the few places where the cut needs our own words (noted in the credits)
def fix(k, n, old, new):
    assert old in T[k][n - 1], (k, n, old, T[k][n - 1])
    T[k][n - 1] = T[k][n - 1].replace(old, new)
def at(k, start): return next(i for i, x in enumerate(T[k], 1) if x and x.startswith(start))
# omitted by the Maudes, translated for this edition:
fix("II", at("II", "Zhílin followed"), "They ate both cakes and butter with their hands.", "They ate both cakes and butter with their hands, and their hands were all buttery.")
i = T["V"].index(None); T["V"][i] = "Kostílin said:"
fix("V", i + 2, "'Go on alone,' said Kostílin. 'Why", "'Go on alone. Why")
fix("I", at("I", "He tried to rise"), "tied them with a Tartar knot.", "tied them with a Tartar knot, and dragged him to the saddle.")
# sentences that Maude joins and the Russian sets in two paragraphs (only the joint is changed):
n = at("II", "and Zhílin looked at his master"); fix("II", n, "and Zhílin", "Zhílin"); fix("II", n - 1, ",'", ".'")
n = at("IV", "And he turned towards"); fix("IV", n, "And he turned", "Then he turned")
n = at("V", "and waited a long time"); fix("V", n, "and waited", "They waited"); T["V"][n - 2] = T["V"][n - 2].rstrip(",") + "."

for k in KEYS:
    assert len(T[k]) == len(RU[k]), (k, len(T[k]), len(RU[k]))
    assert all(T[k]), k
json.dump([{"part": k, "paragraphs": RU[k]} for k in KEYS], open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(T, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
with open("raw/aligned.txt", "w", encoding="utf-8") as f:
    for k in KEYS:
        for i, (r, e) in enumerate(zip(RU[k], T[k]), 1): f.write(f"{k}.{i} [{len(r.split())}/{len(e.split())}]\nR {r}\nE {e}\n")
print({k: len(RU[k]) for k in KEYS}, "RU words", sum(len(p.split()) for v in RU.values() for p in v), "EN words", sum(len(p.split()) for v in T.values() for p in v))
