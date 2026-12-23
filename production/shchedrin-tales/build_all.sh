#!/bin/sh
# Reading edition only: book.json, art, A5 PDFs and A4 booklets, EN and RU.
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
PY=../pipeline/.venv/bin/python
P=../pipeline
N=Shchedrin_Tales
try() { for i in 1 2 3; do "$@" && return 0; echo "retry: $*"; sleep 10; done; echo "FAILED: $*"; exit 1; }
try $PY make_art.py
try $PY make_book_json.py
try $PY render.py
try env BOOK_LANG=en $PY $P/build_pdf.py
try env BOOK_LANG=ru $PY $P/build_pdf.py
for s in "" _ru; do
  try $PY $P/make_booklet.py ${N}_A5_reading$s.pdf ${N}_A4_booklet$s.pdf
  try $PY $P/make_booklet.py ${N}_A5_reading$s.pdf ${N}_A4_booklet_duplex$s.pdf --fold
done
echo ALL DONE
