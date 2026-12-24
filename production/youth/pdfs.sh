#!/bin/bash
cd production/youth
export BOOK_DIR=$PWD
P=../pipeline/.venv/bin/python
set -e
$P make_cover.py
$P render.py
$P -W ignore ../pipeline/build_pdf.py
$P -W ignore ../pipeline/make_booklet.py Youth_A5_reading.pdf Youth_A4_booklet.pdf
$P -W ignore ../pipeline/make_booklet.py Youth_A5_reading.pdf Youth_A4_booklet_duplex.pdf --fold
BOOK_LANG=ru $P -W ignore ../pipeline/build_pdf.py
$P -W ignore ../pipeline/make_booklet.py Youth_A5_reading_ru.pdf Youth_A4_booklet_ru.pdf
$P -W ignore ../pipeline/make_booklet.py Youth_A5_reading_ru.pdf Youth_A4_booklet_duplex_ru.pdf --fold
echo PDFDONE
