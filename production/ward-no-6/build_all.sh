#!/bin/sh
# Everything local, in order. Each step is retried (headless Chrome can fail when the machine is busy; run_pipe.py also checks that Chrome wrote a good file).
cd "$(dirname "$0")"
PY=../pipeline/.venv/bin/python
N=Ward_No_6
try() { for i in 1 2 3 4 5 6; do "$@" && return 0; echo "retry: $*"; sleep 10; done; echo "FAILED: $*"; exit 1; }
try $PY clean_source.py
try $PY build_inputs.py
try $PY make_art.py
try $PY make_book_json.py
try $PY render.py
try $PY run_pipe.py build_pdf.py
try env BOOK_LANG=ru $PY run_pipe.py build_pdf.py
for s in "" _ru; do
  try $PY ../pipeline/make_booklet.py ${N}_A5_reading$s.pdf ${N}_A4_booklet$s.pdf
  try $PY ../pipeline/make_booklet.py ${N}_A5_reading$s.pdf ${N}_A4_booklet_duplex$s.pdf --fold
done
try $PY run_pipe.py make_video_assets.py
try env BOOK_LANG=ru $PY run_pipe.py make_video_assets.py
try $PY run_pipe.py make_episode_thumbs.py
try env BOOK_LANG=ru $PY run_pipe.py make_episode_thumbs.py
echo ALL DONE
