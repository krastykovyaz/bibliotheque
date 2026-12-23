#!/usr/bin/env python3
"""Runs the shared pipeline/build_pdf.py with one change: a part that opens with a figure ("20-го мая") gets no drop capital, so the number is not
cut in two. publish_to_site.py picks this file up by its name.  Usage in this folder:  [BOOK_LANG=ru] python3 build_pdf_verse.py"""
import os, sys
PIPE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pipeline"))
src = open(os.path.join(PIPE, "build_pdf.py"), encoding="utf-8").read()
par = """ps.append(f'<p class="{"" if seen else ("first nocap" if t.lstrip()[:1] in "—–-…" else "first")}">{html.escape(t)}</p>'); seen = True"""
assert par in src
src = src.replace(par, """ps.append(f'<p class="{"" if seen else ("first nocap" if t.lstrip()[:1] in "—–-…" or t[:1].isdigit() else "first")}">{html.escape(t)}</p>'); seen = True""")
sys.path.insert(0, PIPE)
g = {"__name__": "__main__", "__file__": os.path.join(PIPE, "build_pdf.py")}
exec(compile(src, os.path.join(PIPE, "build_pdf.py"), "exec"), g)
