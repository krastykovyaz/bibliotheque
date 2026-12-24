#!/bin/bash
# English re-voicing with Gemini (the published Kokoro files are never touched), runs ON aak-llm in the BOOK FOLDER (started by gemini_daily.sh
# after the audio <Prefix>_GEMINI_audiobook.mp3 is finished, inside "flock gemini_render.lock", so one render at a time):
#   waits for this book's audio job, renders the video with the Gemini audio and the video_assets of the Kokoro video,
#   makes the subtitles and the description (PKG_MODE=text, files with the GEMINI infix), uploads PRIVATE and deletes the local video.
#   cd ~/bibliotheque-production/<slug> && ../pipeline/chain_en_gemini.sh <slug> <Prefix>
# Output: <Prefix>_GEMINI_YouTube.mp4, <Prefix>_GEMINI.srt, <Prefix>_GEMINI_youtube_description.txt. The thumbnail is the Kokoro one (<Prefix>_thumbnail.png).
set -u
SLUG=$1; PREFIX=$2; WORKERS=${WORKERS:-4}
cd ~/bibliotheque-production/$SLUG || exit 1
export BOOK_DIR=$PWD BOOK_LANG=en BOOK_TAG=_GEMINI
say() { echo "[$(date +%H:%M:%S)] $*"; }
fail() { say "STOPPED: $*"; echo "$*" > CHAIN_EN_GEMINI_FAILED; exit 1; }
rm -f CHAIN_EN_GEMINI_FAILED
[ -e UPLOADED_EN_GEMINI ] && { say "already uploaded"; exit 0; }
say "waiting for the English Gemini audio"
while ( for p in $(pgrep -f make_audio_gemini); do [ "$(readlink /proc/$p/cwd)" = "$PWD" ] && exit 0; done; exit 1 ); do sleep 30; done   # only this book's own audio job
A_=${PREFIX}_GEMINI_audiobook
[ -s $A_.mp3 ] && [ -s ${A_}_timing.json ] || fail "the Gemini audio is missing (see run_audio_en_gemini_daily.log; a daily quota stop needs a re-run)"
say "audio ready: $(ffprobe -v error -show_entries format=duration -of csv=p=0 $A_.mp3) s"
[ -d video_assets ] || fail "video_assets is missing"
if [ ! -s ${PREFIX}_GEMINI_YouTube.mp4 ]; then
  while [ "$(df --output=avail -BG ~ | tail -1 | tr -dc 0-9)" -lt 6 ]; do sleep 600; done   # needs about 6 GB free for the render (the disk was nearly full on 2026-11-28)
  # music: warm-up intro, quiet under the voice, swells in longer pauses between the parts, ending (the voice-only audio and timing are kept as *_voice*)
  [ -s ${A_}_voice.mp3 ] || { cp $A_.mp3 ${A_}_voice.mp3; cp ${A_}_timing.json ${A_}_voice_timing.json; }
  ../venv/bin/python ../pipeline/add_music.py --src ${A_}_voice.mp3 --timing ${A_}_voice_timing.json --out $A_.mp3 --out-timing ${A_}_timing.json || fail "adding the music failed"
  say "music added: $(ffprobe -v error -show_entries format=duration -of csv=p=0 $A_.mp3) s"
  say "rendering the video"
  rm -rf scenes video_only.mp4
  nice -n 5 ../venv/bin/python ../pipeline/make_video.py --workers $WORKERS > run_video_en_gemini.log 2>&1
  [ -s ${PREFIX}_GEMINI_YouTube.mp4 ] || fail "the video was not made (see run_video_en_gemini.log)"
  rm -rf scenes video_only.mp4      # the intermediate pieces are not needed any more (disk)
fi
V=$(ffprobe -v error -show_entries format=duration -of csv=p=0 ${PREFIX}_GEMINI_YouTube.mp4)
A=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $A_.mp3)
python3 -c "import sys; sys.exit(0 if abs($V-$A) < 0.5 else 1)" || fail "video $V s and audio $A s differ by more than half a second"
say "video ok: $V s (audio $A s)"
PKG_MODE=text ../venv/bin/python ../pipeline/make_package.py > run_package_en_gemini.log 2>&1 || fail "subtitles/description failed (see run_package_en_gemini.log)"
say "package ready"
# HOLD (default): the user looks at the video before it goes to YouTube. Upload later with: HOLD_UPLOAD=no ../pipeline/chain_en_gemini.sh <slug> <Prefix> (it reuses the video)
if [ "${HOLD_UPLOAD:-yes}" = yes ]; then : > AWAITING_REVIEW; say "HOLD: video ready for review, not uploaded (AWAITING_REVIEW)"; exit 0; fi
rm -f AWAITING_REVIEW
# upload as PRIVATE (it replaces the Kokoro video once the user makes it public), then delete the local video
[ -s ${PREFIX}_thumbnail.png ] || fail "the thumbnail ${PREFIX}_thumbnail.png is missing"
INBOX=$SLUG-gemini
SSHO="ssh -i $HOME/.ssh/id_ed25519_bibliotheque_deliver -o IdentitiesOnly=yes -o BatchMode=yes -o ConnectTimeout=20"
FILES="${PREFIX}_GEMINI_YouTube.mp4 ${PREFIX}_GEMINI_youtube_description.txt ${PREFIX}_thumbnail.png"
say "sending to the main server: $INBOX"
for i in 1 2 3 4 5; do rsync -a --partial -e "$SSHO" $FILES deliver@$(cat "$HOME/.bibliotheque-server"):$INBOX/ && break; sleep 30; done
DIFF=$(rsync -ac --dry-run -i -e "$SSHO" $FILES deliver@$(cat "$HOME/.bibliotheque-server"):$INBOX/ | grep -c '^[<>]')
[ "$DIFF" = "0" ] || fail "the copy on the main server differs ($DIFF files)"
: > READY
rsync -a -e "$SSHO" READY deliver@$(cat "$HOME/.bibliotheque-server"):$INBOX/ || fail "could not drop the READY marker"
rm -f READY
../pipeline/wait_uploaded.sh $INBOX || fail "not uploaded; the video is kept here"
: > UPLOADED_EN_GEMINI; rm -f ${PREFIX}_GEMINI_YouTube.mp4
say "done: uploaded (private), local video removed"
