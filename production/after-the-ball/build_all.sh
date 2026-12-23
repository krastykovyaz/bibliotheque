#!/bin/sh
# Rebuilds the site package from raw/: texts, art, book.json, A5 PDFs and A4 booklets (EN, RU).
set -e
cd "$(dirname "$0")"
P=../pipeline; PY=$P/.venv/bin/python
$PY make_texts.py >/dev/null
$PY make_art.py
$PY render.py
$PY make_book_json.py
for L in ru en; do
  S=""; [ $L = ru ] && S=_ru
  BOOK_LANG=$L $PY $P/build_pdf.py
  $PY $P/make_booklet.py After_the_Ball_A5_reading$S.pdf After_the_Ball_A4_booklet$S.pdf
  $PY $P/make_booklet.py After_the_Ball_A5_reading$S.pdf After_the_Ball_A4_booklet_duplex$S.pdf --fold
done
