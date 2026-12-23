#!/bin/sh
# Everything local, in order (no audio, no video render, no upload). Each step is retried: headless Chrome can fail when the machine is busy.
# Hand-set voices in voices_gemini*.json are never overwritten by build_inputs.py.
cd "$(dirname "$0")"
PY=../pipeline/.venv/bin/python
P=../pipeline
N=First_Love
try() { for i in 1 2 3 4 5 6; do "$@" && return 0; echo "retry: $*"; sleep 10; done; echo "FAILED: $*"; exit 1; }
try $PY -B clean_source.py
try $PY -B build_inputs.py
try $PY -B make_art.py
try $PY -B make_book_json.py
try $PY -B render.py
try env BOOK_LANG=en $PY -B -W ignore run_pipe.py build_pdf.py
try env BOOK_LANG=ru $PY -B -W ignore run_pipe.py build_pdf.py
for s in "" _ru; do
  try $PY -B -W ignore $P/make_booklet.py ${N}_A5_reading$s.pdf ${N}_A4_booklet$s.pdf
  try $PY -B -W ignore $P/make_booklet.py ${N}_A5_reading$s.pdf ${N}_A4_booklet_duplex$s.pdf --fold
done
try env BOOK_LANG=en $PY -B -W ignore run_pipe.py make_video_assets.py
try env BOOK_LANG=ru $PY -B -W ignore run_pipe.py make_video_assets.py
try env BOOK_LANG=en $PY -B -W ignore run_pipe.py make_episode_thumbs.py
try env BOOK_LANG=ru $PY -B -W ignore run_pipe.py make_episode_thumbs.py
echo ALL DONE
