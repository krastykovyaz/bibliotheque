#!/usr/bin/env python3
"""Runs the shared pipeline/build_pdf.py with two additions: the two sung lines in chapter I are set as verse and Tanya's letter in chapter IX is
set apart in italics. publish_to_site.py picks this file up by its name.
Usage in this folder:  [BOOK_LANG=ru] python3 build_pdf_verse.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
PIPE = os.path.abspath(os.path.join(HERE, "..", "pipeline"))
src = open(os.path.join(PIPE, "build_pdf.py"), encoding="utf-8").read()
css = ".part p.first::first-letter{float:left;font-size:3.5em;line-height:.82;padding:.05em .09em 0 0;color:#9c4a2e;font-weight:600}"
par = """ps.append(f'<p class="{"" if seen else "first"}">{html.escape(t)}</p>'); seen = True"""
loop = "        for t in T[p]:\n"
assert css in src and par in src and loop in src
src = src.replace(css, css + "\n.part p.verse{font-style:italic;text-indent:0;text-align:left;margin-left:16mm}.part p.verse1{margin-top:2mm}.part p.verse2{margin-bottom:2mm}"
                            "\n.part p.letter{font-style:italic;margin:2.5mm 0 2.5mm 5mm;text-indent:0}\n.titlepage h1{hyphens:none;-webkit-hyphens:none}")
src = src.replace(loop, "        for i_, t in enumerate(T[p], 1):\n")
src = src.replace(par, """ps.append(f'<p class="{SPECIAL.get((p, i_)) or ("" if seen else "first")}">{html.escape(t)}</p>'); seen = True""")
sys.path.insert(0, PIPE)
sys.path.insert(0, HERE)
import run_tolerant      # headless Chrome's late exit status is forgiven when the PDF is written
g = {"__name__": "__main__", "__file__": os.path.join(PIPE, "build_pdf.py"),
     "SPECIAL": {("I", 22): "verse verse1", ("I", 23): "verse verse2", ("IX", 9): "letter"}}
exec(compile(src, os.path.join(PIPE, "build_pdf.py"), "exec"), g)
