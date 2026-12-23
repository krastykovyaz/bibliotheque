#!/bin/bash
# A5 reading PDFs and both A4 booklets, English and Russian.  Run in this folder.
set -e
P=../pipeline/.venv/bin/python
X=$($P -c "import json;print(json.load(open('book.json'))['prefix'])")
rm -f art/png/cover_print.png art/png/cover_ru_print.png
$P -W ignore build_pdf_verse.py
BOOK_LANG=ru $P -W ignore build_pdf_verse.py
for s in "" _ru; do
  $P ../pipeline/make_booklet.py ${X}_A5_reading$s.pdf ${X}_A4_booklet$s.pdf
  $P ../pipeline/make_booklet.py ${X}_A5_reading$s.pdf ${X}_A4_booklet_duplex$s.pdf --fold
done
