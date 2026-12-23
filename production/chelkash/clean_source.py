#!/usr/bin/env python3
"""raw/il1-4.html (https://ilibrary.ru/text/487/p.1..4/index.html) -> source_clean.json.
The story opens with an unnumbered description of the harbour, followed by chapters I-III. The opening stands at the head of part I,
closed by an ornament ("§ ⁂"), so that the author's numbering of the chapters is kept."""
import html, json, re

# obvious scanning errors, each checked against the Russian Wikisource copy: (old, new)
FIXES = [("еще рал попросил", "еще раз попросил"), ("а Чел-каш толкал", "а Челкаш толкал"), ("крикнул сквозь смех; «Ах", "крикнул сквозь смех: «Ах"),
         ("подумав, сказал; —", "подумав, сказал: —"), ("..Впереди лодки", "...Впереди лодки"), ("шептал Он под шум", "шептал он под шум"),
         ("а я бы — к землю!", "а я бы — в землю!")]


def page(n):
    s = open(f"raw/il{n}.html", "rb").read().decode("cp1251")
    s = s[s.find('<div id="text"'):s.find('<div id="btmex"')]
    out = []
    for m in re.finditer(r"<z[^>]*>(.*?)</z>", s, re.S):
        t = m.group(1)
        verse = re.findall(r"<v>(.*?)</v>", t, re.S)
        lines = [" ".join(html.unescape(re.sub(r"<[^>]+>", "", x).replace("&#151;", "—")).split()) for x in (verse or [t])]
        out.append("\n".join(lines))
    return out


pro, one, two, three = (page(n) for n in (1, 2, 3, 4))
parts = [("I", pro + ["§ ⁂"] + one), ("II", two), ("III", three)]
done = {a: 0 for a, _ in FIXES}
out = []
for k, ps in parts:
    new = []
    for t in ps:
        for a, b in FIXES:
            if a in t and not (a.startswith("..") and "..." + a[2:] in t):
                t = t.replace(a, b); done[a] += 1
        new.append(t)
    out.append({"part": k, "paragraphs": new})
assert all(v == 1 for v in done.values()), done
json.dump(out, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print([len(x["paragraphs"]) for x in out], sum(len(p.split()) for x in out for p in x["paragraphs"] if p != "§ ⁂"), "words")
