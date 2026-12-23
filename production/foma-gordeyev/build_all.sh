#!/bin/sh
# rebuilds the reading/booklet PDFs of this book (run in this folder)
PY=../pipeline/.venv/bin/python
$PY run_pipe.py build_pdf.py
BOOK_LANG=ru $PY run_pipe.py build_pdf.py
for L in "" _ru; do
  $PY ../pipeline/make_booklet.py Foma_Gordeyev_A5_reading$L.pdf Foma_Gordeyev_A4_booklet$L.pdf
  $PY ../pipeline/make_booklet.py Foma_Gordeyev_A5_reading$L.pdf Foma_Gordeyev_A4_booklet_duplex$L.pdf --fold
done
