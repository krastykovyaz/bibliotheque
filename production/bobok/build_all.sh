#!/bin/bash
# Local build only: inputs, art, PDFs, booklets, video stills, thumbnails. No audio, no video. Chrome may exit with code 2 on a busy machine: retried.
set -e
cd "$(dirname "$0")"
PY=../pipeline/.venv/bin/python
try() { for i in 1 2 3 4; do "$@" && return 0; echo "retry: $*"; done; return 1; }
$PY build_inputs.py | grep -v "^CHECK"; $PY make_book_json.py; $PY make_art.py; $PY render.py
export BOOK_DIR=$PWD
for L in en ru; do
  S=""; [ $L = ru ] && S=_ru
  BOOK_LANG=$L try $PY ../pipeline/build_pdf.py
  $PY ../pipeline/make_booklet.py Bobok_A5_reading$S.pdf Bobok_A4_booklet$S.pdf
  $PY ../pipeline/make_booklet.py Bobok_A5_reading$S.pdf Bobok_A4_booklet_duplex$S.pdf --fold
  BOOK_LANG=$L try $PY ../pipeline/make_video_assets.py
  BOOK_LANG=$L PKG_MODE=thumb try $PY ../pipeline/make_package.py
done
rm -rf tmp
