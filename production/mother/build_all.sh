#!/bin/sh
# Reading edition only (no voice, no video yet). Source and alignment steps are deterministic from raw/ and review/fix_R*.json.
cd "$(dirname "$0")"
PY=../pipeline/.venv/bin/python
P=../pipeline
N=Mother
try() { for i in 1 2 3 4 5 6; do "$@" && return 0; echo "retry: $*"; sleep 10; done; echo "FAILED: $*"; exit 1; }
try python3 clean_source.py
try python3 parse_en.py
try python3 align2.py
try python3 build_translation.py
try python3 make_art.py
try python3 make_book_json.py
try $PY render.py
try $PY run_pipe.py build_pdf.py
try env BOOK_LANG=ru $PY run_pipe.py build_pdf.py
for s in "" _ru; do
  try $PY $P/make_booklet.py ${N}_A5_reading$s.pdf ${N}_A4_booklet$s.pdf
  try $PY $P/make_booklet.py ${N}_A5_reading$s.pdf ${N}_A4_booklet_duplex$s.pdf --fold
done
echo ALL DONE
