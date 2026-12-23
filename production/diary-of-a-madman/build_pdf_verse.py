#!/usr/bin/env python3
"""Runs the shared pipeline/build_pdf.py with two additions: the dates of the diary are set as Gogol wrote them (italic, not in capitals) and the
dog's letters are set apart in italics. publish_to_site.py picks this file up by its name.
Usage in this folder:  [BOOK_LANG=ru] python3 build_pdf_verse.py"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
PIPE = os.path.abspath(os.path.join(HERE, "..", "pipeline"))
src = open(os.path.join(PIPE, "build_pdf.py"), encoding="utf-8").read()
css = ".part p.first::first-letter{float:left;font-size:3.5em;line-height:.82;padding:.05em .09em 0 0;color:#9c4a2e;font-weight:600}"
par = """ps.append(f'<p class="{"" if seen else "first"}">{html.escape(t)}</p>'); seen = True"""
loop = "        for t in T[p]:\n"
assert css in src and par in src and loop in src
src = src.replace(css, css + "\n.part p.lh{text-transform:none;letter-spacing:.02em;font-style:italic;font-size:10pt;color:#9c4a2e;text-align:right;margin:4.5mm 0 2mm;hyphens:none}"
                            "\n.part p.lh+p{text-indent:0}\n.part p.letter{font-style:italic;margin:1.8mm 0 1.8mm 5mm;text-indent:0}\n.titlepage h1{hyphens:none;-webkit-hyphens:none}")
src = src.replace(loop, "        for i_, t in enumerate(T[p], 1):\n")
src = src.replace(par, """ps.append(f'<p class="{"letter" if (p, i_) in LETTERS else "" if seen else "first"}">{html.escape(t)}</p>'); seen = True""")
sys.path.insert(0, PIPE)
g = {"__name__": "__main__", "__file__": os.path.join(PIPE, "build_pdf.py"),
     "LETTERS": {tuple(x) for x in json.load(open(os.path.join(HERE, "letters.json")))}}
exec(compile(src, os.path.join(PIPE, "build_pdf.py"), "exec"), g)
