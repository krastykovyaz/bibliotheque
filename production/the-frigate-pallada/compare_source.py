#!/usr/bin/env python3
"""Word-by-word comparison of source_clean.json (az.lib.ru) with ru.wikisource: ch. I with «Том 1/I» (Nauka 1997), ch. II with the Wikisource page «Том 1» (cut at the chapter).
Prints every difference (context) to compare_report.txt."""
import json, re, html, difflib, sys
sys.dont_write_bytecode = True
src = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
tok = lambda s: re.findall(r"[а-яёa-z0-9]+(?:-[а-яёa-z0-9]+)*", s.lower().replace("ё", "е"))


def ws_paras(f):
    t = json.load(open(f))["parse"]["text"]["*"]
    t = re.sub(r'<sup[^>]*class="reference".*?</sup>', "", t, flags=re.S)
    t = re.sub(r'<(style|table)[^>]*>.*?</\1>', "", t, flags=re.S)
    return [html.unescape(re.sub(r"<[^>]+>", "", p)).replace("\xa0", " ").strip() for p in re.findall(r"<p[^>]*>(.*?)</p>", t, re.S)]


def run(key, other, out):
    a = tok(" ".join(src[key])); b = tok(" ".join(other))
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    n = 0
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal": continue
        n += 1
        out.write(f"[{key}] {op}: AZ «{' '.join(a[max(0,i1-4):i1])} [[{' '.join(a[i1:i2])}]] {' '.join(a[i2:i2+3])}»   WS «[[{' '.join(b[j1:j2])}]]»\n")
    out.write(f"## {key}: {len(a)} words az, {len(b)} words ws, {n} differences\n")


out = open("compare_report.txt", "w", encoding="utf-8")
p1 = ws_paras("raw/ws_1_I.json")
# trim Wikisource ch I to the text
txt = " ".join(p1)
i = txt.find("Меня удивляет, как могли вы не получить")
j = txt.find("Атлантический океан и остров Мадера →", i)
run("I", [txt[i:j if j > 0 else None]], out)
pt = ws_paras("raw/ws_tom1.json")
txt = "\n".join(pt)
i = txt.find("С 6 по 18 января 1853")
j = txt.find("23 января 1853", i)
run("II", [txt[i:j + 20]], out)
out.close()
print(open("compare_report.txt", encoding="utf-8").read()[-300:])
