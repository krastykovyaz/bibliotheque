#!/usr/bin/env python3
"""production/pipeline/build_pdf.py with a closer table of contents, so that the nineteen parts fit one page. Run in this folder
(BOOK_LANG=ru for the Russian). The pipeline script itself is not changed."""
import os
here = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(here, "..", "pipeline", "build_pdf.py")
src = open(path, encoding="utf-8").read()
old = ".toc li{display:flex;align-items:baseline;margin:0 0 3.3mm;font-size:10.6pt}"
assert old in src
src = src.replace(old, ".toc li{display:flex;align-items:baseline;margin:0 0 1.2mm;font-size:9.8pt;line-height:1.45}")
exec(compile(src, path, "exec"), {"__name__": "__main__", "__file__": os.path.abspath(path)})
