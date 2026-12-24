#!/usr/bin/env python3
"""raw/ru_*.wiki (ru.wikisource, «Униженные и оскорблённые», text of the Russian Virtual Library, Collected Works in 15 vols, Leningrad, Nauka, 1989, vol. 4)
-> source_clean.json: keys "1.I".."4.IX" (part . chapter) and "E". Only markup is removed: the editors' notes (<ref>), templates, links; hard line wraps inside a paragraph
are joined; the lines of the verse in I.XV stay as lines ("\\n") of one paragraph. Wording is unchanged."""
import glob, json, re
ROM = "I II III IV V VI VII VIII IX X XI XII XIII XIV XV".split()
KEYS = [f"{p}.{c}" for p, n in ((1, 15), (2, 11), (3, 10), (4, 9)) for c in ROM[:n]] + ["E"]
parts = []
for key, f in zip(KEYS, sorted(glob.glob("raw/ru_*.wiki"))):
    b = open(f, encoding="utf-8").read().split("__NOEDITSECTION__")[1].split("== Примечания ==")[0]
    b = re.sub(r"<ref[^>]*?/>", "", b); b = re.sub(r"<ref[^>]*>.*?</ref>", "", b, flags=re.S)
    b = re.sub(r"\{\{(?:lang|langi)\|[a-z]+\|([^{}]*)\}\}", r"\1", b)
    b = re.sub(r"\{\{razr\|([^{}]*)\}\}", r"\1", b)
    b = re.sub(r"\[\[Категория:[^\]]*\]\]|</?nowiki>|</?big>|<references ?/>|^=+[^=\n]+=+\s*$", "", b, flags=re.M)
    verses = []
    def verse(m):
        lines = [x.strip() for x in re.sub(r"<br ?/?>", "", m.group(1)).split("\n") if x.strip()]
        verses.append("\n".join(lines)); return f"\n\n@@{len(verses) - 1}\n\n"
    b = re.sub(r'<div[^>]*class="verse">(.*?)</div>', verse, b, flags=re.S)
    b = re.sub(r"</?div[^>]*>|<br ?/?>", "\n\n", b)
    assert "{{" not in b and "<" not in b, (key, b[max(0, b.find("<") - 50):b.find("<") + 50])
    ps = []
    for block in re.split(r"\n\s*\n", b):
        lines = [x.strip() for x in block.split("\n") if x.strip()]
        cur = ""
        for x in lines:
            if cur and (not re.search(r"[.!?…:»]$", cur) or x[:1].islower()): cur += " " + x
            else:
                if cur: ps.append(cur)
                cur = x
        if cur: ps.append(cur)
    ps = [p for p in ps if p != "----"]     # the wiki's horizontal rule at the end of a page
    ps = [verses[int(p[2:])] if p.startswith("@@") else re.sub(r"[ \t]+", " ", p) for p in ps]
    parts.append({"part": key, "paragraphs": ps})
json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(parts), sum(len(x["paragraphs"]) for x in parts), "paragraphs", sum(len(p.split()) for x in parts for p in x["paragraphs"]), "words")
