#!/bin/bash
# Russian (Gemini voice) chain for a one-video book, runs ON aak-llm in the BOOK FOLDER (the book's chain_ru.sh calls it):
#   waits for the Russian audio, adds the music, renders the video with the intro and end cards, makes subtitles + description and STOPS for review.
#   HOLD (default): marker AWAITING_REVIEW_RU, nothing is sent. Upload later (PRIVATE, then the local video is deleted):
#   HOLD_UPLOAD=no ../pipeline/chain_ru_gemini.sh <slug> <Prefix> [incoming-name]
# The Russian thumbnail, video_assets_ru/ and the cards are made on the Mac (make_video_assets.py, make_package.py, make_intro_outro.py with BOOK_LANG=ru).
set -u
SLUG=$1; PREFIX=$2; INBOX=${3:-$SLUG-ru}; WORKERS=${WORKERS:-4}
cd ~/bibliotheque-production/$SLUG || exit 1
export BOOK_DIR=$PWD BOOK_LANG=ru
say() { echo "[$(date +%H:%M:%S)] $*"; }
fail() { say "STOPPED: $*"; echo "$*" > CHAIN_RU_FAILED; exit 1; }
rm -f CHAIN_RU_FAILED
[ -e UPLOADED_RU ] && { say "already uploaded"; exit 0; }
say "waiting for the Russian audio"
while ( for p in $(pgrep -f make_audio_gemini); do [ "$(readlink /proc/$p/cwd)" = "$PWD" ] && exit 0; done; exit 1 ); do sleep 30; done
while [ "$(df --output=avail -BG ~ | tail -1 | tr -dc 0-9)" -lt 6 ]; do sleep 600; done
A_=${PREFIX}_RU_audiobook
[ -s $A_.mp3 ] && [ -s ${A_}_timing.json ] || fail "the Russian audio is missing (see run_audio_ru_daily.log)"
say "audio ready: $(ffprobe -v error -show_entries format=duration -of csv=p=0 $A_.mp3) s"
[ -d video_assets_ru ] || fail "video_assets_ru is missing (make it on the Mac: BOOK_LANG=ru make_video_assets.py)"
if [ ! -s ${PREFIX}_RU_YouTube.mp4 ]; then
  [ -s ${A_}_voice.mp3 ] || { cp $A_.mp3 ${A_}_voice.mp3; cp ${A_}_timing.json ${A_}_voice_timing.json; }
  ../venv/bin/python ../pipeline/add_music.py --src ${A_}_voice.mp3 --timing ${A_}_voice_timing.json --out $A_.mp3 --out-timing ${A_}_timing.json || fail "adding the music failed"
  say "rendering the video"
  rm -rf scenes video_only.mp4
  nice -n 5 ../venv/bin/python ../pipeline/make_video.py --workers $WORKERS > run_video_ru.log 2>&1
  [ -s ${PREFIX}_RU_YouTube.mp4 ] || fail "the video was not made (see run_video_ru.log)"
  rm -rf scenes video_only.mp4
fi
V=$(ffprobe -v error -show_entries format=duration -of csv=p=0 ${PREFIX}_RU_YouTube.mp4)
A=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $A_.mp3)
python3 -c "import sys; sys.exit(0 if abs($V-$A) < 0.5 else 1)" || fail "video $V s and audio $A s differ by more than half a second"
say "video ok: $V s (audio $A s)"
PKG_MODE=text ../venv/bin/python ../pipeline/make_package.py > run_package_ru.log 2>&1 || fail "subtitles/description failed (see run_package_ru.log)"
[ -s ${PREFIX}_RU_thumbnail.png ] || fail "the Russian thumbnail is missing (make it on the Mac with BOOK_LANG=ru PKG_MODE=thumb)"
say "package ready"
if [ "${HOLD_UPLOAD:-yes}" = yes ]; then : > AWAITING_REVIEW_RU; say "HOLD: video ready for review, not uploaded (AWAITING_REVIEW_RU)"; exit 0; fi
rm -f AWAITING_REVIEW_RU
SSHO="ssh -i $HOME/.ssh/id_ed25519_bibliotheque_deliver -o IdentitiesOnly=yes -o BatchMode=yes -o ConnectTimeout=20"
FILES="${PREFIX}_RU_YouTube.mp4 ${PREFIX}_RU_youtube_description.txt ${PREFIX}_RU_thumbnail.png"
say "sending to the main server: $INBOX"
for i in 1 2 3 4 5; do rsync -a --partial -e "$SSHO" $FILES deliver@$(cat "$HOME/.bibliotheque-server"):$INBOX/ && break; sleep 30; done
DIFF=$(rsync -ac --dry-run -i -e "$SSHO" $FILES deliver@$(cat "$HOME/.bibliotheque-server"):$INBOX/ | grep -c '^[<>]')
[ "$DIFF" = "0" ] || fail "the copy on the main server differs ($DIFF files)"
: > READY
rsync -a -e "$SSHO" READY deliver@$(cat "$HOME/.bibliotheque-server"):$INBOX/ || fail "could not drop the READY marker"
rm -f READY
../pipeline/wait_uploaded.sh $INBOX || fail "not uploaded; the video is kept here"
: > UPLOADED_RU; rm -f ${PREFIX}_RU_YouTube.mp4
say "done: uploaded (private), local video removed"
