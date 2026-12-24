#!/bin/sh
# Rebuilds the voice scripts, both reading PDFs and the four booklets. Run: sh build_all.sh
cd "$(dirname "$0")" || exit 1
PY=../pipeline/.venv/bin/python
export PYTHONDONTWRITEBYTECODE=1
set -e
python3 make_book_json.py
$PY -W ignore run_pipe.py build_pdf.py
BOOK_LANG=ru $PY -W ignore run_pipe.py build_pdf.py
for s in "" _ru; do
  $PY -W ignore ../pipeline/make_booklet.py The_Adolescent_A5_reading$s.pdf The_Adolescent_A4_booklet$s.pdf
  $PY -W ignore ../pipeline/make_booklet.py The_Adolescent_A5_reading$s.pdf The_Adolescent_A4_booklet_duplex$s.pdf --fold
done
echo BUILD-DONE
