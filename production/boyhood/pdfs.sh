#!/bin/bash
set -e
cd "$(dirname "$0")"
export BOOK_DIR=$PWD
P=../pipeline/.venv/bin/python
for L in en ru; do
  S=""; [ $L = ru ] && S=_ru
  BOOK_LANG=$L $P -W ignore ../pipeline/build_pdf.py
  $P -W ignore ../pipeline/make_booklet.py Boyhood_A5_reading$S.pdf Boyhood_A4_booklet$S.pdf
  $P -W ignore ../pipeline/make_booklet.py Boyhood_A5_reading$S.pdf Boyhood_A4_booklet_duplex$S.pdf --fold
done
echo PDFDONE
