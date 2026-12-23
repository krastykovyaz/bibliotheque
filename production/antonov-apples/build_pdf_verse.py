#!/usr/bin/env python3
"""Runs the shared pipeline/build_pdf.py for this prose story with a few verse lines in it: a paragraph that holds line breaks is set as verse,
line by line; everything else is unchanged. (publish_to_site.py picks this file up by its name.)
Usage in this folder:  [BOOK_LANG=ru] python build_pdf_verse.py"""
import os, sys
sys.dont_write_bytecode = True
PIPE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pipeline"))
src = open(os.path.join(PIPE, "build_pdf.py"), encoding="utf-8").read()


def patch(old, new):
    global src
    assert old in src, old
    src = src.replace(old, new)


patch("            else:\n                ps.append(f'<p class=\"{\"\" if seen",
      "            elif \"\\n\" in t:\n                ps.append('<p class=\"vs\">' + \"<br>\".join(html.escape(x) for x in t.split(\"\\n\")) + '</p>'); n += 1\n"
      "                for f in figs.get(n, []):\n"
      "                    ps.append(f'<figure class=\"inline\"><img src=\"art/png/{f[\"art\"]}.png\" alt=\"{html.escape(ALT[f[\"art\"]])}\"><figcaption>{html.escape(f[\"caption_ru\" if LANG == \"ru\" else \"caption\"])}</figcaption></figure>')\n"
      "            else:\n                ps.append(f'<p class=\"{\"\" if seen")
patch("CSS += lastpage.CSS", 'CSS += lastpage.CSS\nCSS += ".part p.vs{text-indent:0;text-align:left;margin:2.5mm 0 2.5mm 10mm;font-size:.94em;hyphens:none;break-inside:avoid}#part-IV figure.inline:last-of-type{margin-left:17mm;margin-right:17mm}"')
sys.path.insert(0, PIPE)
exec(compile(src, os.path.join(PIPE, "build_pdf.py"), "exec"), {"__name__": "__main__", "__file__": os.path.join(PIPE, "build_pdf.py")})
