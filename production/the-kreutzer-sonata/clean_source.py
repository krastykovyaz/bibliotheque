#!/usr/bin/env python3
"""raw/wikisource.wiki (ru.wikisource.org «Крейцерова соната (Толстой)», 28 chapters; a copy of az.lib.ru/t/tolstoj_lew_nikolaewich/text_0240.shtml) -> source_clean.json.
Compared word for word with raw/az_lib_ru_cp1251.html (see compare_source.py). The Wikisource text already has several scan errors of lib.ru corrected;
the remaining fixes are in FIXES below (each restores a word or a letter; no word is ever deleted, the Russian is otherwise exactly as published).
Wikisource footnotes (translations of «Wein, Weib und Gesang», «crescendo») and templates are removed. The three epigraph lines (Matthew) open part I as "§ " heading lines.
The «Послесловие к Крейцеровой сонате» is a separate piece in the standard text (it is not in this file) and is not included."""
import json, re

ROM = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII", "XVIII", "XIX", "XX", "XXI", "XXII", "XXIII", "XXIV", "XXV",
       "XXVI", "XXVII", "XXVIII"]
EPI = ["А я говорю вам, что всякий, кто смотрит на женщину с вожделением, уже прелюбодействовал с нею в сердце своем. (Матфея V, 28)",
       "Говорят ему ученики его: если такова обязанность человека к жене, то лучше не жениться.",
       "Он же сказал им: не все вмещают слово сие: но кому дано. Ибо есть скопцы, которые из чрева матернего родились так, и есть скопцы, которые сделали себя сами скопцами для царства небесного. Кто может вместить, да вместит. (Матфея XIX, 10, 11, 12)"]
FIXES = []   # (chapter, wrong, right): filled in below after comparing the two copies


def body(raw):
    raw = raw.split("== I ==", 1)[1].split("== Примечания ==")[0]
    raw = re.sub(r"<ref>.*?</ref>", "", raw, flags=re.S)
    parts = re.split(r"(?m)^== ([IVX]+) ==\s*$", "== I ==\n" + raw)
    return parts


def clean(txt):
    txt = txt.replace("&nbsp;", " ")
    m = re.search(r".{0,30}(?:\{\{|\[\[|<|''|\|\}).{0,30}", txt)
    assert not m, m and m.group(0)
    return [p for p in (re.sub(r"\s+", " ", p).strip() for p in txt.split("\n")) if p]


if __name__ == "__main__":
    parts = body(open("raw/wikisource.wiki", encoding="utf-8").read())
    out = []
    for i in range(1, len(parts), 2):
        k, txt = parts[i], parts[i + 1]
        for ch, a, b in FIXES:
            if ch == k:
                assert txt.count(a) >= 1, (k, a)
                txt = txt.replace(a, b)
        paras = clean(txt)
        out.append({"part": k, "paragraphs": ([f"§ {e}" for e in EPI] if k == "I" else []) + paras})
    assert [x["part"] for x in out] == ROM, [x["part"] for x in out]
    json.dump(out, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print([len(x["paragraphs"]) for x in out], sum(len(p.split()) for x in out for p in x["paragraphs"] if not p.startswith("§ ")), "words")
