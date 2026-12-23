#!/usr/bin/env python3
"""raw/ilib_465_<page>.html (ilibrary.ru/text/465, 23 pages = 23 scenes) -> raw/units.json: the play as a flat list of units in book order.
Unit kinds: head (scene title), sub (date line), dir (stage direction), sp (speaker, with optional remark),
line (a verse line; cont = it finishes the previous speaker's metrical line) or prose paragraph (prose=True).
Markup and footnote marks are stripped; the words are not touched here.  Run in this folder."""
import json, re
from html.parser import HTMLParser

PAGES = range(1, 24)


class P(HTMLParser):
    def __init__(self, out):
        super().__init__(convert_charrefs=True)
        self.out = out
        self.cur, self.buf, self.cont, self.inz, self.sub, self.zhasv, self.skip, self.fnr = None, "", False, False, False, False, 0, 0

    def emit(self, kind, **kw):
        self.out.append({"part": "I", "k": kind, **kw})

    def clean(self):
        return re.sub(r"[ \t\r\n\xa0 ]+", " ", self.buf).strip()

    def handle_starttag(self, tag, a):
        a = dict(a)
        c = a.get("class") or ""
        if tag == "div" and c in ("location",):
            self.cur, self.buf = "head", ""
        elif tag == "div" and c == "centered_italic":
            self.sub = True
        elif tag in ("script", "iframe"):
            self.skip += 1
        elif tag == "fn":
            self.fnr += 1
        elif tag == "st":
            self.cur, self.buf = "dir", ""
        elif tag == "psb":
            self.cur, self.buf = "sp", ""
        elif tag == "rm":
            self.cur, self.buf = "rem", ""
        elif tag == "z" and not self.fnr:
            self.inz, self.buf, self.zhasv = True, "", False
            self.cur = "sub" if self.sub else "zprose"
        elif tag == "v" and self.inz:
            self.zhasv = True
            self.cur, self.buf = "line", ""
        elif tag == "sc":
            self.cont = True
        elif tag == "rmi":
            pass

    def handle_endtag(self, tag):
        if tag in ("script", "iframe"):
            self.skip -= 1
        elif tag == "fn":
            self.fnr -= 1
        elif tag == "rmi":
            pass
        elif tag in ("h2", "psb", "rm", "st"):
            self.done()
        elif tag == "v" and self.cur == "line":
            self.done()
        elif tag == "z" and self.inz:
            if self.cur == "zprose":
                self.done()
            elif self.cur == "sub":
                self.done()
            self.inz, self.sub, self.cur = False, False, None
        elif tag == "div" and self.cur == "head":
            self.done()

    def done(self):
        t = self.clean()
        k = self.cur
        if k and t:
            if k == "line":
                self.emit("line", t=t, cont=self.cont)
            elif k == "zprose":
                if re.match(r"(Входит|Входят|Все удаляются|Отворяются)", t) and len(t) < 120:    # a stage direction that the site set as a paragraph
                    self.emit("dir", t=t)
                else:
                    self.emit("line", t=t, cont=False, prose=True)
            elif k == "sp":
                self.emit("sp", t=t, rem="")
            elif k == "rem":
                if self.out and self.out[-1]["k"] == "sp" and not self.out[-1]["rem"]:
                    self.out[-1]["rem"] = t
                else:
                    self.emit("dir", t=t)
            else:
                self.emit(k, t=t)
        self.cur, self.buf, self.cont = None, "", False

    def handle_data(self, d):
        if self.skip or self.fnr:
            return
        if self.cur:
            # footnote marks: a narrow no-break space (U+202F) then digits right after the text
            self.buf += d


def parse():
    out = []
    for page in PAGES:
        s = open(f"raw/ilib_465_{page}.html", "rb").read().decode("cp1251")
        s = s[s.index('id="text"'):]
        s = s[:s.index('<iframe id="tocFrame"')]
        s = re.sub(r'<div class="fns">.*', "", s, flags=re.S)
        s = s[s.index('<div class="location">') if '<div class="location">' in s else 0:]
        n0 = len(out)
        P(out).feed(s)
        for u in out[n0:]:
            u["page"] = page
    return out


if __name__ == "__main__":
    U = parse()
    # footnote marks (a number after U+202F) belong to the foreign-language speeches of scene 16
    for u in U:
        if "t" in u:
            u["t"] = re.sub(r"[ ]\s*\d+", "", u["t"]).replace(" ", "")
    json.dump(U, open("raw/units.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    n = 0
    with open("raw/listing.txt", "w", encoding="utf-8") as f:
        for u in U:
            if u["k"] == "line":
                n += 1
            tag = f"{n}" if u["k"] == "line" else u["k"].upper()
            f.write(f'{u["page"]} {tag} ' + ("^ " if u.get("cont") else "") + ("P " if u.get("prose") else "") + u.get("t", "") + (f" [{u['rem']}]" if u.get("rem") else "") + "\n")
    print(n, "units numbered")
