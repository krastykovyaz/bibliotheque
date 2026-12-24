#!/bin/bash
# Runs ON aak-llm for The Stories of Ushinsky (English, ONE video of about 35 minutes): WAITS until no other book's chain, audio or video job is running,
# then makes the English audio (Kokoro), renders the video, makes the subtitles and description, and sends mp4 + description + subtitles + thumbnail
# to the main server's incoming folder ushinsky-stories/. It does NOT drop READY: nothing is uploaded to YouTube until the user says so
# (then `touch READY` in that incoming folder on the main server).
#   nohup ./chain_en.sh > chain_en.log 2>&1 &
set -u
SLUG=ushinsky-stories; PREFIX=Ushinsky_Stories
cd ~/bibliotheque-production/$SLUG || exit 1
export BOOK_DIR=$PWD
say() { echo "[$(date +%H:%M:%S)] $*"; }
fail() { say "STOPPED: $*"; echo "$*" > CHAIN_FAILED; exit 1; }
rm -f CHAIN_FAILED
say "waiting for the other books' chains and jobs to finish"
while pgrep -f '^(/bin/)?bash (\./|\.\./pipeline/)?chain_(split_on_server|on_server|ru)\.sh|^flock .*chain_ru\.sh|python[0-9.]* .*(make_audio_kokoro|make_video)\.py'  > /dev/null; do sleep 120; done
say "no other job is running; waiting for 14 GB of free disk if needed"
while [ "$(df --output=avail -BG ~ | tail -1 | tr -dc 0-9)" -lt 14 ]; do sleep 600; done   # a 35-minute video needs about 10 GB (the disk was nearly full on 2026-12-04)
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
