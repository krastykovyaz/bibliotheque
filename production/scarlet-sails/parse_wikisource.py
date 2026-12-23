#!/usr/bin/env python3
"""raw/page.html (action=parse of "Алые паруса (Грин)/1923") -> raw/lines.json: one line per paragraph or heading, page numbers left out."""
from html.parser import HTMLParser
import json, re


class H(HTMLParser):
    def __init__(s):
        super().__init__(); s.stack = []; s.out = []; s.cur = ""; s.skip = 0

    def flush(s):
        x = re.sub(r"[ \t\n\u200a\u2009]+", " ", s.cur).replace("\u200b", "").strip(); s.cur = ""
        if x:
            s.out.append(x)

    def handle_starttag(s, tag, a):
        a = dict(a)
        if tag == "br":
            if not s.skip:
                s.flush()
            return
        if tag in ("img", "meta", "link", "hr", "input"):
            if tag == "hr" and not s.skip:
                s.flush(); s.out.append("<HR>")
            return
        sk = tag in ("style", "script") or any(c in a.get("class", "") for c in ("pagenum", "ws-noexport", "mw-editsection", "errortiptext"))
        s.stack.append((tag, sk)); s.skip += sk
        if tag in ("p", "div", "h2", "h3", "table", "tr", "li") and not s.skip:
            s.flush()

    def handle_endtag(s, tag):
        if tag in ("p", "div", "h2", "h3", "table", "tr", "li") and not s.skip:
            s.flush()
        while s.stack:
            tg, sk = s.stack.pop(); s.skip -= sk
            if tg == tag:
                break

    def handle_data(s, d):
        if not s.skip:
            s.cur += d


h = H(); h.feed(open("raw/page.html", encoding="utf-8").read()); h.flush()
json.dump(h.out, open("raw/lines.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
