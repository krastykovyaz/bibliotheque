#!/bin/bash
# Runs ON aak-llm for The Tale of the Priest and His Workman Balda (English, ONE video of about 10 minutes): (started under the render lock, so it waits for the other renders)
# then makes the English audio (Kokoro), renders the video, makes the subtitles and description, and sends mp4 + description + subtitles + thumbnail
# to the main server's incoming folder the-tale-of-the-priest-and-his-workman-balda/. It does NOT drop READY: nothing is uploaded to YouTube until the user says so
# (then `touch READY` in that incoming folder on the main server).
#   nohup flock -x ~/bibliotheque-production/gemini_render.lock nice -n 10 ./chain_en.sh > chain_en.log 2>&1 &   (takes the render lock like the Gemini chains)
set -u
SLUG=the-tale-of-the-priest-and-his-workman-balda; PREFIX=Priest_and_Balda
cd ~/bibliotheque-production/$SLUG || exit 1
export BOOK_DIR=$PWD
say() { echo "[$(date +%H:%M:%S)] $*"; }
fail() { say "STOPPED: $*"; echo "$*" > CHAIN_FAILED; exit 1; }
rm -f CHAIN_FAILED
say "waiting for 4 GB of free disk if needed"
while [ "$(df --output=avail -BG ~ | tail -1 | tr -dc 0-9)" -lt 4 ]; do sleep 600; done
say "starting"
if ! { [ -s ${PREFIX}_audiobook.mp3 ] && [ -s ${PREFIX}_audiobook_timing.json ]; }; then
  nice -n 10 ../venv/bin/python ../pipeline/make_audio_kokoro.py > run_audio.log 2>&1
  [ -s ${PREFIX}_audiobook.mp3 ] && grep -q "Done:" run_audio.log || fail "audio failed (run_audio.log)"
fi
say "audio ready: $(ffprobe -v error -show_entries format=duration -of csv=p=0 ${PREFIX}_audiobook.mp3) s"
if [ ! -s ${PREFIX}_YouTube.mp4 ]; then
  rm -rf scenes video_only.mp4
  nice -n 5 ../venv/bin/python ../pipeline/make_video.py --workers 8 > run_video.log 2>&1
  [ -s ${PREFIX}_YouTube.mp4 ] || fail "the video was not made (run_video.log)"
fi
V=$(ffprobe -v error -show_entries format=duration -of csv=p=0 ${PREFIX}_YouTube.mp4)
A=$(ffprobe -v error -show_entries format=duration -of csv=p=0 ${PREFIX}_audiobook.mp3)
python3 -c "import sys; sys.exit(0 if abs($V-$A) < 0.5 else 1)" || fail "video $V s and audio $A s differ"
say "video ok: $V s"
PKG_MODE=text ../venv/bin/python ../pipeline/make_package.py > run_package.log 2>&1 || fail "subtitles/description failed (run_package.log)"
rm -rf scenes video_only.mp4
KEY=~/.ssh/id_ed25519_bibliotheque_deliver
SSHO="ssh -i $KEY -o IdentitiesOnly=yes -o BatchMode=yes -o ConnectTimeout=20"
FILES="${PREFIX}_YouTube.mp4 ${PREFIX}_youtube_description.txt ${PREFIX}.srt ${PREFIX}_thumbnail.png"
say "sending to the main server (no READY)"
for t in 1 2 3 4 5; do rsync -a --partial -e "$SSHO" $FILES deliver@$(cat "$HOME/.bibliotheque-server"):$SLUG/ && break; sleep 30; done
DIFF=$(rsync -ac --dry-run -i -e "$SSHO" $FILES deliver@$(cat "$HOME/.bibliotheque-server"):$SLUG/ | grep -c '^[<>]')
[ "$DIFF" = "0" ] || fail "the copy on the main server differs ($DIFF files)"
say "done: delivered and verified in the incoming folder WITHOUT READY; nothing uploaded"
