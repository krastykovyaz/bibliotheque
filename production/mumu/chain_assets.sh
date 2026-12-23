#!/bin/sh
# video stills, strips, title cards and thumbnails (no audio, no render). Run in this folder.
set -e
PY=../pipeline/.venv/bin/python
$PY -W ignore chrome_tolerant.py ../pipeline/make_video_assets.py
BOOK_LANG=ru $PY -W ignore chrome_tolerant.py ../pipeline/make_video_assets.py
PKG_MODE=thumb $PY -W ignore chrome_tolerant.py ../pipeline/make_package.py
PKG_MODE=thumb BOOK_LANG=ru $PY -W ignore chrome_tolerant.py ../pipeline/make_package.py
$PY -W ignore chrome_tolerant.py ../pipeline/make_episode_thumbs.py
BOOK_LANG=ru $PY -W ignore chrome_tolerant.py ../pipeline/make_episode_thumbs.py
echo ASSETS-DONE
