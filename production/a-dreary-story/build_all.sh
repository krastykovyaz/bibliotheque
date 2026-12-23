#!/bin/bash
# Rebuilds everything that is made locally (no audio, no video, no upload). Run in this folder.
# Chrome steps go through run_pipe.py (headless Chrome may exit with an error after writing a good file: the file is checked and the call repeated).
set -e
cd "$(dirname "$0")"
PY=../pipeline/.venv/bin/python; P=A_Dreary_Story
$PY -B clean_source.py; $PY -B build_inputs.py; $PY -B make_art.py; $PY -B make_book_json.py; $PY -B render.py
for L in en ru; do
  S=""; [ $L = ru ] && S="_ru"
  BOOK_LANG=$L $PY -B -W ignore run_pipe.py build_pdf.py
  $PY -B -W ignore ../pipeline/make_booklet.py ${P}_A5_reading$S.pdf ${P}_A4_booklet$S.pdf
  $PY -B -W ignore ../pipeline/make_booklet.py ${P}_A5_reading$S.pdf ${P}_A4_booklet_duplex$S.pdf --fold
  BOOK_LANG=$L $PY -B -W ignore run_pipe.py make_video_assets.py
  BOOK_LANG=$L $PY -B -W ignore run_pipe.py make_episode_thumbs.py
done
$PY -B -W ignore ../pipeline/make_series_square.py ${P}_series_card.png
echo ALL DONE
