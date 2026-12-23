#!/usr/bin/env python3
"""raw/il1-3.html (ilibrary.ru/text/486, pages 1-3, after «Библиотека всемирной литературы», 1975) -> source_clean.json.
The text is kept exactly as published there: no corrections were needed. The three parts are the author's own (I, II, III);
the empty spacer paragraph before the legend of Larra and the site's own excerpt headings are left out."""
import html, json, re

parts = []
for i in (1, 2, 3):
    t = open(f"raw/il{i}.html", "rb").read().decode("cp1251")
    for m in re.finditer(r"<(h2|z)\b[^>]*>(.*?)</\1>", t[t.index("<h2>"):], re.S):
        x = re.sub(r"<[^>]+>", "", m.group(2)).replace("&#151;", "—").replace("&#133;", "...")
        x = re.sub(r"\s+", " ", html.unescape(x)).strip()
        if m.group(1) == "h2":
            parts.append({"part": x, "paragraphs": []})
        elif x:
            parts[-1]["paragraphs"].append(x)
assert [p["part"] for p in parts] == ["I", "II", "III"]
assert not any(re.search(r"[<>&]|[\x80-\x9f]", x) for p in parts for x in p["paragraphs"])
json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print({p["part"]: len(p["paragraphs"]) for p in parts})
