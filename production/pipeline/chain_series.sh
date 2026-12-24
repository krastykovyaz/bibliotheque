#!/bin/bash
# Gemini voice, a LONG book in several videos (book.json "episodes"). Runs ON aak-llm, started by gemini_daily.sh after the audio is finished,
# inside "flock gemini_render.lock" (one render at a time):
#   cd ~/bibliotheque-production/<slug> && ../pipeline/chain_series.sh <slug> <Prefix> <en|ru>
# Renders one video, cuts it at part boundaries (split_episodes.py), then sends the parts ONE AT A TIME to the main server (small disk):
# each is uploaded PRIVATE and its local file deleted before the next. Incoming names: <slug>-gemini-ep<n> (en), <slug>-ru-ep<n> (ru).
# The thumbnails <Prefix>[_RU]_EP<n>_thumbnail.png are made on the Mac beforehand (make_episode_thumbs.py). Finished work is reused.
set -u
SLUG=$1; PREFIX=$2; L=$3; WORKERS=${WORKERS:-4}
cd ~/bibliotheque-production/$SLUG || exit 1
export BOOK_DIR=$PWD BOOK_LANG=$L
if [ "$L" = en ]; then export BOOK_TAG=_GEMINI; TAG=_GEMINI; TH=""; INBASE=$SLUG-gemini; DONE=UPLOADED_EN_GEMINI; FAILF=CHAIN_EN_GEMINI_FAILED
else TAG=_RU; TH=_RU; INBASE=$SLUG-ru; DONE=UPLOADED_RU; FAILF=CHAIN_RU_FAILED; fi
say() { echo "[$(date +%H:%M:%S)] $*"; }
fail() { say "STOPPED: $*"; echo "$*" > $FAILF; exit 1; }
rm -f $FAILF
[ -e $DONE ] && { say "already uploaded"; exit 0; }
N=$(python3 -c "import json; print(len(json.load(open('book.json'))['episodes']))")
[ "$N" -ge 2 ] || fail "book.json has no episodes"
for i in $(seq 1 $N); do [ -e UPLOADED_EP$i$TAG ] || [ -s ${PREFIX}${TH}_EP${i}_thumbnail.png ] || fail "thumbnail ${PREFIX}${TH}_EP${i}_thumbnail.png is missing"; done
say "waiting for the audio"
while ( for p in $(pgrep -f make_audio_gemini); do [ "$(readlink /proc/$p/cwd)" = "$PWD" ] && exit 0; done; exit 1 ); do sleep 30; done
A_=${PREFIX}${TAG}_audiobook
[ -s $A_.mp3 ] && [ -s ${A_}_timing.json ] || fail "the audio is missing"
say "audio ready: $(ffprobe -v error -show_entries format=duration -of csv=p=0 $A_.mp3) s"
ASSETS=video_assets; [ "$L" = ru ] && ASSETS=video_assets_ru
[ -d $ASSETS ] || fail "$ASSETS is missing"
# music: the voice-only audio is kept as _voice; every video gets its own intro (with the info card) and ending (with the QR card)
if [ ! -s ${A_}_voice.mp3 ]; then cp $A_.mp3 ${A_}_voice.mp3; cp ${A_}_timing.json ${A_}_voice_timing.json; fi
if ! grep -q '"music": true' ${A_}_timing.json; then
  rm -f ${PREFIX}${TAG}_YouTube.mp4
  ../venv/bin/python ../pipeline/add_music.py --src ${A_}_voice.mp3 --timing ${A_}_voice_timing.json --out $A_.mp3 --out-timing ${A_}_timing.json || fail "adding the music failed"
fi
V=${PREFIX}${TAG}_YouTube.mp4
if [ ! -s $V ]; then
  while [ "$(df --output=avail -BG ~ | tail -1 | tr -dc 0-9)" -lt 12 ]; do say "waiting for 12 GB of free disk"; sleep 600; done
  say "rendering the video"
  rm -rf scenes video_only.mp4
  nice -n 5 ../venv/bin/python ../pipeline/make_video.py --workers $WORKERS > run_video${TAG}.log 2>&1
  [ -s $V ] && grep -q "^Done:" run_video${TAG}.log || fail "the video was not made (run_video${TAG}.log)"
  rm -rf scenes video_only.mp4
fi
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $V)
A=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $A_.mp3)
python3 -c "import sys; sys.exit(0 if abs($D-$A) < 0.5 else 1)" || fail "video $D s and audio $A s differ"
say "video ok: $D s"
PKG_MODE=text ../venv/bin/python ../pipeline/make_package.py > run_package${TAG}.log 2>&1 || fail "subtitles failed (run_package${TAG}.log)"
../venv/bin/python ../pipeline/split_episodes.py > run_split${TAG}.log 2>&1 || fail "split failed (run_split${TAG}.log)"
cat run_split${TAG}.log
[ "${SPLIT_ONLY:-}" = yes ] && { say "SPLIT_ONLY: stopping before delivery"; exit 0; }
# HOLD (default): the parts wait for review; upload later with HOLD_UPLOAD=no
if [ "${HOLD_UPLOAD:-yes}" = yes ]; then : > AWAITING_REVIEW$TAG; say "HOLD: $N parts ready for review, not uploaded"; exit 0; fi
rm -f AWAITING_REVIEW$TAG
SSHO="ssh -i $HOME/.ssh/id_ed25519_bibliotheque_deliver -o IdentitiesOnly=yes -o BatchMode=yes -o ConnectTimeout=20"
for i in $(seq 1 $N); do
  if [ -e UPLOADED_EP$i$TAG ]; then rm -f ${PREFIX}${TAG}_EP$i.mp4; continue; fi
  S=stage_ep$i$TAG; rm -rf $S && mkdir -p $S
  ln ${PREFIX}${TAG}_EP$i.mp4 $S/${PREFIX}_YouTube.mp4
  cp ${PREFIX}${TAG}_EP${i}_youtube_description.txt $S/${PREFIX}_youtube_description.txt
  cp ${PREFIX}${TH}_EP${i}_thumbnail.png $S/${PREFIX}_thumbnail.png
  say "sending part $i of $N"
  for t in 1 2 3 4 5; do rsync -rt --partial -e "$SSHO" $S/ deliver@$(cat "$HOME/.bibliotheque-server"):$INBASE-ep$i/ && break; sleep 30; done
  DIFF=$(rsync -rtc --dry-run -i -e "$SSHO" $S/ deliver@$(cat "$HOME/.bibliotheque-server"):$INBASE-ep$i/ | grep -c '^[<>]')
  [ "$DIFF" = "0" ] || fail "the copy of part $i differs ($DIFF files); the parts are kept here"
  : > $S/READY
  rsync -rt -e "$SSHO" $S/READY deliver@$(cat "$HOME/.bibliotheque-server"):$INBASE-ep$i/ || fail "could not drop READY for part $i"
  ../pipeline/wait_uploaded.sh $INBASE-ep$i || fail "part $i was not uploaded; the video is kept here"
  : > UPLOADED_EP$i$TAG; rm -rf $S ${PREFIX}${TAG}_EP$i.mp4
  say "part $i uploaded (private), local video removed"
done
: > $DONE; rm -f $V
say "done: all $N parts uploaded"
