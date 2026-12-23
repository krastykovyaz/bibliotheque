#!/usr/bin/env python3
"""Runs the shared pipeline/build_pdf.py with two additions: Sergei's three lines of song in chapter XV keep their lines, centred and in
italics, and the epigraph of chapter I is set as an epigraph. publish_to_site.py picks this file up by its name.
Usage in this folder:  [BOOK_LANG=ru] python3 build_pdf_verse.py"""
import os, sys
PIPE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pipeline"))
src = open(os.path.join(PIPE, "build_pdf.py"), encoding="utf-8").read()
css = ".part p.first{text-indent:0}"
par = """ps.append(f'<p class="{"" if seen else "first"}">{html.escape(t)}</p>'); seen = True"""
assert css in src and par in src
src = src.replace(css, css + "\n.part p.poem{white-space:pre-line;text-align:center;text-indent:0;font-style:italic;hyphens:none;margin:2.5mm 0;break-inside:avoid}"
                            "\n#part-I p.lh{text-transform:none;letter-spacing:0;font-style:italic;font-size:9pt;text-align:right;margin:0 0 4mm}\n.titlepage h1{hyphens:none;-webkit-hyphens:none}")
src = src.replace(par, """ps.append(f'<p class="{"poem" if chr(10) in t else "" if seen else "first"}">{html.escape(t)}</p>'); seen = True""")
sys.path.insert(0, PIPE)
g = {"__name__": "__main__", "__file__": os.path.join(PIPE, "build_pdf.py")}
exec(compile(src, os.path.join(PIPE, "build_pdf.py"), "exec"), g)
