#!/usr/bin/env python3
"""Compares source_clean.json word by word with the independent per-chapter transcription on ru.wikisource.org (raw/01..15.wiki) -> review/crosscheck.txt."""
import difflib, json, os, re


def words(s):
    s = s.replace("\u0301", "").replace("\xa0", " ").replace("ё", "е")
    return re.findall(r"[^\W_]+", s)


def other(i):
    x = open(f"raw/{i:02d}.wiki", encoding="utf-8").read()
    x = x[x.index("{{h2|"):]
    x = x[x.index("\n"):]
    x = x.split("== Примечания")[0]
    x = re.sub(r"\[\[Категория[^\]]*\]\]|\{\{примечания\}\}|<references\s*/?>", "", x)
    x = re.sub(r"<ref[^>]*>(.*?)</ref>", lambda m: " " + m.group(1) + " " if re.search("Изд|издател", m.group(1)) else "", x, flags=re.S)
    x = re.sub(r"\{\{(?:razr|poemx1\|)\|?([^{}]*?)\|?\}\}", r"\1", x)
    x = re.sub(r"\{\{(?:h2|right)\|([^{}]*)\}\}", r"\1", x)
    x = re.sub(r"<[^>]+>|''|\{\||\|\}|\|-|\balign=center\b|&nbsp;|&#\d+;", " ", x)
    x = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", x)
    x = x.replace("\u0301", "")
    return words(x)


os.makedirs("review", exist_ok=True)
data = json.load(open("source_clean.json", encoding="utf-8"))
out, total = [], 0
for i, d in enumerate(data, 1):
    a, b = words(" ".join(d["paragraphs"])), other(i)
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag != "equal":
            total += 1
            out.append(f"{d['part']}: {' '.join(a[max(0, i1 - 4):i1])} [{' '.join(a[i1:i2])[:300]} -> {' '.join(b[j1:j2])[:300]}] {' '.join(a[i2:i2 + 4])}")
open("review/crosscheck.txt", "w", encoding="utf-8").write("\n".join(out) + "\n")
print(total, "differences")
