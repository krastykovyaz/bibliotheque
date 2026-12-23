#!/bin/sh
# rebuilds the reading/booklet PDFs of this book (run in this folder)
set -e
PY=../pipeline/.venv/bin/python
$PY run_pipe.py build_pdf.py
BOOK_LANG=ru $PY run_pipe.py build_pdf.py
for L in "" _ru; do
  $PY ../pipeline/make_booklet.py My_Childhood_A5_reading$L.pdf My_Childhood_A4_booklet$L.pdf
  $PY ../pipeline/make_booklet.py My_Childhood_A5_reading$L.pdf My_Childhood_A4_booklet_duplex$L.pdf --fold
done
