#!/usr/bin/env python3
"""raw/ws_{I,II,III}.wiki (ru.wikisource «Нос (Гоголь)», chapters I-III) -> source_clean.json. Only wiki markup and the
wiki editors' footnote are removed. FIXES are the obvious
scanning errors, checked against ilibrary.ru/text/76."""
import json, re

FIXES = {
    "I": [("с запыленною щекою", "с намыленною щекою"), ("подошевши проворно", "подошедши проворно")],
    "II": [("что-будь было", "что-нибудь было"), ("неизьяснимого", "неизъяснимого"), ("виноватый в преступлений", "виноватый в преступлении")],
    "III": [("{{lang|fr|рar amour}}", "par amour")],          # the markup, and a Cyrillic «р» inside the French word
}
out = []
for part, fixes in FIXES.items():
    s = open(f"raw/ws_{part}.wiki", encoding="utf-8").read()
    s = s[s.index('<div class="indent">'):s.index("[[Категория")]
    s = re.sub(r"<ref>.*?</ref>", "", s, flags=re.S)       # the editors' footnote (the French «par amour»)
    for a, b in fixes:
        assert s.count(a) == 1, (a, s.count(a))
        s = s.replace(a, b)
    s = s.replace("{{акут}}", "́").replace("\xa0", " ").replace("&nbsp;", " ")
    paragraphs = []
    for line in s.split("\n"):
        line = re.sub(r"<[^>]+>|''", "", line)
        line = re.sub(r"^\s*:+", "", line)                    # the indented signatures of the two letters
        line = re.sub(r"[ \t ]+", " ", line).strip()
        if not line or line == "----":
            continue
        assert not re.search(r"[{}<>\[\]|=]|&#", line), line
        paragraphs.append(line)
    out.append({"part": part, "paragraphs": paragraphs, "other_blocks": []})
json.dump(out, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print({x["part"]: len(x["paragraphs"]) for x in out}, sum(len(p.split()) for x in out for p in x["paragraphs"]), "words")
