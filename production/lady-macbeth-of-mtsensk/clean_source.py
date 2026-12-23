#!/usr/bin/env python3
"""raw/v1.wiki (ru.wikisource «Леди Макбет Мценского уезда (Лесков)», after the 1956 eleven-volume Collected Works, vol. 1) -> source_clean.json.
Only wiki markup is removed. The editors' footnotes are dropped, the author's own footnote stays in square brackets, the epigraph and the
divider in chapter XV are "§ " paragraphs. FIXES are obvious scanning errors, each checked against the second wikisource copy (raw/v2.wiki)."""
import json, re

FIXES = [("на весу ни чего", "на весу ничего"), ("Сережа, ни когда", "Сережа, никогда"), ("что со всем даже", "что совсем даже"),
         ("вскочила: ни кого", "вскочила: никого"), ("они не нужны- то кому", "они не нужны-то кому"), ("завешенными пустыми ресницами", "завешенными густыми ресницами"),
         ("лень оказать кому-нибудь", "лень сказать кому-нибудь"), ("к равней обедне", "к ранней обедне"), ("с облошенных", "с облощенных"),
         ("обстоятелъства", "обстоятельства"), ("а я в тем только", "а я в том только"), ("пошла жаловаться. Думе", "пошла жаловаться Думе"),
         ("за нее посовестился,", "за нее посовестился.")]
KEYS = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV", "XV"]

s = open("raw/v1.wiki", encoding="utf-8").read()
s = s[s.index("=== ГЛАВА ПЕРВАЯ ==="):s.index("== Примечания ==")]
s = re.sub(r"<ref>(.*?)</ref>", lambda m: " [" + m[1].replace("''", "").strip() + "]" if "Прим. автора" in m[1] else "", s, flags=re.S)
s = re.sub(r"<poem>(.*?)</poem>", lambda m: "\n\n\x02" + "\x01".join(l.strip() for l in m[1].strip().split("\n") if l.strip()) + "\n\n", s, flags=re.S)
s = s.replace("{{---|12em|2em}}", "\n\n§ ⁂\n\n").replace("&#769;", "́").replace("&nbsp;", " ").replace("\xa0", " ")
for a, b in FIXES:
    assert s.count(a) == 1, (a, s.count(a))
    s = s.replace(a, b)
out = []
for key, chunk in zip(KEYS, re.split(r"(?m)^=== ГЛАВА [^=]*===\s*$", s)[1:]):
    ps = []
    for p in re.split(r"\n\s*\n", chunk):
        p = re.sub(r"[ \t]+", " ", p.strip()).replace("''", "")
        p = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", p)
        if p:
            ps.append(p[1:].replace("\x01", "\n") if p.startswith("\x02") else p)
    out.append({"part": key, "paragraphs": ps, "other_blocks": []})
out[0]["paragraphs"].insert(0, "§ «Первую песенку зардевшись спеть». Поговорка.")
for x in out:
    for p in x["paragraphs"]:
        assert not re.search(r"[A-Za-z{}<>|=]|&#", p), p
json.dump(out, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print({x["part"]: len(x["paragraphs"]) for x in out}, sum(len(p.split()) for x in out for p in x["paragraphs"]), "words")
