#!/usr/bin/env python3
"""Runs the shared pipeline/build_pdf.py for this book of poems (English and Russian), as production/anna-snegina does: lines keep their breaks
and printed indents, a small gap between stanzas, each poem on its own page under its picture, the year (and in English the translator) in the
small italic style under the poem.  Usage in this folder:  [BOOK_LANG=ru] python build_pdf_verse.py"""
import os, sys
sys.dont_write_bytecode = True
PIPE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pipeline"))
src = open(os.path.join(PIPE, "build_pdf.py"), encoding="utf-8").read()


def patch(old, new):
    global src
    assert old in src, old
    src = src.replace(old, new)


patch(".part p{margin:0;text-align:justify;text-indent:1.35em;orphans:3;widows:3}",
      ".part p{margin:0 0 3mm;padding-left:9mm;text-align:left;text-indent:0;white-space:pre-line;hyphens:none;orphans:3;widows:3}")
# the small lines: the epigraph of "The Monument" above the poem, the date and footnote under it
patch("""ps.append(f'<p class="lh">{html.escape(t[2:])}</p>')""",
      """ps.append(f'<p class="lh {"epi" if t.startswith("§ Exegi") else "sig"}">{html.escape(t[2:])}</p>')""")
# the note on the title page (both languages); the source line without the "Original:" opening
patch('{"<p class=\\"note\\">" + html.escape(R["note"]) + "</p>" if R else ""}', '<p class="note">{html.escape((R or B)["note"])}</p>')
patch('else "Original: «" + B[\'title_original\'] + "», " + str(B[\'year\']) + "." + ("" if os.environ.get("GIFT_LAYOUT") else " " + B[\'source_note\'])',
      'else html.escape(B["source_note"])')
patch('body = (head + first + rest) if start else (f\'<div class="opening">{head}{first}</div>\' + rest)', "body = head + first + rest")
patch("CSS += lastpage.CSS", '''CSS += lastpage.CSS
CSS += """
.part h2{margin-bottom:4mm;break-inside:avoid}.part h2 .num{font-size:19pt}.part h2 .name{margin-top:1.2mm;font-size:8.5pt}
.part figure{margin:0 auto 5mm;width:90%}
.part p{break-inside:auto}
.part p.lh.sig{text-transform:none;letter-spacing:0;font-style:italic;font-size:8pt;text-align:right;margin:1mm 0 0;padding:0;break-before:avoid;white-space:normal}
.part p.lh.sig+p.lh.sig{margin-top:0}
.part p.lh.epi{text-transform:none;letter-spacing:0;font-style:italic;font-size:9pt;text-align:right;margin:0 0 4mm;padding:0}
.titlepage{padding-top:20mm}.titlepage .note{margin-top:12mm}
.toc{padding-top:2mm}.toc h2{margin-bottom:7mm}.toc li{margin-bottom:1.9mm;font-size:9.4pt}.toc .n{width:9mm}
"""''')
sys.path.insert(0, PIPE)
g = {"__name__": "__main__", "__file__": os.path.join(PIPE, "build_pdf.py")}
exec(compile(src, os.path.join(PIPE, "build_pdf.py"), "exec"), g)
