#!/usr/bin/env python3
"""raw/ilib_<work>_<page>.html (ilibrary.ru) -> raw/units.json: the four plays as a flat list of units in book order.
Unit kinds: title, sub (subtitle), epi (epigraph line), epiw (epigraph source), head (scene), dir (stage direction),
sp (speaker, with optional remark), line (verse line; cont = it finishes the previous speaker's metrical line), gap (stanza break).
The markup is stripped; the words and punctuation are not touched here.  Run in this folder."""
import json, re
from html.parser import HTMLParser

WORKS = [("I", "466", 3), ("II", "467", 2), ("III", "468", 4), ("IV", "469", 1)]


class P(HTMLParser):
    def __init__(self, part, out):
        super().__init__(convert_charrefs=True)
        self.part, self.out = part, out
        self.on, self.skip, self.cur, self.buf, self.cont, self.z, self.epi, self.divs = True, 0, None, "", False, False, False, []

    def emit(self, kind, **kw):
        self.out.append({"part": self.part, "k": kind, **kw})

    def start(self, kind):
        self.cur, self.buf = kind, ""

    def done(self):
        t = re.sub(r"[ \t\r\n\xa0]+", " ", self.buf).strip()
        if self.cur and t:
            if self.cur == "line":
                self.emit("line", t=t, cont=self.cont, epi=self.epi) if not self.epi else self.emit("epi", t=t)
            elif self.cur == "sp":
                self.emit("sp", t=t, rem="")
            elif self.cur == "rem":
                if self.out[-1]["k"] == "sp":
                    self.out[-1]["rem"] = t
                else:
                    self.emit("dir", t=t)
            elif self.cur == "head" and t == "*":
                self.emit("gap", star=True)
            else:
                self.emit(self.cur, t=t)
        self.cur, self.buf, self.cont = None, "", False

    def handle_starttag(self, tag, a):
        c = dict(a).get("class") or ""
        if tag == "div":
            self.divs.append(c)
            if c in ("author", "title", "fns", "i0 tc", "tc"):
                self.skip += 1
            if c == "subsubtitle":
                self.skip -= 1 if self.skip else 0
                self.start("sub")
            if c == "epigraf":
                self.epi = True
            if c == "epigraf_source":
                self.start("epiw")
        if tag in ("fn", "script", "iframe"):
            self.skip += 1
        if self.skip:
            return
        if tag == "h2":
            self.start("head")
        elif tag == "psb":
            self.start("sp")
        elif tag == "rm":
            self.start("rem")
        elif tag == "st":
            self.done()
            self.start("dir")
        elif tag == "v":
            self.start("line")
        elif tag == "sc":
            self.cont = True
        elif tag == "z" and self.cur != "dir":
            # a second block of verse straight after another one (no speaker, no direction between): a stanza break
            if self.out and self.out[-1]["k"] == "line" and self.z:
                self.emit("gap", star=False)
            self.z = True

    def handle_endtag(self, tag):
        if tag == "div":
            c = self.divs.pop() if self.divs else ""
            if c == "subsubtitle":
                self.done()
                self.skip += 1       # back inside the title block
            if c == "epigraf_source":
                self.done()
                self.epi = False
            if c in ("author", "title", "fns", "i0 tc", "tc"):
                self.skip -= 1
            return
        if tag in ("fn", "script", "iframe"):
            self.skip -= 1
            return
        if self.skip:
            return
        if tag in ("h2", "psb", "rm", "st") or (tag == "v" and self.cur == "line"):
            self.done()

    def handle_data(self, d):
        if not self.skip and self.cur:
            self.buf += d


def parse():
    out = []
    for part, work, pages in WORKS:
        out.append({"part": part, "k": "title"})
        for page in range(1, pages + 1):
            raw = open(f"raw/ilib_{work}_{page}.html", "rb").read()
            s = raw.decode("cp1251") if b"windows-1251" in raw[:3000] else raw.decode("utf-8")
            s = s[s.index('id="text"'):s.index('<div class="navlnktxt"') if '<div class="navlnktxt"' in s else s.index('<div id="tbtm"')]
            s = s[s.index("</div>") + 6:]              # drop the running header "A. Pushkin. <title>"
            P(part, out).feed(s)
    return out


if __name__ == "__main__":
    U = parse()
    json.dump(U, open("raw/units.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    n = 0
    for u in U:
        if u["k"] == "line":
            n += 1
        tag = f"{n}" if u["k"] == "line" else u["k"].upper()
        print(u["part"], tag, ("^ " if u.get("cont") else "") + u.get("t", "") + (f" [{u['rem']}]" if u.get("rem") else ""))
