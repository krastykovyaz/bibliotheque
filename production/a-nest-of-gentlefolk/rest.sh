#!/bin/sh
cd "$(dirname "$0")"
PY=../pipeline/.venv/bin/python
try() { for i in 1 2 3 4 5 6 7 8; do "$@" && return 0; echo "retry: $*"; sleep 10; done; echo "FAILED: $*"; exit 1; }
try $PY run_pipe.py make_video_assets.py
try env BOOK_LANG=ru $PY run_pipe.py make_video_assets.py
try $PY run_pipe.py make_episode_thumbs.py
try env BOOK_LANG=ru $PY run_pipe.py make_episode_thumbs.py
echo ALL DONE
