#!/bin/sh
# PDFs, booklets, video assets and episode thumbnails (local only). Each step is retried: headless Chrome can fail when several books build at once.
cd "$(dirname "$0")"
PY=../pipeline/.venv/bin/python
P=../pipeline
try() { for i in 1 2 3 4 5 6; do "$@" && return 0; echo "retry: $*"; sleep 10; done; echo "FAILED: $*"; exit 1; }
try $PY clean_source.py
try $PY make_art.py
try $PY render.py
try $PY build_inputs.py
try $PY build_pdf_verse.py
try env BOOK_LANG=ru $PY build_pdf_verse.py
for s in "" _ru; do
  try $PY $P/make_booklet.py Boris_Godunov_A5_reading$s.pdf Boris_Godunov_A4_booklet$s.pdf
  try $PY $P/make_booklet.py Boris_Godunov_A5_reading$s.pdf Boris_Godunov_A4_booklet_duplex$s.pdf --fold
done
try $PY $P/make_video_assets.py
try env BOOK_LANG=ru $PY $P/make_video_assets.py
try $PY $P/make_episode_thumbs.py
try env BOOK_LANG=ru $PY $P/make_episode_thumbs.py
echo ALL DONE
