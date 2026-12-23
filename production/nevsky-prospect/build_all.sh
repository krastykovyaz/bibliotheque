#!/bin/sh
# Everything local, in order: inputs, art, book.json, PNGs, PDFs, booklets, video assets, episode thumbnails. Each step is retried (headless Chrome can fail when many books build at once).
# build_inputs.py never overwrites hand-set entries of voices_gemini*.json.
cd "$(dirname "$0")"
PY=../pipeline/.venv/bin/python
P=../pipeline
N=Nevsky_Prospect
try() { for i in 1 2 3 4 5 6; do "$@" && return 0; echo "retry: $*"; sleep 10; done; echo "FAILED: $*"; exit 1; }
try $PY -B clean_source.py
try $PY -B build_inputs.py
try $PY -B make_art.py
try $PY -B make_book_json.py
try $PY -B render.py
for L in en ru; do
  S=""; [ $L = ru ] && S="_ru"
  try env BOOK_LANG=$L $PY -B -W ignore run_pipe.py build_pdf.py
  try $PY -B -W ignore $P/make_booklet.py ${N}_A5_reading$S.pdf ${N}_A4_booklet$S.pdf
  try $PY -B -W ignore $P/make_booklet.py ${N}_A5_reading$S.pdf ${N}_A4_booklet_duplex$S.pdf --fold
  try env BOOK_LANG=$L $PY -B -W ignore run_pipe.py make_video_assets.py
  try env BOOK_LANG=$L $PY -B -W ignore run_pipe.py make_episode_thumbs.py
done
echo ALL DONE
