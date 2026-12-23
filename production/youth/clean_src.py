#!/usr/bin/env python3
"""Cleans raw/chNN.wiki (Wikisource wikitext) into raw/clean.json: [{num, title, paras}]. Words are not changed:
only wiki markup, editorial footnotes (translations of the foreign phrases) and stress marks are removed."""
import re, json, html
out = []
TITLES = {}
for i in range(1, 46):
    w = open(f"raw/ch{i:02d}.wiki", encoding="utf-8").read()
    head = re.search(r"\{\{h2\|(.*?)\}\}\s*\n|^== *(.*?) *== *$", w.split("<onlyinclude>")[0].replace("{{roman|%d}}" % i, ""), flags=re.M)
    body = w.split("<onlyinclude>")[1].split("</onlyinclude>")[0]
    body = re.sub(r"<ref[^>]*>.*?</ref>|<references\s*/>", "", body, flags=re.S)
    body = re.sub(r"\{\{lang\|fr\|(.*?)\}\}", r"\1", body)
    body = re.sub(r"\{\{right\|(.*?)\}\}", r"\n\n\1", body)
    body = re.sub(r"<br\s*/?>", "\n\n", body)
    body = re.sub(r"</?div[^>]*>", "\n\n", body)
    body = re.sub(r"'{2,}", "", body)
    body = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", body)
    body = html.unescape(body).replace("\xa0", " ").replace("́", "").replace("̀", "")
    paras = [re.sub(r"\s+", " ", p).strip() for p in re.split(r"\n\s*\n", body)]
    paras = [p for p in paras if p and p not in ("*", "* * *", "----")]
    assert not any(re.search(r"\{\{|\}\}|<|\[\[|__|^[:;*#=]", p) for p in paras), (i, [p for p in paras if re.search(r"\{\{|\}\}|<|\[\[|__|^[:;*#=]", p)])
    title = head.group(1) or head.group(2)
    title = re.sub(r"^Глава.*?(<br\s*/?>|\. )", "", title).strip()
    out.append({"num": i, "title": title, "paras": paras, "single_newlines": len(re.findall(r"[^\n]\n[^\n<{]", body.strip()))})
    print(i, title, len(paras), sum(len(p.split()) for p in paras), out[-1]["single_newlines"])
for c in out:
    c.pop("single_newlines")
    open(f"raw/ch{c['num']:02d}.txt", "w", encoding="utf-8").write("".join(f"[{j}] {p}\n\n" for j, p in enumerate(c["paras"])))
json.dump(out, open("raw/clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(sum(sum(len(p.split()) for p in c["paras"]) for c in out), sum(len(c["paras"]) for c in out))
