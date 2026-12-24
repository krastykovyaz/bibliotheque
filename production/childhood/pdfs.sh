#!/bin/bash
cd production/childhood
export BOOK_DIR=$PWD
P=../pipeline/.venv/bin/python
$P -W ignore ../pipeline/build_pdf.py
$P -W ignore ../pipeline/make_booklet.py Childhood_A5_reading.pdf Childhood_A4_booklet.pdf
BOOK_LANG=ru $P -W ignore ../pipeline/build_pdf.py
$P -W ignore ../pipeline/make_booklet.py Childhood_A5_reading_ru.pdf Childhood_A4_booklet_ru.pdf
echo PDFDONE
