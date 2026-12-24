#!/usr/bin/env python3
"""Runs the shared pipeline/build_pdf.py with this novel's layout: long chapter titles (they wrap in the contents), chapter epigraphs set
apart, verse lines kept, and the drop capital on the first paragraph of the narrative.
Usage in this folder:  [BOOK_LANG=ru] python build_pdf_verse.py"""
import os, subprocess, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
PIPE = os.path.abspath(os.path.join(HERE, "..", "pipeline"))
os.environ["BOOK_DIR"] = HERE
src = open(os.path.join(PIPE, "build_pdf.py"), encoding="utf-8").read()
_run = subprocess.run


def run(cmd, *a, **kw):
    """Headless Chrome may exit with an error code (or hang) after writing a good file: accept a fresh, complete PDF; else try again."""
    out = next((c.split("=", 1)[1] for c in cmd if str(c).startswith("--print-to-pdf=")), None)
    if not out:
        return _run(cmd, *a, **kw)
    kw["check"] = False
    for _ in range(3):
        if os.path.exists(out):
            os.remove(out)
        try:
            r = _run(cmd, *a, timeout=900, **kw)
        except subprocess.TimeoutExpired:
            r = None
        if os.path.exists(out) and b"%%EOF" in open(out, "rb").read()[-2048:]:
            return r
    sys.exit("Chrome did not write the PDF")


subprocess.run = run


def patch(old, new):
    global src
    assert old in src, old
    src = src.replace(old, new)


patch(".toc li{display:flex;align-items:baseline;margin:0 0 3.3mm;font-size:10.6pt}", ".toc li{display:flex;align-items:baseline;margin:0 0 3mm;font-size:9.4pt;line-height:1.35}")
patch(".toc .t{flex:0 0 auto}", ".toc .t{flex:0 1 auto}")
patch(".toc .d{flex:1;", ".toc .d{flex:1 0 6mm;")
patch(".part h2 .name{display:block;font-size:9.5pt;letter-spacing:.2em;", ".part h2 .name{display:block;margin-left:6mm;margin-right:6mm;line-height:1.5;hyphens:none;font-size:8.6pt;letter-spacing:.14em;")
patch(".part p.first{text-indent:0}", ".part p.first{text-indent:0}"
      ".part p.epi{text-indent:0;text-align:left;margin:0 0 0 24mm;font-size:9.2pt;line-height:1.4;font-style:italic;white-space:pre-line;hyphens:none}"
      ".part p.attr{text-indent:0;text-align:right;margin:1.5mm 4mm 0 0;font-size:8.8pt;color:#6b5a4a}"
      ".part p.vs{text-indent:0;text-align:left;white-space:pre-line;hyphens:none;margin:2.5mm 0 2.5mm 10mm}")
patch("""        for t in T[p]:
            if t.startswith("§ "):""", """        epi = next((i for i, t in enumerate(T[p]) if t.startswith("§ ")), 0) if p in PARTS[1:-1] else 0
        for j, t in enumerate(T[p]):
            if j < epi:
                ps.append(f'<p class="{"attr" if j == epi - 1 else "epi"}">{html.escape(t)}</p>')
            elif chr(10) in t:
                ps.append(f'<p class="vs">{html.escape(t)}</p>')
            elif t.startswith("§ "):""")
patch("""t.lstrip()[:1] in "—–-…" else""", """t.lstrip()[:1] in "—–-…" or len(t) < 120 else""")
sys.path.insert(0, PIPE)
g = {"__name__": "__main__", "__file__": os.path.join(PIPE, "build_pdf.py")}
exec(compile(src, os.path.join(PIPE, "build_pdf.py"), "exec"), g)
