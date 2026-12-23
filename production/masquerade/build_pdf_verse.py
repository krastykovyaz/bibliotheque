#!/usr/bin/env python3
"""Masquerade is a verse play: runs the shared pipeline/build_pdf.py with CSS/markup changes for the verse layout (both languages):
lines keep their breaks (white-space: pre-line), left aligned, a gap between speeches; the speaker's name is small bold capitals on its own line,
stage directions are italic, no drop capital.   Usage in this folder:  python3 build_pdf_verse.py   or   BOOK_LANG=ru python3 build_pdf_verse.py"""
import os, sys
PIPE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pipeline"))
os.environ.setdefault("BOOK_DIR", os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(PIPE, "build_pdf.py"), encoding="utf-8").read()
old = ".part p{margin:0;text-align:justify;text-indent:1.35em;orphans:3;widows:3}"
assert old in src
src = src.replace(old, ".part p{margin:0 0 2.6mm;text-align:left;text-indent:0;white-space:pre-line;hyphens:none;orphans:2;widows:2;font-size:9.8pt;line-height:1.36}"
                  ".part p b.sp{display:block;font-size:7.8pt;letter-spacing:.16em;font-weight:700;color:#9c4a2e;margin:0 0 .4mm}"
                  ".part p.dir{font-style:italic;color:#4a3a30;font-size:9.4pt}.part p.dir2{font-style:italic;color:#4a3a30;font-size:9.4pt}"
                  ".part p i.inl{color:#4a3a30;font-size:9pt}"
                  ".part p.first::first-letter{float:none;font-size:inherit;line-height:inherit;padding:0;color:inherit;font-weight:inherit}")
old2 = "ps.append(f'<p class=\"{\"\" if seen else (\"first nocap\" if t.lstrip()[:1] in \"—–-…\" else \"first\")}\">{html.escape(t)}</p>'); seen = True"
assert old2 in src, "paragraph line changed in build_pdf.py"
src = src.replace(old2, "ps.append(f'<p class=\"{\"\" if seen else \"first nocap\"}{\" dir\" if t.startswith(\"(\") else \"\"}\">{fmt(t)}</p>'); seen = True")
prelude = '''
import re as _re
def fmt(t):
    if t.startswith("("):
        return html.escape(t)
    name, _, rest = t.partition("\\n")
    rest = "\\n".join('<i class="inl">' + html.escape(l) + "</i>" if l.startswith("(") else html.escape(l) for l in rest.split("\\n"))
    return '<b class="sp">' + html.escape(name.rstrip(".")) + "</b>" + rest
'''
src = src.replace("CSS = \"\"\"", prelude + "\nCSS = \"\"\"", 1)
sys.path.insert(0, PIPE)
g = {"__name__": "__main__", "__file__": os.path.join(PIPE, "build_pdf.py")}
exec(compile(src, os.path.join(PIPE, "build_pdf.py"), "exec"), g)
