#!/usr/bin/env python3
"""raw/wikisource.wiki -> source_clean.json, checked against raw/ilibrary.html. Run in this folder."""
import re, json, html, sys
for slug in ("the-chameleon",):
    raw = open(f"raw/wikisource.wiki", encoding="utf-8").read()
    if slug=="the-chameleon": body = raw.split('<div class="indent">')[1].split("</div>")[0]
    else: body = raw[raw.index("На вокзале"):raw.index("[[Категория")]
    body = body.replace("&nbsp;", "\xa0")
    assert not re.search(r"\{\{|\[\[|<|''|&\w+;", body), slug
    ps = [re.sub(r"[ \t\r]+", " ", p).strip() for p in body.split("\n") if p.strip()]
    il = open(f"raw/ilibrary.html", "rb").read().decode("cp1251")
    il = il[il.find('<span class="vl">'):] if False else il
    il = html.unescape(re.sub(r"<[^>]+>", "", il))
    def words(t): return re.findall(r"[а-яё]+", t.lower().replace("ё","е").replace("\u0301",""))
    w = words(" ".join(ps)); wi = words(il)
    import difflib
    sm = difflib.SequenceMatcher(None, wi, w, autojunk=False)
    blocks=[b for b in sm.get_matching_blocks() if b.size>5]
    a0,a1=blocks[0].a-blocks[0].b, blocks[-1].a+blocks[-1].size
    sub = wi[max(a0,0):a1]
    print(slug, len(ps), len(w), [(t, " ".join(sub[i1:i2]), " ".join(w[j1:j2])) for t,i1,i2,j1,j2 in difflib.SequenceMatcher(None, sub, w, autojunk=False).get_opcodes() if t!="equal"])
    json.dump([{"part":"I","paragraphs":ps}], open(f"source_clean.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
    for n,p in enumerate(ps,1): print(n, p[:50])
