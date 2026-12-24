#!/usr/bin/env python3
"""Runs the shared pipeline/build_pdf.py for this verse book (English and Russian), as production/anna-snegina does: lines keep their breaks, a small
gap between stanzas, headings inside a poem and the date of each poem in a small style.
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
# headings inside a poem; the epigraph of The Railway (speech lines, then its source)
patch("""ps.append(f'<p class="lh">{html.escape(t[2:])}</p>')""",
      """ps.append(f'<p class="lh">{html.escape(t[2:])}</p>' if "\\n" not in t else '<p class="lh epi">{}<span>{}</span></p>'.format(*map(html.escape, t[2:].rsplit("\\n", 1))))""")
# the two words that are in italics on ru.wikisource
patch("""html.escape(t)}</p>'); seen = True""",
      """html.escape(t).replace("и он мне", "и <i>он</i> мне").replace("недоимку дарю!..“", "<i>недоимку дарю!..</i>“")}</p>'); seen = True""")
# a selection has no single original: the line on the title page
patch(""""Original: «" + B['title_original'] + "», " + str(B['year']) + "." """, """"From the Russian originals of 1845–1874." """)
# the date under each poem
patch("""{fig}{body}</section>')""", """{fig}{body}<p class="date">{html.escape((R or B)["dates"][p])}</p></section>')""")
# the note on the title (both languages)
patch('{"<p class=\\"note\\">" + html.escape(R["note"]) + "</p>" if R else ""}', '<p class="note">{html.escape((R or B)["note"])}</p>')
# every poem has its own picture and begins a page
patch('body = (head + first + rest) if start else (f\'<div class="opening">{head}{first}</div>\' + rest)', "body = head + first + rest")
patch("CSS += lastpage.CSS", '''CSS += lastpage.CSS
CSS += """
.part h2{margin-bottom:3.5mm;break-inside:avoid}.part h2 .num{font-size:19pt}.part h2 .name{margin-top:1.2mm;font-size:8.5pt}
.part p{margin-bottom:3mm;padding-left:6mm}
.part p.lh.epi{text-transform:none;letter-spacing:0;font-style:italic;font-size:9pt;line-height:1.4;text-align:right;padding-left:14mm;margin:0 0 5mm;white-space:pre-line}
.part p.lh.epi span{display:block;font-style:normal;font-size:7.8pt;margin-top:1mm}
figure.inline{margin:4mm 5mm}
.part p.date{text-align:right;font-style:italic;font-size:8pt;color:#7a6a58;margin:1mm 0 0;break-before:avoid}
.part p.lh{white-space:normal}.part p.lh.epi{white-space:pre-line}
"""''')
sys.path.insert(0, PIPE)
g = {"__name__": "__main__", "__file__": os.path.join(PIPE, "build_pdf.py")}
exec(compile(src, os.path.join(PIPE, "build_pdf.py"), "exec"), g)
