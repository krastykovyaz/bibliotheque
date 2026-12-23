#!/usr/bin/env python3
"""Runs the shared pipeline/build_pdf.py with the CSS changed for verse in BOTH languages: lines keep their breaks and indents
(white-space: pre-line), left aligned, a gap between stanzas, a stanza is not split over two pages, no drop capital.
Usage in this folder:  python3 build_pdf_verse.py   and   BOOK_LANG=ru python3 build_pdf_verse.py"""
import os, sys
PIPE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pipeline"))
src = open(os.path.join(PIPE, "build_pdf.py"), encoding="utf-8").read()
old = ".part p{margin:0;text-align:justify;text-indent:1.35em;orphans:3;widows:3}"
assert old in src
src = src.replace(old, ".part p{margin:0 0 4mm;text-align:left;text-indent:0;white-space:pre-line;hyphens:none;break-inside:avoid;padding-left:14mm}")
old = ".part p.first::first-letter{float:left;font-size:3.5em;line-height:.82;padding:.05em .09em 0 0;color:#9c4a2e;font-weight:600}"
assert old in src
src = src.replace(old, ".part h2{break-inside:avoid;margin-bottom:4mm}.part.start figure:not(.inline){margin-bottom:4mm}")
os.environ.setdefault("BOOK_LH", "1.43")   # so that a part's picture, heading and first 14-line stanza share one page
sys.path.insert(0, PIPE)
g = {"__name__": "__main__", "__file__": os.path.join(PIPE, "build_pdf.py")}
exec(compile(src, os.path.join(PIPE, "build_pdf.py"), "exec"), g)
