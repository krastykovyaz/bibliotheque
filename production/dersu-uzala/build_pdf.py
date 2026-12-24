#!/usr/bin/env python3
"""Runs ../pipeline/build_pdf.py for this book (BOOK_LANG=ru for Russian) with three local changes, without editing the pipeline:
chapter summaries are set in italic, the author's footnotes in small type, and every chapter starts on a new page."""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PIPE = os.path.join(HERE, "..", "pipeline")
src = open(os.path.join(PIPE, "build_pdf.py"), encoding="utf-8").read()


def swap(old, new):
    global src
    assert src.count(old) == 1, old
    src = src.replace(old, new)


swap('.back{page:front;break-before:page;padding-top:14mm}', """.part:not(.start){break-before:page;margin-top:0;padding-top:8mm}
.part p.sum{text-indent:0;text-align:center;font-style:italic;font-size:8.8pt;line-height:1.4;color:#6b5a4a;margin:0 4mm 5mm;hyphens:manual;-webkit-hyphens:manual}
.part p.fnh{text-indent:0;text-align:center;font-size:8pt;letter-spacing:.2em;text-transform:uppercase;color:#6b5a4a;margin:6mm 0 2.5mm;break-after:avoid}
.part p.fn{text-indent:-1.6em;padding-left:1.6em;text-align:left;font-size:8.2pt;line-height:1.35;color:#4c3f35}
.back{page:front;break-before:page;padding-top:14mm}""")
swap('''            if t.startswith("§ "):       # a letter heading (its date) or a section marker
''', '''            if t.startswith("§ ") and " — " in t:
                ps.append(f'<p class="sum">{html.escape(t[2:])}</p>')
            elif t in ("§ Примечания автора", "§ Author’s notes"):
                ps.append(f'<p class="fnh">{html.escape(t[2:])}</p>')
            elif re.match(r"\\[\\d+\\] ", t):
                ps.append(f'<p class="fn">{html.escape(t)}</p>')
            elif t.startswith("§ "):
''')
swap('content:counter(page);font-family:Lora;', 'content:counter(page);font-family:Lora,LoraL,serif;')   # digits in the Russian book
swap('if "lh" not in x[:12])', 'if not any(c in x[:14] for c in (\'"lh"\', \'"sum"\')))')
sys.argv[0] = os.path.join(PIPE, "build_pdf.py")
os.environ["BOOK_DIR"] = HERE
exec(compile(src, sys.argv[0], "exec"), {"__name__": "__main__", "__file__": sys.argv[0]})
