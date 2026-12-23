#!/usr/bin/env python3
"""Runs the shared pipeline/build_pdf.py for verse (English and Russian): lines keep their breaks, left aligned, a small gap between stanzas,
no drop capital (lines may begin with an indent), note numbers as superscripts, Pushkin's notes on a page of their own in smaller type.
Usage in this folder:  [BOOK_LANG=ru] python build_pdf_verse.py"""
import os, sys
sys.dont_write_bytecode = True
PIPE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pipeline"))
src = open(os.path.join(PIPE, "build_pdf.py"), encoding="utf-8").read()


def patch(old, new):
    global src
    assert old in src, old
    src = src.replace(old, new)


patch(".part p{margin:0;text-align:justify;text-indent:1.35em;orphans:3;widows:3}",
      ".part p{margin:0 0 3.2mm;text-align:left;text-indent:0;white-space:pre-line;hyphens:none;orphans:3;widows:3}")
patch(".part p.first::first-letter{float:left;font-size:3.5em;line-height:.82;padding:.05em .09em 0 0;color:#9c4a2e;font-weight:600}", "")
patch(".back{page:front;", "#part-†{break-before:page}#part-† p{font-size:8.8pt;line-height:1.4;margin-bottom:2mm}\nsup{font-size:68%;line-height:0;color:#9c4a2e}\n.back{page:front;")
patch('write(page_html(page_numbers))', 'write(sups(page_html(page_numbers)))')
patch("def render(page_numbers):", '''def sups(h):
    return re.sub("[⁰¹²³⁴⁵⁶⁷⁸⁹]+", lambda m: "<sup>" + m.group().translate(str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹", "0123456789")) + "</sup>", h)


def render(page_numbers):''')
sys.path.insert(0, PIPE)
g = {"__name__": "__main__", "__file__": os.path.join(PIPE, "build_pdf.py")}
exec(compile(src, os.path.join(PIPE, "build_pdf.py"), "exec"), g)
