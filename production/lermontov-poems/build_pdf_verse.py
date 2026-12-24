#!/usr/bin/env python3
"""Runs the shared pipeline/build_pdf.py for this book of poems (English and Russian): every line is a line of its own with a hanging turn-over and
the page's indents, a gap between stanzas, the subtitle / epigraph in italics, the date under each poem.
Usage in this folder:  [BOOK_LANG=ru] python build_pdf_verse.py"""
import os, sys
sys.dont_write_bytecode = True
PIPE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pipeline"))
src = open(os.path.join(PIPE, "build_pdf.py"), encoding="utf-8").read()


def patch(old, new):
    global src
    assert old in src, old
    src = src.replace(old, new)


# headings (§ text), dates (§ @text)
patch("""ps.append(f'<p class="lh">{html.escape(t[2:])}</p>')""",
      """ps.append(f'<p class="date">{html.escape(t[3:])}</p>' if t.startswith("§ @") else f'<p class="lh sub">{html.escape(t[2:])}</p>')""")
# verse: one block per line; no drop capitals; the epigraph of The Death of the Poet set small in italics
patch("""ps.append(f'<p class="{"" if seen else ("first nocap" if t.lstrip()[:1] in "—–-…" else "first")}">{html.escape(t)}</p>'); seen = True""",
      """ps.append(f'<p class="{"epi" if (p == "5" and not seen) else "v"}">' + "".join(f"<span>{html.escape(l)}</span>" for l in t.split("\\n")) + "</p>"); seen = True""")
patch("""k = next(i for i, x in enumerate(ps) if "lh" not in x[:12])""", """k = 0""")
patch("""'<span class="p">{page_numbers""" if False else """body = (head + first + rest) if start else (f'<div class="opening">{head}{first}</div>' + rest)""", "body = head + first + rest")
patch('"Original: «" + B[\'title_original\'] + "», " + str(B[\'year\']) + "."', '"Poems of 1830–1841."')
patch('{"<p class=\\"note\\">" + html.escape(R["note"]) + "</p>" if R else ""}', '<p class="note">{html.escape((R or B)["note"])}</p>')
patch("CSS += lastpage.CSS", '''CSS += lastpage.CSS
CSS += """
.toc{padding-top:2mm}.toc h2{margin-bottom:6mm}.toc li{margin:0 0 1.5mm;font-size:9.2pt;line-height:1.35}
.titlepage .note{margin-top:18mm}
.part h2{margin-bottom:4mm;break-inside:avoid}.part h2 .num{font-size:19pt}.part h2 .name{margin-top:1.2mm;font-size:8.5pt}
figure{margin-bottom:5mm}
.part p.v,.part p.epi{margin:0 0 3.2mm;padding-left:5mm;text-align:left;text-indent:0;hyphens:none;orphans:2;widows:2}
.part p.v span,.part p.epi span{display:block;padding-left:6mm;text-indent:-6mm}
.part p.v span:nth-child(2),.part p.v span:nth-last-child(-n+3){break-before:avoid}
.part p.epi{font-style:italic;font-size:8.6pt;line-height:1.4;padding-left:18mm;margin-bottom:4mm}
.part p.lh.sub{text-transform:none;letter-spacing:.04em;font-style:italic;font-size:9.5pt;margin:0 0 4mm}
.part p.date{text-indent:0;text-align:right;font-style:italic;font-size:8.6pt;color:#6b5a4a;margin:0;break-before:avoid}
"""''')
sys.path.insert(0, PIPE)
g = {"__name__": "__main__", "__file__": os.path.join(PIPE, "build_pdf.py")}
exec(compile(src, os.path.join(PIPE, "build_pdf.py"), "exec"), g)
