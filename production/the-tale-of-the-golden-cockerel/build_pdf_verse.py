#!/usr/bin/env python3
"""Runs the shared pipeline/build_pdf.py for verse (English and Russian): lines keep their breaks, left aligned, a small gap between stanzas.
book.json "pdf_breaks" ({part: {stanza number in the part: [after line, ...]}}) splits a long stanza in print so a picture can stand there.
Usage in this folder:  [BOOK_LANG=ru] python build_pdf_verse.py"""
import os, sys
PIPE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pipeline"))
src = open(os.path.join(PIPE, "build_pdf.py"), encoding="utf-8").read()


def patch(old, new):
    global src
    assert old in src, old
    src = src.replace(old, new)


patch(".part p{margin:0;text-align:justify;text-indent:1.35em;orphans:3;widows:3}",
      ".part p{margin:0 0 3.2mm;text-align:left;text-indent:0;white-space:pre-line;hyphens:none;orphans:3;widows:3}")
patch('GLOSSARY = [tuple(g)', '''for _p, _cuts in B.get("pdf_breaks", {}).items():
    _out = []
    for _i, _t in enumerate(T[_p], 1):
        _lines, _a = _t.split("\\n"), 0
        for _b in _cuts.get(str(_i), []) + [len(_lines)]:
            _out.append("\\n".join(_lines[_a:_b])); _a = _b
    T[_p] = _out
GLOSSARY = [tuple(g)''')
sys.path.insert(0, PIPE)
g = {"__name__": "__main__", "__file__": os.path.join(PIPE, "build_pdf.py")}
exec(compile(src, os.path.join(PIPE, "build_pdf.py"), "exec"), g)
