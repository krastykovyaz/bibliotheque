#!/usr/bin/env python3
"""translation_en.json from tr/<part>.txt (our translation, made with AI (Claude) for this edition), one line per Russian paragraph."""
import json, re
src = json.load(open("source_clean.json", encoding="utf-8"))
T = {p["part"]: [l.strip() for l in open(f"tr/{p['part']}.txt", encoding="utf-8").read().split("\n") if l.strip()] for p in src}
bad = 0
with open("raw/aligned.txt", "w", encoding="utf-8") as f:
    for x in src:
        k = x["part"]
        if len(x["paragraphs"]) != len(T[k]):
            print("COUNT", k, len(x["paragraphs"]), len(T[k])); bad += 1
        for i, (ru, en) in enumerate(zip(x["paragraphs"], T[k]), 1):
            p, q = len(ru.split()), len(en.split())
            f.write(f"{k}.{i} [{p}/{q}]\n  {ru[:60]} … {ru[-40:]}\n  {en[:70]} … {en[-50:]}\n")
            if (p > 6 and not 0.95 <= q / p <= 1.8) or ru.startswith("§") != en.startswith("§") or (ru.startswith("—") and not en.startswith("“")):
                print("CHECK", k, i, p, q, ru[:70], "|", en[:70])
assert not bad
assert not re.search(r"[\"']|[А-Яа-яЁё]", "".join(t for v in T.values() for t in v))
json.dump(T, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print([len(v) for v in T.values()], sum(len(t.split()) for v in T.values() for t in v), "words")
