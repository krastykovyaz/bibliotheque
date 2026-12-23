#!/usr/bin/env python3
"""Compares source_clean.json (Wikisource, Nikonenko 2003 text) with az.lib.ru text_0050 (raw/lib.html, cp1251) word by word. Letters and digits only, ё=е, hyphens and hyphenated words
split alike; number words/digits, «т. е.»/«то есть» are listed too (the two copies differ in such things). Prints every difference as: record, the words of the az.lib.ru copy, the words of ours."""
import difflib, html, json, re
S = json.load(open("source_clean.json", encoding="utf-8"))


def lib():
    h = open("raw/lib.html", "rb").read().decode("cp1251", "replace")
    h = h[h.find("Собственно произведение"):]
    h = h[:h.find("<!--Section Ends-->")]
    out, cur = {}, None
    for t in re.findall(r"<h4>.*?</h4>|<dd>.*?(?=<dd>|<h4>|$)", h, flags=re.S):
        if t.startswith("<h4>"):
            tx = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t))).strip()
            m = re.match(r"(?:Ночь\. )?Запись (\d+)-", tx)
            if m: cur = out[str(int(m.group(1)))] = []
            continue
        if cur is None: continue
        tx = html.unescape(re.sub(r"<[^>]+>", "", re.sub(r"<img[^>]*>", " IMG ", t))).replace("\xa0", " ")
        tx = re.sub(r"\s+", " ", tx).strip()
        if tx: cur.append(tx)
    return out


def toks(s):
    s = s.lower().replace("ё", "е").replace("-", " ").replace("−", " ")
    return re.findall(r"[а-яa-z0-9]+", s)


L = lib()
n = 0
for x in S:
    a = toks(" ".join(p for p in L[x["part"]] if not p.startswith("[*]") or True))
    b = toks(" ".join(p[2:] if p.startswith("§ ") else p for p in x["paragraphs"]))
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal": continue
        n += 1
        print(f"R{int(x['part']):02d} lib: {' '.join(a[max(0, i1 - 3):i1])} [[{' '.join(a[i1:i2])}]]  |  ours: [[{' '.join(b[j1:j2])}]] {' '.join(b[j2:j2 + 2])}")
print("differences", n)
