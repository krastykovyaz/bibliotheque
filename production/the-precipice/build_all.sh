#!/bin/sh
# rebuilds the reading/booklet PDFs of this book (run in this folder)
PY=../pipeline/.venv/bin/python
$PY run_pipe.py build_pdf.py
BOOK_LANG=ru $PY run_pipe.py build_pdf.py
for L in "" _ru; do
  $PY ../pipeline/make_booklet.py The_Precipice_A5_reading$L.pdf The_Precipice_A4_booklet$L.pdf
  $PY ../pipeline/make_booklet.py The_Precipice_A5_reading$L.pdf The_Precipice_A4_booklet_duplex$L.pdf --fold
done
