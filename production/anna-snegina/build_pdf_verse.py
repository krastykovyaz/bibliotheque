#!/usr/bin/env python3
"""Runs the shared pipeline/build_pdf.py for this verse book (English and Russian), as production/mtsyri does: lines keep their breaks, a small
gap between stanzas, the dedication before part 1, Yesenin's footnote and the date in the small italic style.
Usage in this folder:  [BOOK_LANG=ru] python build_pdf_verse.py"""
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
# the epigraph
patch("""ps.append(f'<p class="lh">{html.escape(t[2:])}</p>')""",
      """ps.append(f'<p class="lh">{html.escape(t[2:])}</p>' if "\\n" not in t else '<p class="lh epi">{}<span>{}</span></p>'.format(*map(html.escape, t[2:].split("\\n"))))""")
# the note on the title (both languages)
patch('{"<p class=\\"note\\">" + html.escape(R["note"]) + "</p>" if R else ""}', '<p class="note">{html.escape((R or B)["note"])}</p>')
# one drop capital at the start of each part; all five parts have their own picture and begin a page
patch('body = (head + first + rest) if start else (f\'<div class="opening">{head}{first}</div>\' + rest)', "body = head + first + rest")
patch("CSS += lastpage.CSS", '''CSS += lastpage.CSS
CSS += """
.part h2{margin-bottom:3.5mm;break-inside:avoid}.part h2 .num{font-size:19pt}.part h2 .name{margin-top:1.2mm;font-size:8.5pt}
.part p{margin-bottom:3mm;padding-left:9mm}
.part p.lh.epi{text-transform:none;letter-spacing:0;font-style:italic;font-size:9pt;line-height:1.4;text-align:right;padding-left:24mm;margin:0 0 5mm;white-space:normal}
.part p.lh.epi span{display:block;font-style:normal;font-size:7.8pt;margin-top:1mm}
figure.inline{margin:4mm 5mm}
.part p.lh.epi:last-child{break-before:avoid;margin-bottom:0}
"""''')
sys.path.insert(0, PIPE)
g = {"__name__": "__main__", "__file__": os.path.join(PIPE, "build_pdf.py")}
exec(compile(src, os.path.join(PIPE, "build_pdf.py"), "exec"), g)
