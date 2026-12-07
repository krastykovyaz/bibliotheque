#!/bin/bash
# Runs ON aak-llm for The Blind Musician (English, SIX videos): makes the audio (Kokoro), renders one video, cuts it into the
# episodes of book.json (pipeline/split_episodes.py) and sends every episode with its description to the main server's incoming
# folder the-blind-musician-ep<N>/ (the thumbnails are put there from the Mac by launch_en.sh).
# It NEVER drops READY: nothing is uploaded to YouTube until the user says so. Finished work is reused, so it can be run again.
#   nohup flock -x ~/bibliotheque-production/gemini_render.lock nice -n 10 ./chain_en.sh > chain_en.log 2>&1 &
set -u
SLUG=the-blind-musician; PREFIX=The_Blind_Musician
cd ~/bibliotheque-production/$SLUG || exit 1
export BOOK_DIR=$PWD
say() { echo "[$(date +%H:%M:%S)] $*"; }
fail() { say "STOPPED: $*"; echo "$*" > CHAIN_FAILED; exit 1; }
rm -f CHAIN_FAILED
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
# The main server has a small disk and runs the site: send only as many parts as fit in BUDGET_MB (set by launch_en.sh from the
# free space there). The other parts stay here; make room and run launch_en.sh again.
BUDGET_MB=${BUDGET_MB:-0}; USED=0; LEFT=""
for i in $(seq 1 $N); do
  SIZE=$(du -m ${PREFIX}_EP$i.mp4 | cut -f1)
  if [ $((USED + SIZE)) -gt $BUDGET_MB ]; then say "part $i ($SIZE MB) does not fit in the main server budget: kept here"; LEFT="$LEFT $i"; continue; fi
  USED=$((USED + SIZE))
  rm -rf stage_ep$i && mkdir -p stage_ep$i
  ln ${PREFIX}_EP$i.mp4 stage_ep$i/${PREFIX}_YouTube.mp4
  cp ${PREFIX}_EP${i}_youtube_description.txt stage_ep$i/${PREFIX}_youtube_description.txt
  say "sending part $i (no READY)"
  for t in 1 2 3 4 5; do rsync -rt --partial -e "$SSHO" stage_ep$i/ deliver@31.207.7.3:$SLUG-ep$i/ && break; sleep 30; done
  DIFF=$(rsync -rtc --dry-run -i -e "$SSHO" stage_ep$i/ deliver@31.207.7.3:$SLUG-ep$i/ | grep -c '^[<>]')
  [ "$DIFF" = "0" ] || fail "the copy of part $i differs or did not fit ($DIFF files); the parts are kept here"
  rm -rf stage_ep$i
done
say "done: parts delivered and verified WITHOUT READY, nothing uploaded; not sent (no room):${LEFT:- none}"
