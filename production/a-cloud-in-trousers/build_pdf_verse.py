#!/usr/bin/env python3
"""Runs the shared pipeline/build_pdf.py for this verse book (English and Russian): every verse line keeps its own line (a line too long for the
page turns over with a hanging indent, so the turn is not read as a new step), with a small gap between stanzas.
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
      ".part p{margin:0 0 3.2mm;text-align:left;text-indent:0;hyphens:none;orphans:3;widows:3}.part p .v{display:block;padding-left:14mm;text-indent:-6mm}")
patch('{html.escape(t)}</p>\'); seen = True', '{"".join("<span class=v>" + html.escape(x) + "</span>" for x in t.split(chr(10)))}</p>\'); seen = True')
# the title page: the author's subtitle in both languages
patch('{"<p class=\\"note\\">" + html.escape(R["note"]) + "</p>" if R else ""}', '<p class="note">{html.escape((R or B)["note"])}</p>')
patch("CSS += lastpage.CSS", '''CSS += lastpage.CSS
CSS += """
.part h2 .name{margin-top:1.6mm;font-size:8.5pt}
.part p.first::first-letter{float:none;font-size:inherit;line-height:inherit;padding:0;color:inherit;font-weight:inherit}
figure.inline{margin:4mm 5mm}
"""''')
# Russian edition: page numbers come from the Latin face, not a system font; the grave accent of «на̀ ухо» comes from Lora too
patch('font-family:Lora;font-size:9pt;color:#8a7762', 'font-family:Lora,LoraL;font-size:9pt;color:#8a7762')
assert src.count("unicode-range:U+0301,U+0400") >= 2
src = src.replace("unicode-range:U+0301,U+0400", "unicode-range:U+0300-0301,U+0400")
sys.path.insert(0, PIPE)
g = {"__name__": "__main__", "__file__": os.path.join(PIPE, "build_pdf.py")}
exec(compile(src, os.path.join(PIPE, "build_pdf.py"), "exec"), g)
