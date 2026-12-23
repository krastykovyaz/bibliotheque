#!/usr/bin/env python3
"""Independent check: the words of raw/clean.json against the rendered Wikisource HTML of each chapter."""
import re, json, html, difflib
for c in json.load(open("raw/clean.json", encoding="utf-8")):
    t = open(f"raw/ch{c['num']:02d}.html", encoding="utf-8").read()
    t = re.sub(r"<style.*?</style>|<!--.*?-->", " ", t, flags=re.S)
    t = re.sub(r'<ol class="references".*?</ol>', " ", t, flags=re.S)
    t = re.sub(r'<sup[^>]*class="reference".*?</sup>', "", t, flags=re.S)
    t = re.sub(r'<span[^>]*pagenumber.*?</span>(\s*</span>)?', "", t, flags=re.S)
    t = re.sub(r"</?(p|div|br|dd|dl|li|h\d|table|tr|td)[^>]*>", " ", t)
    t = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\xa0", " ").replace("́", "").replace("̀", "")
    a, b = " ".join(c["paras"]).split(), t.split()
    ops = [o for o in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if o[0] != "equal"]
    for tag, i1, i2, j1, j2 in ops:
        if i1 == 0 and i2 == 0: continue            # navigation header before the text
        if i1 == len(a): continue                   # footer after the text
        print(c["num"], tag, a[i1:i2][:12], b[j1:j2][:12])
