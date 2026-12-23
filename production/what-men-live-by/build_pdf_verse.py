#!/usr/bin/env python3
"""The pipeline's build_pdf.py with one addition: the first book.json "epigraph" paragraphs of part I (the verses from the First Epistle of
John) get a page of their own before part I, in italics, and the drop capital goes to the first paragraph of the story.
Run from the book folder: python build_pdf_verse.py   (BOOK_LANG=ru for the Russian edition). A copy of build_pdf_epigraph.py under the
name publish_to_site.py looks for; without it the plain builder runs and the epigraph page is lost."""
import os

PIPE_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pipeline", "build_pdf.py")
src = open(PIPE_SCRIPT, encoding="utf-8").read()


def swap(old, new):
    global src
    assert src.count(old) == 1, "build_pdf.py has changed: " + old
    src = src.replace(old, new)


swap("ps, seen, n = [], False, 0", 'ps, seen, n = [], False, (B["epigraph"] if p == PARTS[0] else 0)')
swap("for t in T[p]:", 'for t in (T[p][B["epigraph"]:] if p == PARTS[0] else T[p]):')
swap("{''.join(parts)}", "{epigraph_page()}\n{''.join(parts)}")
swap("def page_html(page_numbers):", '''CSS += """
.epi{page:front;break-after:page;padding:6mm 5mm 0;font-style:italic;font-size:9.6pt;line-height:1.45;color:#4a3b30}
.epi p{margin:0 0 3.4mm;text-align:left;hyphens:manual;-webkit-hyphens:manual}
.epi .ref{font-style:normal;font-size:8pt;color:#9c4a2e;white-space:nowrap}
"""


def epigraph_page():
    out = []
    for t in T[PARTS[0]][:B["epigraph"]]:
        text, ref = t.rsplit(" (", 1)
        out.append(f'<p>{html.escape(text)} <span class="ref">({html.escape(ref)}</span></p>')
    return '<section class="epi">' + "".join(out) + "</section>"


def page_html(page_numbers):''')
exec(compile(src, PIPE_SCRIPT, "exec"), {"__name__": "__main__", "__file__": os.path.abspath(PIPE_SCRIPT)})
