#!/usr/bin/env python3
"""Runs the shared pipeline/build_pdf.py for this book of poems (English and Russian), as production/anna-snegina does: lines keep their breaks,
a small gap between stanzas, every poem on a new page under its picture, the date in small italics at the end.
Usage in this folder:  [BOOK_LANG=ru] python build_pdf_verse.py"""
import os, sys
sys.dont_write_bytecode = True
os.environ.setdefault("BOOK_FS", "9.9")   # so that a poem of up to about twenty lines stands on one page with its picture
PIPE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pipeline"))
src = open(os.path.join(PIPE, "build_pdf.py"), encoding="utf-8").read()


def patch(old, new):
    global src
    assert old in src, old
    src = src.replace(old, new)


patch(".part p{margin:0;text-align:justify;text-indent:1.35em;orphans:3;widows:3}",
      ".part p{margin:0 0 2mm;padding-left:11mm;text-align:left;text-indent:0;white-space:pre-line;hyphens:none;orphans:4;widows:4;break-inside:avoid;line-height:1.36}")
# the note on the title page (both languages)
patch('{"<p class=\\"note\\">" + html.escape(R["note"]) + "</p>" if R else ""}', '<p class="note">{html.escape((R or B)["note"])}</p>')
patch('body = (head + first + rest) if start else (f\'<div class="opening">{head}{first}</div>\' + rest)', "body = head + first + rest")
patch('else "Original: «" + B[\'title_original\'] + "», " + str(B[\'year\']) + "." + ("" if os.environ.get("GIFT_LAYOUT") else " " + B[\'source_note\'])', 'else B["source_note"]')
# twenty entries must fit on one contents page
patch(".toc li{display:flex;align-items:baseline;margin:0 0 3.3mm;font-size:10.6pt}", ".toc li{display:flex;align-items:baseline;margin:0 0 2.2mm;font-size:9.6pt}")
patch("CSS += lastpage.CSS", '''CSS += lastpage.CSS
CSS += """
.toc{padding-top:2mm}.toc h2{margin-bottom:8mm}
figure{width:80%;margin:0 auto 3mm}
.part p.first::first-letter{font-size:2.55em;line-height:.86}.part p.nocap::first-letter{font-size:inherit;line-height:inherit}
.part#part-3 figure,.part#part-5 figure,.part#part-20 figure{width:56%}
.part#part-3 p,.part#part-5 p,.part#part-20 p{line-height:1.28;margin-bottom:1.5mm}
.part h2{margin-bottom:3mm;break-inside:avoid}.part h2 .num{font-size:18.5pt}.part h2 .name{margin-top:.8mm;font-size:8.5pt}
.part p.lh{text-transform:none;letter-spacing:0;font-style:italic;font-size:8.4pt;text-align:right;margin:1mm 4mm 0;break-before:avoid;white-space:normal;padding:0}
"""''')
sys.path.insert(0, PIPE)
g = {"__name__": "__main__", "__file__": os.path.join(PIPE, "build_pdf.py")}
exec(compile(src, os.path.join(PIPE, "build_pdf.py"), "exec"), g)
