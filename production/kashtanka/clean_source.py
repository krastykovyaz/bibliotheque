#!/usr/bin/env python3
"""raw/wikisource.txt (ru.wikisource.org, «Каштанка (Чехов)», raw wikitext, the FEB text of the academic Complete Works, vol. 6) -> source_clean.json.
Only markup is removed (headings, editor's footnotes, the spacer line before the last section); not a letter of the text is changed."""
import json, re

s = open("raw/wikisource.txt", encoding="utf-8").read()
s = s.split('<div class="text">', 1)[1].split("=== Примечания ===", 1)[0]
s = re.sub(r"<ref>.*?</ref>", "", s, flags=re.S).replace("&nbsp;", " ")
bits = re.split(r"^=== (.*?) ===\s*$", s, flags=re.M)
KEYS = ["I", "II", "III", "IV", "V", "VI", "VII"]
out = []
for k, head, body in zip(KEYS, bits[1::2], bits[2::2]):
    ps = [p.strip(" \n") for p in body.split("\n")]
    ps = [p for p in ps if p.replace(" ", "").strip()]
    out.append({"part": k, "title": re.split(r"<br ?/>", head)[1].strip(), "paragraphs": ps, "other_blocks": []})
assert len(out) == 7
for x in out:
    for p in x["paragraphs"]:
        assert not re.search(r"[<>{}\[\]&']", p), p
        # Latin letters inside Russian words would be scanning errors
        for w in re.findall(r"[A-Za-z]+", p):
            print("latin letters:", x["part"], w, "|", p[:60])
json.dump(out, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print({x["part"]: len(x["paragraphs"]) for x in out}, "| words", sum(len(p.split()) for x in out for p in x["paragraphs"]))
for x in out:
    print("==", x["part"], x["title"])
    for n, p in enumerate(x["paragraphs"], 1):
        print(f"  {n}. {p[:50]}")
