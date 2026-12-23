#!/usr/bin/env python3
"""Runs the shared pipeline/build_pdf.py with two additions: a contents page tight enough for twenty chapters, and (English only) the long
glossary of Leskov's mangled words on pages of its own before the last page. publish_to_site.py picks this file up by its name.
Usage in this folder:  [BOOK_LANG=ru] python3 build_pdf_verse.py"""
import os, sys
PIPE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pipeline"))
src = open(os.path.join(PIPE, "build_pdf.py"), encoding="utf-8").read()
css = ".part p.first{text-indent:0}"
back = "BACK = lastpage.section(LANG, B[\"slug\"], B[\"title\"], GLOSSARY, CREDITS)\n"
mark = "{''.join(parts)}\n{BACK}"
assert css in src and back in src and mark in src
src = src.replace(css, css + "\n.toc{padding-top:2mm}.toc h2{margin:0 0 6mm}.toc li{margin:0 0 1.55mm;font-size:10pt;line-height:1.35}.toc .n{width:14mm}\n.notesp dl.words{font-size:8.3pt;line-height:1.3;row-gap:.7mm}.notesp .words+*{margin-top:0}")
src = src.replace(back, "BACK = lastpage.section(LANG, B[\"slug\"], B[\"title\"], [], CREDITS)\n"
                        "NOTESP = ('<section class=\"notesp\"><h2>The words of the tale</h2><dl class=\"words\">' + ''.join(f'<dt>{html.escape(k)}</dt><dd>{html.escape(v)}</dd>' for k, v in GLOSSARY) + '</dl></section>') if GLOSSARY else ''\n")
src = src.replace(mark, "{''.join(parts)}\n{NOTESP}\n{BACK}")
src = src.replace("lastpage.section(LANG, B[\"slug\"], B[\"title\"], GLOSSARY, CREDITS, compact=level)", "lastpage.section(LANG, B[\"slug\"], B[\"title\"], [], CREDITS, compact=level)")
sys.path.insert(0, PIPE)
g = {"__name__": "__main__", "__file__": os.path.join(PIPE, "build_pdf.py")}
exec(compile(src, os.path.join(PIPE, "build_pdf.py"), "exec"), g)
