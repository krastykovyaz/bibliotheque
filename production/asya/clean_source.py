#!/usr/bin/env python3
"""raw/ws_main.wiki (ru.wikisource.org, «Ася (Тургенев)», chapters I-XXII; the text of turgenev.org.ru) -> source_clean.json.
Compared word for word with raw/az_asya.html (az.lib.ru, cp1251): see compare_source.py. Wikisource editors' footnotes, templates and links are removed;
each of the two verse quotations is one paragraph, its lines joined by a space. The author's chapters I-XXII are kept as published (there are no titles).
Fixes (the only ones, see FIXES): two missing opening brackets (III, VI), a doubled full stop (X), a stray stress mark (IX), two doubled dashes (XIV, XVI). The lib.ru copy has more errors of its own
(dropped full stops, «медлено», «правится», «о развалинам»); it is only used for the comparison. Neither copy prints the letter ё."""
import json, re

raw = open("raw/ws_main.wiki", encoding="utf-8").read()
raw = raw.split("== См. также ==")[0]
chunks = re.split(r"(?m)^== ([IVXL]+) ==\s*$", "\n" + raw)
# chunks: ['', 'I', body, 'II', body, ...]
ROM = chunks[1::2]
BODY = chunks[2::2]


def clean(t):
    t = re.sub(r"<ref>.*?</ref>", "", t, flags=re.S)
    t = re.sub(r"\{\{poemx1\|\|\n(.*?)\|\}\}", lambda m: re.sub(r"\s*\n\s*", " ", m.group(1).strip()), t, flags=re.S)
    t = re.sub(r"\{\{lang\|[a-z]+\|([^}]*)\}\}", r"\1", t)
    t = re.sub(r"</?div[^>]*>", "", t)
    t = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", t)
    t = t.replace("&nbsp;", " ").replace("''", "")
    m = re.search(r".{0,30}(?:\{\{|\[\[|<|\|\}).{0,30}", t)
    assert not m, m and m.group(0)
    return [p for p in (re.sub(r"\s+", " ", p).strip() for p in t.split("\n")) if p]


FIXES = [  # (old, new): obvious scanning errors of the Wikisource copy, checked against az.lib.ru; each must occur exactly once
    ("На другое утро я уже проснулся, но еще не вставал)", "На другое утро (я уже проснулся, но еще не вставал)"),   # missing opening bracket (III)
    ("подтвердившему мои догадки я ни на одно", "подтвердившему мои догадки (я ни на одно"),                    # missing opening bracket (VI)
    ("и любит.. Нет!", "и любит. Нет!"),                                                                         # doubled full stop (X)
    ("чт\u0301о вы видели", "что вы видели"),                                                                     # stray stress mark (IX)
    ("все-таки завтра, — — прибавил он", "все-таки завтра, — прибавил он"),                                         # doubled dash (XIV; lib.ru has one)
    ("простодушно, — — я не знала", "простодушно, — я не знала"),                                                  # doubled dash (XVI; lib.ru has one)
]
parts = [{"part": r, "paragraphs": clean(b)} for r, b in zip(ROM, BODY)]
for old, new in FIXES:
    hits = [(x, k) for x in parts for k, p in enumerate(x["paragraphs"]) if old in p]
    assert len(hits) == 1 and hits[0][0]["paragraphs"][hits[0][1]].count(old) == 1, old
    hits[0][0]["paragraphs"][hits[0][1]] = hits[0][0]["paragraphs"][hits[0][1]].replace(old, new)
assert len(parts) == 22 and ROM[-1] == "XXII", ROM
json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print([len(x["paragraphs"]) for x in parts], sum(len(p.split()) for x in parts for p in x["paragraphs"]), "words")
