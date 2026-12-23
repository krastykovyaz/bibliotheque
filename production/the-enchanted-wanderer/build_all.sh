#!/bin/sh
# Everything local, in order. Each step is retried (headless Chrome can fail when the machine is busy).
cd "$(dirname "$0")"
PY=../pipeline/.venv/bin/python
P=../pipeline
N=The_Enchanted_Wanderer
try() { for i in 1 2 3 4 5 6; do "$@" && return 0; echo "retry: $*"; sleep 10; done; echo "FAILED: $*"; exit 1; }
try $PY clean_source.py
try $PY build_inputs.py
for f in make_art_*.py; do try $PY $f; done
try $PY render.py
try $PY make_book_json.py
try $PY run_pipe.py build_pdf.py
try env BOOK_LANG=ru $PY run_pipe.py build_pdf.py
for s in "" _ru; do
  try $PY $P/make_booklet.py ${N}_A5_reading$s.pdf ${N}_A4_booklet$s.pdf
  try $PY $P/make_booklet.py ${N}_A5_reading$s.pdf ${N}_A4_booklet_duplex$s.pdf --fold
done
try $PY run_pipe.py make_video_assets.py
try env BOOK_LANG=ru $PY run_pipe.py make_video_assets.py
try $PY run_pipe.py make_episode_thumbs.py
try env BOOK_LANG=ru $PY run_pipe.py make_episode_thumbs.py
try $PY $P/make_series_square.py ${N}_series_card.png
echo ALL DONE
