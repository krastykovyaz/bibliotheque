#!/bin/sh
# The four reading PDFs and booklets (A5, A4 cut-and-stack, A4 folded duplex; English and Russian). Run in this folder.
set -e
P=../pipeline/.venv/bin/python
N=Pushkin_Poems
$P build_pdf_verse.py
BOOK_LANG=ru $P build_pdf_verse.py
for L in "" _ru; do
  $P ../pipeline/make_booklet.py ${N}_A5_reading$L.pdf ${N}_A4_booklet$L.pdf
  $P ../pipeline/make_booklet.py ${N}_A5_reading$L.pdf ${N}_A4_booklet_duplex$L.pdf --fold
done
