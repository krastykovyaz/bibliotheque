#!/bin/sh
# rebuilds the pictures and the reading/booklet PDFs of this book (run in this folder)
set -e
PY=../pipeline/.venv/bin/python
export PYTHONDONTWRITEBYTECODE=1
$PY clean_source.py
$PY assemble.py
$PY make_art.py
$PY render.py
$PY make_book_json.py
$PY build.py
BOOK_LANG=ru $PY build.py
for L in "" _ru; do
  A=Journey_From_Petersburg_To_Moscow_A5_reading$L.pdf
  $PY ../pipeline/make_booklet.py $A Journey_From_Petersburg_To_Moscow_A4_booklet$L.pdf
  $PY ../pipeline/make_booklet.py $A Journey_From_Petersburg_To_Moscow_A4_booklet_duplex$L.pdf --fold
done
