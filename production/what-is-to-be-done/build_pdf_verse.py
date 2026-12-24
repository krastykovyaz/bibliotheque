#!/usr/bin/env python3
"""The pipeline's build_pdf.py, with the line breaks of verse kept. Run from this folder: python build_pdf.py (BOOK_LANG=ru for Russian)."""
import os
D = os.path.dirname(os.path.abspath(__file__))
src = os.path.join(D, "..", "pipeline", "build_pdf.py")
code = open(src, encoding="utf-8").read()
old = ".part p{margin:0;"
assert old in code
code = code.replace(old, ".part p{white-space:pre-line;margin:0;")
os.environ.setdefault("BOOK_DIR", D)
exec(compile(code, src, "exec"), {"__file__": src, "__name__": "__main__"})
