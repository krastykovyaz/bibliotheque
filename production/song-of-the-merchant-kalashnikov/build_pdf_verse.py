#!/usr/bin/env python3
"""Runs the shared pipeline/build_pdf.py for verse (English and Russian): lines keep their breaks, left aligned, a small gap between stanzas;
the three closing "glory" lines keep the indent they have in print.  Usage in this folder:  [BOOK_LANG=ru] python build_pdf_verse.py"""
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
patch('GLOSSARY = [tuple(g)', '''_last = T[B["parts"][-1]][-1].split("\\n")
T[B["parts"][-1]][-1] = "\\n".join(_last[:-3] + ["\\u2003" * 4 + l for l in _last[-3:]])
GLOSSARY = [tuple(g)''')
sys.path.insert(0, PIPE)
g = {"__name__": "__main__", "__file__": os.path.join(PIPE, "build_pdf.py")}
exec(compile(src, os.path.join(PIPE, "build_pdf.py"), "exec"), g)
