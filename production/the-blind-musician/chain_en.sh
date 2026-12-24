#!/bin/bash
# Runs ON aak-llm for The Blind Musician (English, SIX videos): makes the audio (Kokoro), renders one video, cuts it into the
# episodes of book.json (pipeline/split_episodes.py) and sends every episode with its description to the main server's incoming
# folder the-blind-musician-ep<N>/ (the thumbnails are put there from the Mac by launch_en.sh).
# Each part is uploaded as PRIVATE as soon as it is ready, then its local video is deleted. Finished work is reused.
#   nohup flock -x ~/bibliotheque-production/gemini_render.lock nice -n 10 ./chain_en.sh > chain_en.log 2>&1 &
set -u
SLUG=the-blind-musician; PREFIX=The_Blind_Musician
cd ~/bibliotheque-production/$SLUG || exit 1
export BOOK_DIR=$PWD
say() { echo "[$(date +%H:%M:%S)] $*"; }
fail() { say "STOPPED: $*"; echo "$*" > CHAIN_FAILED; exit 1; }
rm -f CHAIN_FAILED
[ "$(ls UPLOADED_EP* 2>/dev/null | wc -l)" -ge 6 ] && { say "all parts are already uploaded"; exit 0; }
say "waiting for 12 GB of free disk if needed"
while [ "$(df --output=avail -BG ~ | tail -1 | tr -dc 0-9)" -lt 12 ]; do sleep 600; done
if ! { [ -s ${PREFIX}_audiobook.mp3 ] && [ -s ${PREFIX}_audiobook_timing.json ]; }; then
  say "making the audio (about 1.5 hours)"
  nice -n 10 ../venv/bin/python ../pipeline/make_audio_kokoro.py > run_audio.log 2>&1
  [ -s ${PREFIX}_audiobook.mp3 ] && grep -q "Done:" run_audio.log || fail "audio failed (run_audio.log)"
fi
say "audio ready: $(ffprobe -v error -show_entries format=duration -of csv=p=0 ${PREFIX}_audiobook.mp3) s"
if [ ! -s ${PREFIX}_YouTube.mp4 ]; then
  say "rendering the video"
  rm -rf scenes video_only.mp4
  nice -n 5 ../venv/bin/python ../pipeline/make_video.py --workers 8 > run_video.log 2>&1
  [ -s ${PREFIX}_YouTube.mp4 ] && grep -q "^Done:" run_video.log || fail "the video was not made (run_video.log)"
fi
V=$(ffprobe -v error -show_entries format=duration -of csv=p=0 ${PREFIX}_YouTube.mp4)
A=$(ffprobe -v error -show_entries format=duration -of csv=p=0 ${PREFIX}_audiobook.mp3)
python3 -c "import sys; sys.exit(0 if abs($V-$A) < 0.5 else 1)" || fail "video $V s and audio $A s differ"
say "video ok: $V s"
rm -rf scenes video_only.mp4
PKG_MODE=text ../venv/bin/python ../pipeline/make_package.py > run_package.log 2>&1 || fail "subtitles/description failed (run_package.log)"
../venv/bin/python ../pipeline/split_episodes.py > run_split.log 2>&1 || fail "split failed (run_split.log)"
cat run_split.log
KEY=~/.ssh/id_ed25519_bibliotheque_deliver
SSHO="ssh -i $KEY -o IdentitiesOnly=yes -o BatchMode=yes -o ConnectTimeout=20"
N=$(grep -c '^part ' run_split.log)
# One part at a time (the main server has a small disk): send it, drop READY (private upload), wait until the server has
# uploaded it, then delete the local video of that part. A failed upload stops the chain and keeps the files.
for i in $(seq 1 $N); do
  [ -e UPLOADED_EP$i ] && continue
  rm -rf stage_ep$i && mkdir -p stage_ep$i
  ln ${PREFIX}_EP$i.mp4 stage_ep$i/${PREFIX}_YouTube.mp4
  cp ${PREFIX}_EP${i}_youtube_description.txt stage_ep$i/${PREFIX}_youtube_description.txt
  say "sending part $i"
  for t in 1 2 3 4 5; do rsync -rt --partial -e "$SSHO" stage_ep$i/ deliver@$(cat "$HOME/.bibliotheque-server"):$SLUG-ep$i/ && break; sleep 30; done
  DIFF=$(rsync -rtc --dry-run -i -e "$SSHO" stage_ep$i/ deliver@$(cat "$HOME/.bibliotheque-server"):$SLUG-ep$i/ | grep -c '^[<>]')
  [ "$DIFF" = "0" ] || fail "the copy of part $i differs ($DIFF files); the parts are kept here"
  : > stage_ep$i/READY
  rsync -rt -e "$SSHO" stage_ep$i/READY deliver@$(cat "$HOME/.bibliotheque-server"):$SLUG-ep$i/ || fail "could not drop READY for part $i"
  ../pipeline/wait_uploaded.sh $SLUG-ep$i || fail "part $i was not uploaded; the video is kept here"
  : > UPLOADED_EP$i; rm -rf stage_ep$i ${PREFIX}_EP$i.mp4
  say "part $i uploaded (private), local video removed"
done
rm -f ${PREFIX}_YouTube.mp4
say "done: all parts uploaded"
