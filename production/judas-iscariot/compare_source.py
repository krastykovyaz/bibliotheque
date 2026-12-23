#!/usr/bin/env python3
"""source_clean.json (ilibrary base) against raw/az.html (az.lib.ru, same text as Wikisource), word by word, ignoring punctuation, paragraph breaks, ё/е, hyphen leftovers.
Prints the remaining word differences (az scan errors and the fixes made)."""
import difflib, html, json, re
def words(s): return re.findall(r"\w+", s.lower().replace("ё", "е").replace("́", ""))
raw = open("raw/az.html", "rb").read().decode("cp1251")
raw = raw[raw.index("<b>I </b>"):raw.index("24 февраля 1907")]
az = [html.unescape(re.sub(r"<[^>]+>", "", m)).replace("\xa0", " ") for m in re.findall(r"<dd>(.*?)(?=\n<dd>|\n*<h4|\Z)", raw, flags=re.S)]
a = [w for p in az for w in words(p.replace("-- ", " ").replace("-\n", ""))]
b = [w for x in json.load(open("source_clean.json")) for p in x["paragraphs"] for w in words(p)]
sm = difflib.SequenceMatcher(None, b, a, autojunk=False)
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag != "equal":
        print(tag, "SRC:", " ".join(b[max(0, i1 - 4):i2 + 3]), "|| AZ:", " ".join(a[max(0, j1 - 4):j2 + 3]))
