#!/usr/bin/env python3
"""Runs the shared pipeline/build_pdf.py for verse (English and Russian): lines keep their breaks, left aligned, a small gap between stanzas;
section numbers in gold, speakers' names as in print, Lermontov's footnotes under their stanza.  Usage in this folder:  [BOOK_LANG=ru] python build_pdf_verse.py"""
import os, sys
sys.dont_write_bytecode = True
PIPE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pipeline"))
src = open(os.path.join(PIPE, "build_pdf.py"), encoding="utf-8").read()


def patch(old, new):
    global src
    assert old in src, old
    src = src.replace(old, new)


patch(".part p{margin:0;text-align:justify;text-indent:1.35em;orphans:3;widows:3}",
      ".part p{margin:0 0 3.2mm;text-align:left;text-indent:0;white-space:pre-line;hyphens:none;orphans:3;widows:3}")
patch(".back{page:front;", ".part p.lh.sec{font-size:11pt;letter-spacing:.12em;color:#9c4a2e;font-weight:600;margin:4.5mm 0 3mm}\n"
      ".part p.fn{font-size:8pt;line-height:1.35;font-style:italic;color:#6b5a4a;margin:-1.4mm 0 3.4mm;break-before:avoid}\n.back{page:front;")
patch("""ps.append(f'<p class="lh">{html.escape(t[2:])}</p>')""",
      """ps.append(f'<p class="lh{" sec" if re.fullmatch("[IVX]+", t[2:]) else ""}">{html.escape(t[2:])}</p>')""")
patch("""                n += 1\n""",
      """                for l in t.split("\\n"):\n                    note = B["footnotes"][LANG].get(l.strip())\n                    if note:\n"""
      """                        ps.append(f'<p class="fn">{html.escape(note)}</p>')\n                n += 1\n""")
sys.path.insert(0, PIPE)
g = {"__name__": "__main__", "__file__": os.path.join(PIPE, "build_pdf.py")}
exec(compile(src, os.path.join(PIPE, "build_pdf.py"), "exec"), g)
