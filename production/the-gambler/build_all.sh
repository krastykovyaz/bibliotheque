#!/bin/sh
# Everything local, in order: source, inputs, art, book.json, PNGs, PDFs, booklets, video assets, episode thumbnails.
# Each step is retried (headless Chrome can fail when many books build at once); the Chrome steps go through run_pipe.py, which checks the fresh output file.
# build_inputs.py never overwrites hand-set entries of voices_gemini*.json.
cd "$(dirname "$0")"
PY=../pipeline/.venv/bin/python
P=../pipeline
N=The_Gambler
try() { for i in 1 2 3 4 5 6; do "$@" && return 0; echo "retry: $*"; sleep 10; done; echo "FAILED: $*"; exit 1; }
try $PY clean_source.py
try $PY plan.py
try $PY build_inputs.py
try $PY make_art.py
try $PY make_book_json.py
try $PY render.py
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
echo ALL DONE
