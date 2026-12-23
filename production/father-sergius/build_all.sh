#!/bin/bash
# Rebuilds everything that is made locally (no audio, no video, no upload). Run in this folder. Chrome steps go through run_pipe.py (retries when the busy Mac makes Chrome fail).
set -e
cd "$(dirname "$0")"
PY=../pipeline/.venv/bin/python; N=Father_Sergius; P=../pipeline
$PY -B clean_source.py; $PY -B build_inputs.py; $PY -B make_art.py; $PY -B make_book_json.py; $PY -B render.py
for L in en ru; do
  S=""; [ $L = ru ] && S="_ru"
  BOOK_LANG=$L $PY -B -W ignore run_pipe.py build_pdf.py
  $PY -B -W ignore $P/make_booklet.py ${N}_A5_reading$S.pdf ${N}_A4_booklet$S.pdf
  $PY -B -W ignore $P/make_booklet.py ${N}_A5_reading$S.pdf ${N}_A4_booklet_duplex$S.pdf --fold
  BOOK_LANG=$L $PY -B -W ignore run_pipe.py make_video_assets.py
  BOOK_LANG=$L $PY -B -W ignore run_pipe.py make_episode_thumbs.py
done
$PY -B -W ignore $P/make_series_square.py ${N}_series_card.png
echo ALL DONE
