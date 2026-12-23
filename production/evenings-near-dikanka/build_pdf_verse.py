#!/usr/bin/env python3
"""The pipeline's build_pdf.py with one addition for this book: styles.json says which paragraphs are epigraphs, verse, epigraph sources, subtitles,
notes, scene breaks or glossary lines (the same numbers in the Russian and the English); they are set apart and verse keeps its lines.
publish_to_site.py picks this file up by its name. Run in this folder (BOOK_LANG=ru for the Russian)."""
import json, os, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "pipeline", "build_pdf.py")
src = open(P, encoding="utf-8").read()


def patch(old, new):
    global src
    assert src.count(old) == 1, "build_pdf.py changed: " + old
    src = src.replace(old, new)


patch("        for t in T[p]:\n", "        for j, t in enumerate(T[p]):\n            sty = STYLES.get(p, {}).get(str(j))\n")
patch("                ps.append(f'<p class=\"{\"\" if seen else (\"first nocap\" if t.lstrip()[:1] in \"—–-…\" else \"first\")}\">{html.escape(t)}</p>'); seen = True\n",
      "                if sty:\n                    ps.append(f'<p class=\"s-{sty}\">{html.escape(t)}</p>')\n                else:\n"
      "                    ps.append(f'<p class=\"{\"\" if seen else (\"first nocap\" if t.lstrip()[:1] in \"—–-…«“\\\"\" else \"first\")}\">{html.escape(t)}</p>'); seen = True\n")
patch("CSS += lastpage.CSS\n", "CSS += lastpage.CSS + EXTRA\n")
EXTRA = """
.part p.s-epi,.part p.s-verse{text-indent:0;text-align:left;white-space:pre-line;margin:0 0 2mm 16mm;font-size:9.4pt;line-height:1.4;hyphens:manual}
.part p.s-epi{font-style:italic;color:#4c3d31;margin-left:22mm}
.part p.s-sign{text-indent:0;text-align:right;font-size:8.6pt;color:#6b5a4a;margin:0 4mm 4mm 22mm}
.part p.s-sub{text-indent:0;text-align:center;font-style:italic;margin:0 0 5mm}
.part p.s-note{text-indent:0;font-size:8.6pt;line-height:1.4;margin:1mm 6mm 2mm;color:#5c4a3d}
.part p.s-break{text-indent:0;text-align:center;margin:3mm 0}
.part p.s-gloss{text-indent:-5mm;padding-left:5mm;text-align:left;font-size:9.4pt;line-height:1.4}
"""
STYLES = json.load(open(os.path.join(HERE, "styles.json"), encoding="utf-8"))
exec(compile(src, P, "exec"), {"__file__": P, "__name__": "__main__", "STYLES": STYLES, "EXTRA": EXTRA})
