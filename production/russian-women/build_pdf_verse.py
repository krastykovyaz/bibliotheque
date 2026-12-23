#!/usr/bin/env python3
"""Runs the shared pipeline/build_pdf.py for this verse poem (English and Russian): lines keep their breaks and indents, a small gap between stanzas,
no drop capital.  Usage in this folder:  [BOOK_LANG=ru] ../pipeline/.venv/bin/python build_pdf_verse.py
Speakers and section numbers stand centred; the author's footnotes ("* ...") are set small under their stanza."""
import os, subprocess, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
PIPE = os.path.abspath(os.path.join(HERE, "..", "pipeline"))
os.environ["BOOK_DIR"] = HERE
src = open(os.path.join(PIPE, "build_pdf.py"), encoding="utf-8").read()
LANG = os.environ.get("BOOK_LANG", "en")
_run = subprocess.run


def run(cmd, *a, **kw):
    """Headless Chrome may exit with an error code after writing a good file: accept a fresh, complete PDF; else try again."""
    out = next((c.split("=", 1)[1] for c in cmd if str(c).startswith("--print-to-pdf=")), None)
    if not out:
        return _run(cmd, *a, **kw)
    kw["check"] = False
    for _ in range(4):
        if os.path.exists(out):
            os.remove(out)
        r = _run(cmd, *a, timeout=300, **kw)
        if os.path.exists(out) and b"%%EOF" in open(out, "rb").read()[-2048:]:
            return r
    sys.exit("Chrome did not write the PDF")


subprocess.run = run


def patch(old, new):
    global src
    assert old in src, old
    src = src.replace(old, new)


patch(".part p{margin:0;text-align:justify;text-indent:1.35em;orphans:3;widows:3}",
      ".part p{margin:0 0 3mm;padding-left:9mm;text-align:left;text-indent:0;white-space:pre-line;hyphens:none;orphans:3;widows:3}")
patch(".part p.first::first-letter{float:left;font-size:3.5em;line-height:.82;padding:.05em .09em 0 0;color:#9c4a2e;font-weight:600}", "")
patch("""ps.append(f'<p class="lh">{html.escape(t[2:])}</p>')""",
      """ps.append(f'<p class="lh{" fn" if t.startswith("§ * ") else ""}">{html.escape(t[2:])}</p>')""")
patch("<h1>{TITLE}</h1>", '<h1>{TITLE}</h1><p style="margin:-6mm 0 9mm;font-style:italic;color:#9c4a2e">' + ("Поэмы" if LANG == "ru" else "Two Poems") + "</p>")
# long source note on the title page; every part opens a page under its picture
patch("CSS += lastpage.CSS", """CSS += lastpage.CSS
CSS += ".titlepage{padding-top:22mm}.titlepage .note{margin-top:12mm}.part h2+p{break-inside:auto}.part h2 .num{font-size:19pt}"
CSS += ".part p.lh{padding-left:0;text-indent:0;text-align:center;font-size:10pt;font-style:italic;letter-spacing:.04em;text-transform:none;color:#9c4a2e;margin:3.5mm 0 3mm;break-after:avoid;orphans:2;widows:2;white-space:normal}"
CSS += ".part p.lh.fn{text-align:left;font-size:8pt;line-height:1.4;color:#6b5a4a;margin:0 4mm 4mm 9mm;break-after:auto;hyphens:auto}" """)
if LANG == "ru":   # page numbers in Lora, not a fallback face
    patch("CSS += lastpage.CSS", """CSS += lastpage.CSS
CSS += "@page{@bottom-center{font-family:LoraL}}" """)
sys.path.insert(0, PIPE)
g = {"__name__": "__main__", "__file__": os.path.join(PIPE, "build_pdf.py")}
exec(compile(src, os.path.join(PIPE, "build_pdf.py"), "exec"), g)
