#!/bin/sh
# Reading edition only: texts, art, book.json, A5 PDFs and A4 booklets, EN and RU. (raw/ is made by fetch.py.)
cd "$(dirname "$0")" || exit 1
export PYTHONDONTWRITEBYTECODE=1
PY=../pipeline/.venv/bin/python
P=../pipeline
N=History_of_a_Town
set -e
$PY clean_source.py
$PY make_translation.py
for x in a b c; do $PY make_art_$x.py; done
$PY render.py
$PY make_book_json.py
BOOK_LANG=en $PY run_pipe.py
BOOK_LANG=ru $PY run_pipe.py
for s in "" _ru; do
  $PY $P/make_booklet.py ${N}_A5_reading$s.pdf ${N}_A4_booklet$s.pdf
  $PY $P/make_booklet.py ${N}_A5_reading$s.pdf ${N}_A4_booklet_duplex$s.pdf --fold
done
echo ALL DONE
