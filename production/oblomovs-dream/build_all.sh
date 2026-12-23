#!/bin/sh
# PDFs, booklets, video assets and episode thumbnails (local only). Each step is retried: headless Chrome can fail when several books build at once.
# Texts, voice scripts and book.json come first: clean_source.py, build_inputs.py, make_book_json.py (these never touch the voice tables).
cd "$(dirname "$0")"
PY=../pipeline/.venv/bin/python
P=../pipeline
try() { for i in 1 2 3 4 5 6; do "$@" && return 0; echo "retry: $*"; sleep 10; done; echo "FAILED: $*"; exit 1; }
try $PY make_art.py
try $PY render.py
try $PY $P/build_pdf.py
try env BOOK_LANG=ru $PY $P/build_pdf.py
for s in "" _ru; do
  try $PY $P/make_booklet.py Oblomovs_Dream_A5_reading$s.pdf Oblomovs_Dream_A4_booklet$s.pdf
  try $PY $P/make_booklet.py Oblomovs_Dream_A5_reading$s.pdf Oblomovs_Dream_A4_booklet_duplex$s.pdf --fold
done
try $PY $P/make_video_assets.py
try env BOOK_LANG=ru $PY $P/make_video_assets.py
try $PY $P/make_episode_thumbs.py
try env BOOK_LANG=ru $PY $P/make_episode_thumbs.py
echo ALL DONE
