#!/usr/bin/env python3
"""Word-by-word comparison of raw/ws_chapters.json (Wikisource) with raw/az_lib_ru_kazaki_utf8.html (az.lib.ru, converted from cp1251). Prints the differences left after
ё=е, quote/dash unification and removal of the footnotes. The two copies are of different editions in a few places (spelling, some words); see PROGRESS.md."""
import difflib, html, json, re, sys
def norm(s):
    s = s.lower().replace("ё", "е").replace("…", "...")
    s = re.sub(r"\[[^\]]*\]", " ", s)
    s = re.sub(r"[—–−\-]", " ", s); s = re.sub(r"[«»“”„\"]", " ", s)
    return re.findall(r"\w+", s)
b = open("raw/az_lib_ru_kazaki_utf8.html", encoding="utf-8").read()
s = b.find("Собственно произведение"); e = b.find("<!--Section Ends-->", s); b = re.sub(r"<!--.*?-->", "", b[s:e], flags=re.S)
parts = re.split(r'<h4><div align="center" >\s*<p >\s*<b>([IVXL]+)</b>\s*</p>\s*</div></h4>', b)
az = {parts[i]: html.unescape(re.sub(r"<[^>]+>", " ", parts[i + 1])).replace("\xa0", " ") for i in range(1, len(parts), 2)}
ws = {c["part"]: c["paragraphs"] for c in json.load(open("raw/ws_chapters.json", encoding="utf-8"))}
assert list(az) == list(ws), (list(az)[:3], list(ws)[:3])
tot = 0
for k in ws:
    a = [w for p in ws[k] for w in norm(p)]; bb = norm(az[k])
    sm = difflib.SequenceMatcher(None, a, bb, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag != "equal":
            tot += 1
            print(k, tag, "WS:", " ".join(a[max(0, i1 - 3):i2 + 3]), " || AZ:", " ".join(bb[max(0, j1 - 3):j2 + 3]))
print("differences:", tot)
