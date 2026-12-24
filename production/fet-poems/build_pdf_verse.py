#!/usr/bin/env python3
"""Runs the shared pipeline/build_pdf.py for this book of lyric poems (English and Russian), as production/anna-snegina does: lines keep their breaks
and indents, a gap between stanzas, stanzas are not split across pages, the date stands under each poem, the contents fit one page.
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
      ".part p{margin:0 0 2.2mm;padding-left:5mm;text-align:left;text-indent:0;white-space:pre-line;hyphens:none;break-inside:avoid}")
# the date under a poem (both lines of it)
patch("""ps.append(f'<p class="lh">{html.escape(t[2:])}</p>')""", """ps.append(f'<p class="lh date">{html.escape(t[2:])}</p>')""")
# the note on the title page (both languages); a selection has no single original or year
patch('{"<p class=\\"note\\">" + html.escape(R["note"]) + "</p>" if R else ""}', '<p class="note">{html.escape((R or B)["note"])}</p>')
patch('''else "Original: «" + B['title_original'] + "», " + str(B['year']) + "." + ("" if os.environ.get("GIFT_LAYOUT") else " " + B['source_note'])''',
      '''else "" if os.environ.get("GIFT_LAYOUT") else B['source_note']''')
patch('body = (head + first + rest) if start else (f\'<div class="opening">{head}{first}</div>\' + rest)', "body = head + first + rest")
patch("CSS += lastpage.CSS", '''CSS += lastpage.CSS
CSS += """
figure{margin:0 19mm 3mm}
.part#part-IV figure,.part#part-VIII figure{margin:0 31mm 2mm}   /* the two longest poems: a smaller picture, so that each keeps to one page */
.part h2{margin-bottom:3mm;break-inside:avoid}.part h2 .num{font-size:18.5pt}
.part h2 .name{margin-top:1.4mm;font-size:10pt;letter-spacing:0;text-transform:none;font-style:italic}
.part p.first::first-letter{font-size:3.1em}
.part p.lh.date{text-align:right;text-transform:none;letter-spacing:0;font-style:italic;font-size:8.6pt;margin:0;padding:0;white-space:pre-line;break-before:avoid;break-after:auto}
.toc{padding-top:0}.toc h2{margin-bottom:5mm}.toc li{margin-bottom:1.45mm;font-size:9pt;line-height:1.35}
"""''')
sys.path.insert(0, PIPE)
os.environ.setdefault("BOOK_FS", "10")          # type a little smaller than usual, so that a poem keeps to one page
os.environ.setdefault("BOOK_LH", "1.38")
g = {"__name__": "__main__", "__file__": os.path.join(PIPE, "build_pdf.py")}
exec(compile(src, os.path.join(PIPE, "build_pdf.py"), "exec"), g)
