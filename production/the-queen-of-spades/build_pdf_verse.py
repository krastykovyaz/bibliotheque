#!/usr/bin/env python3
"""Runs the shared pipeline/build_pdf.py with additions for this book: the epigraphs are set as epigraphs (the verse one keeps its lines, the
source lines are on the right), the epigraph of the whole tale stands above the number of chapter I, and the conclusion has its name for a
heading instead of a numeral. publish_to_site.py picks this file up by its name.
Usage in this folder:  [BOOK_LANG=ru] python3 build_pdf_verse.py"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
PIPE = os.path.abspath(os.path.join(HERE, "..", "pipeline"))
src = open(os.path.join(PIPE, "build_pdf.py"), encoding="utf-8").read()


def sub(old, new):
    global src
    assert src.count(old) == 1, old
    src = src.replace(old, new)


css = ".part p.first{text-indent:0}"
sub(css, css + "\n.part p.lh.epi{white-space:pre-line;text-transform:none;letter-spacing:0;font-style:italic;font-size:9.2pt;line-height:1.4;text-align:left;color:#4a3b30;margin:0 0 1.2mm 38%;hyphens:none;-webkit-hyphens:none}"
               "\n.part p.lh.verse{margin-left:50%;font-size:8.4pt;line-height:1.16;break-inside:avoid;margin-bottom:0}#part-I h2{margin-bottom:3mm}#part-I figure{margin-bottom:4mm}#part-I p.lh.esrc{margin-bottom:0}"
               "\n.part p.lh.esrc{text-transform:none;letter-spacing:0;font-size:8.4pt;text-align:right;color:#7a6a58;margin:0 0 5mm}"
               "\n.part p.lh.esrc+p{margin-top:0}.part p.lh.epi+p:not(.lh){margin-top:5mm}.part p.lh.general{margin-top:0}"
               "\n.part h2 .num.word{font-size:19pt;letter-spacing:.03em}\n.titlepage h1{hyphens:none;-webkit-hyphens:none}")
sub("        for t in T[p]:\n", "        for i_, t in enumerate(T[p], 1):\n")
sub("""                ps.append(f'<p class="lh">{html.escape(t[2:])}</p>')""",
    """                kind = "esrc" if (p, i_) in SOURCES else "epi verse" if t.count(chr(10)) > 5 else "epi"
                ps.append(f'<p class="lh {kind}">{html.escape(t[2:])}</p>')""")
sub("""        k = next(i for i, x in enumerate(ps) if "lh" not in x[:12])""",
    """        lead = ""
        if p == "I":       # the epigraph of the whole tale, above the chapter number
            lead = '<div style="margin:0 0 6mm">' + "".join(ps[:2]) + "</div>"
            ps = ps[2:]
        k = next(i for i, x in enumerate(ps) if "lh" not in x[:12])""")
sub("""        head = f'<h2><span class="num">{p}</span><span class="name">{html.escape(NAMES[p])}</span></h2>'""",
    """        head = (f'<h2><span class="num word">{html.escape(NAMES[p])}</span></h2>' if p == PARTS[-1] else
                f'<h2><span class="num">{p}</span><span class="name">{html.escape(NAMES[p])}</span></h2>')
        head = lead + head""")
sub("""f'<li><span class="n">{p}</span>""", """f'<li><span class="n">{"" if p == PARTS[-1] else p}</span>""")
sub("""                    if t in PARTS and 18 < s["size"] < 30 and t not in found:
                        found[t] = i + 1""",
    """                    if t == NAMES[PARTS[-1]] and 16 < s["size"] < 30:
                        t = PARTS[-1]
                    if t in PARTS and 16 < s["size"] < 30 and t not in found:
                        found[t] = i + 1""")
# on a busy machine headless Chrome may exit with code 2 after writing a good file: judge by the file, and try again
a, b = src.index("    subprocess.run([CHROME"), src.index("def find_pages")
src = src[:a] + '''    for attempt in range(4):
        if os.path.exists(OUT_PDF):
            os.remove(OUT_PDF)
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--virtual-time-budget=15000",
                        f"--print-to-pdf={OUT_PDF}", f"file://{html_path}"], capture_output=True)
        try:
            if len(pymupdf.open(OUT_PDF)) > 5:
                return
        except Exception:
            pass
    sys.exit("Chrome did not write the PDF")


''' + src[b:]
sys.path.insert(0, PIPE)
g = {"__name__": "__main__", "__file__": os.path.join(PIPE, "build_pdf.py"),
     "SOURCES": {tuple(x) for x in json.load(open(os.path.join(HERE, "epigraphs.json")))}}
exec(compile(src, os.path.join(PIPE, "build_pdf.py"), "exec"), g)
