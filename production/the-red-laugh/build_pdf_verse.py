#!/usr/bin/env python3
"""Runs the shared pipeline/build_pdf.py with a contents page tight enough for nineteen parts. publish_to_site.py picks this file up by its name.
Usage in this folder:  [BOOK_LANG=ru] python3 build_pdf_verse.py"""
import os, sys
PIPE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pipeline"))
src = open(os.path.join(PIPE, "build_pdf.py"), encoding="utf-8").read()
css = ".part p.first{text-indent:0}"
assert css in src
src = src.replace(css, css + "\n.toc{padding-top:2mm}.toc h2{margin:0 0 6mm}.toc li{margin:0 0 1.55mm;font-size:10pt;line-height:1.35}.toc .n{width:14mm}")
sys.path.insert(0, PIPE)
g = {"__name__": "__main__", "__file__": os.path.join(PIPE, "build_pdf.py")}
exec(compile(src, os.path.join(PIPE, "build_pdf.py"), "exec"), g)
