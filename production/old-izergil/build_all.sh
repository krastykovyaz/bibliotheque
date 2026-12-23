#!/bin/sh
# Pictures, book.json, A5 PDFs and booklets (EN, RU), video stills. Every step is tried again if headless Chrome fails on a busy machine.
cd "$(dirname "$0")" || exit 1
export PYTHONDONTWRITEBYTECODE=1
PY=../pipeline/.venv/bin/python
try() { for i in 1 2 3 4 5 6; do "$@" && return 0; echo "retry $i: $*"; done; echo "FAILED: $*"; exit 1; }
try $PY render.py
try $PY make_book_json.py
try $PY ../pipeline/build_pdf.py
try env BOOK_LANG=ru $PY ../pipeline/build_pdf.py
for s in "" _ru; do
  try $PY -W ignore ../pipeline/make_booklet.py Old_Izergil_A5_reading$s.pdf Old_Izergil_A4_booklet$s.pdf
  try $PY -W ignore ../pipeline/make_booklet.py Old_Izergil_A5_reading$s.pdf Old_Izergil_A4_booklet_duplex$s.pdf --fold
done
try $PY ../pipeline/make_video_assets.py
try env BOOK_LANG=ru $PY ../pipeline/make_video_assets.py
echo BUILD DONE
