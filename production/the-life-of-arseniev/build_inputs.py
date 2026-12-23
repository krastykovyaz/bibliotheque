#!/usr/bin/env python3
"""tr/NN_*.txt ("== part | EN title | RU title", then one English line per Russian paragraph, "§ " rows copied) -> translation_en.json and titles.json.
Asserts the same parts and paragraph counts as source_clean.json (the Russian is never changed). Voice scripts are NOT built here (voicing comes later)."""
import glob, json, re
src = json.load(open("source_clean.json", encoding="utf-8"))
KEYS = [x["part"] for x in src]
T, titles = {}, {}
for f in sorted(glob.glob("tr/[0-9]*.txt")):
    part = None
    for line in open(f, encoding="utf-8").read().split("\n"):
        if not line.strip():
            continue
        if line.startswith("== "):
            k, en, ru = [b.strip() for b in line[3:].split("|")]
            assert k not in T, k
            part = k; T[k] = []; titles[k] = (en, ru); continue
        T[part].append(line.strip())
assert set(T) == set(KEYS), set(KEYS) ^ set(T)
T = {k: T[k] for k in KEYS}
for x in src:
    assert len(T[x["part"]]) == len(x["paragraphs"]), x["part"]
    for ru, en in zip(x["paragraphs"], T[x["part"]]):
        assert ru.startswith("§ ") == en.startswith("§ "), x["part"]
json.dump(T, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(titles, open("titles.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
W = r"[^\W\d_]+(?:[-’'][^\W\d_]+)*"
words = lambda s: len(re.findall(W, s))
we = sum(words(p) for ps in T.values() for p in ps if not p.startswith("§"))
wr = sum(words(p) for x in src for p in x["paragraphs"] if not p.startswith("§"))
print(len(T), "parts;", sum(map(len, T.values())), "paragraphs; RU words", wr, "| EN words", we, "| about", round(we / 150), "min at 150 wpm")
