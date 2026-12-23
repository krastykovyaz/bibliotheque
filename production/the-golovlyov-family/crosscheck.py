#!/usr/bin/env python3
"""Compares source_clean.json word by word with the az.lib.ru page the Wikisource pages were taken from (argument: that page as UTF-8 HTML) -> review/crosscheck.txt."""
import difflib, html, json, re, sys


def words(s):
    return re.findall(r"[^\W_]+", s.replace("\u0301", "").replace("ё", "е").replace("Ё", "Е"))


x = open(sys.argv[1], encoding="utf-8").read()
x = x[x.index("Однажды бурмистр из дальней вотчины"):]
x = x[:x.index("последний представитель выморочного рода")] + x[x.index("последний представитель выморочного рода"):].split("<!--")[0]
x = html.unescape(re.sub(r"<[^>]+>", " ", x))
a = words(" ".join(p for d in json.load(open("source_clean.json", encoding="utf-8")) for p in d["paragraphs"]))
b = words(x)
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
out = [f"{' '.join(a[max(0, i1 - 5):i1])} [{' '.join(a[i1:i2])[:200]} -> {' '.join(b[j1:j2])[:200]}] {' '.join(a[i2:i2 + 5])}" for t, i1, i2, j1, j2 in sm.get_opcodes() if t != "equal"]
open("review/crosscheck.txt", "w", encoding="utf-8").write("\n".join(out) + "\n")
print(len(a), "words here,", len(b), "there,", len(out), "differences")
