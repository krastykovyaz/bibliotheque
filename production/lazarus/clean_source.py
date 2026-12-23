#!/usr/bin/env python3
"""raw/wikisource.wiki (ru.wikisource.org, "Елеазар (Андреев)", taken from az.lib.ru, text of the Collected Works in six volumes, vol. 2, Moscow, 1990)
-> source_clean.json. The paragraphing of the long passage in part III follows az.lib.ru (raw/az_lib_text_0360.html), where Wikisource runs six
paragraphs together. Only the listed faults are changed. "§ " marks a line that is printed but not read aloud (the divider and the author's date)."""
import json, re

FIXES = [("смысла ирадостей ее", "смысла и радостей ее"), ("так нежночарующ был взор", "так нежно-чарующ был взор"),
         # two paragraph breaks lost in both copies
         ("Я не могу думать! Я не могу думать! Так погибало", "Я не могу думать! Я не могу думать!\n\nТак погибало"),
         ("когда входил? Елеазар равнодушно ответил:", "когда входил?\n\nЕлеазар равнодушно ответил:")]
SPLITS = ["ибо та великая тьма", "во все тела проникала", "ибо та великая пустота", "в пустоте расстилали", "ибо не стало времени"]

raw = open("raw/wikisource.wiki", encoding="utf-8").read()
body = raw[raw.index("== I =="):raw.index("== Примечания ==")]
body = body.replace("{{---|width=30%}}", "\n\n§ * * *\n\n").replace("::Август 1906 г.", "\n\n§ Август 1906 г.")
body = re.sub(r"</?div[^>]*>", "\n\n", body)
for a, b in FIXES:
    assert body.count(a) == 1, (a, body.count(a))
    body = body.replace(a, b)
for s in SPLITS:
    assert body.count("; " + s) == 1, s
    body = body.replace("; " + s, ";\n\n" + s)
parts = []
for block in re.split(r"\n\s*\n", body):
    p = re.sub(r"\s+", " ", block).strip()
    if not p:
        continue
    m = re.fullmatch(r"== ([IVX]+) ==", p)
    if m:
        parts.append({"part": m.group(1), "paragraphs": []})
        continue
    assert not re.search(r"[{}<>=\[\]\"]|--", p), p
    parts[-1]["paragraphs"].append(p)
assert [x["part"] for x in parts] == ["I", "II", "III", "IV", "V", "VI"]
json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
words = sum(len(re.findall(r"[^\W\d_]+(?:-[^\W\d_]+)*", p)) for x in parts for p in x["paragraphs"])
print("parts", len(parts), "| paragraphs", [len(x["paragraphs"]) for x in parts], "| words", words)
