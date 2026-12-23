#!/usr/bin/env python3
"""Runs the shared pipeline/build_pdf.py for this verse book (English and Russian): lines keep their breaks, a small gap between stanzas,
each of the 12 sections opens a page with its picture. Copied from production/mtsyri/build_pdf_verse.py.
Usage in this folder:  [BOOK_LANG=ru] ../pipeline/.venv/bin/python build_pdf_verse.py"""
import os, sys
sys.dont_write_bytecode = True
PIPE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pipeline"))
src = open(os.path.join(PIPE, "build_pdf.py"), encoding="utf-8").read()


def patch(old, new):
    global src
    assert old in src, old
    src = src.replace(old, new)


patch(".part p{margin:0;text-align:justify;text-indent:1.35em;orphans:3;widows:3}",
      ".part p{margin:0 0 3.2mm;padding-left:12mm;text-align:left;text-indent:0;white-space:pre-line;hyphens:none;orphans:3;widows:3}")
# the note under the title (both languages)
patch('{"<p class=\\"note\\">" + html.escape(R["note"]) + "</p>" if R else ""}', '<p class="note">{html.escape((R or B)["note"])}</p>')
# one drop capital at the very start; stanzas are not broken across pages
patch("CSS += lastpage.CSS", '''CSS += lastpage.CSS
CSS += """
.part p{break-inside:avoid}
.part p:last-child{break-before:avoid}
.part figure{margin-bottom:5mm}
.part h2{margin-bottom:3.5mm}.part h2 .num{font-size:19pt}.part h2 .name{margin-top:1.2mm;font-size:8.5pt}
.part:not(#part-1) p.first::first-letter{float:none;font-size:inherit;line-height:inherit;padding:0;color:inherit;font-weight:inherit}
.toc{padding-top:6mm}
@page{@bottom-center{font-family:Lora,LoraL,serif}}
"""''')
sys.path.insert(0, PIPE)
g = {"__name__": "__main__", "__file__": os.path.join(PIPE, "build_pdf.py")}
exec(compile(src, os.path.join(PIPE, "build_pdf.py"), "exec"), g)
