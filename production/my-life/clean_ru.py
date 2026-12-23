#!/usr/bin/env python3
"""raw/ws_main.wiki (ru.wikisource.org «Моя жизнь (Чехов)», text of the PSS vol. 9 via FEB) -> raw/ru_parts.json (chapters I-XX, paragraphs). Markup only is removed, words are not changed."""
import json, re
raw = open("raw/ws_main.wiki", encoding="utf-8").read()
raw = raw[raw.index("__NOTOC__"):raw.index("== Примечания ==")]
raw = re.sub(r"<ref[^>]*>.*?</ref>", "", raw, flags=re.S)
raw = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", raw)
raw = re.sub(r"\{\{lang\|\w+\|+([^}]*)\}\}", r"\1", raw)
raw = re.sub(r"</?poem>", "", raw)
raw = raw.replace("\u0301", "").replace("&nbsp;", " ").replace("''", "").replace("__NOTOC__", "")
parts = re.split(r"(?m)^== ([IVX]+) ==\s*$", raw)
out = []
for k, body in zip(parts[1::2], parts[2::2]):
    paras = [re.sub(r"\s+", " ", p).strip() for p in re.split(r"\n\s*\n", body)]
    out.append({"part": k, "paragraphs": [p for p in paras if p]})
# FIXES: obvious scan errors of the FEB text, found by comparing with the az.lib.ru text (raw/ws_v2.wiki) and by reading. (part, paragraph, old, new), each asserted present exactly once; nothing else in the text is touched.
FIXES = [
    ("II", 37, "нравственного чистотой", "нравственною чистотой"),
    ("III", 6, "По сторонам долга,", "По сторонам дома,"),
    ("III", 11, "прошлого осенью", "прошлою осенью"),
    ("V", 20, "своего приемыша — Что", "своего приемыша. — Что"),
    ("V", 31, "короткие в тревожные", "короткие и тревожные"),
    ("XVII", 18, "сцепы", "сцены"),
    ("XIX", 37, "уехала ?", "уехала?"),
]
for x in out:
    for part, n, old, new in FIXES:
        if x["part"] == part:
            p = x["paragraphs"][n - 1]
            assert p.count(old) == 1, (part, n, old)
            x["paragraphs"][n - 1] = p.replace(old, new)
json.dump(out, open("raw/ru_parts.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for x in out:
    print(x["part"], len(x["paragraphs"]), sum(len(p.split()) for p in x["paragraphs"]))
bad = [p[:80] for x in out for p in x["paragraphs"] if re.search(r"[{}<>\[\]|=]|\d", p)]
print("suspect:", len(bad)); print("\n".join(bad[:30]))
