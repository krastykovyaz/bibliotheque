#!/bin/bash
# Runs ON aak-llm for A Common Story, the COMPLETE edition (English, FOURTEEN videos): makes the audio (Kokoro), renders one video,
# cuts it into the episodes of book.json (pipeline/split_episodes.py) and sends every episode with its description to the main
# server's incoming folder a-common-story-full-ep<N>/ (the thumbnails are put there from the Mac by launch_en.sh). The folder names
# are new on purpose: the result files of the nine videos of the first, abridged edition (a-common-story-ep1..9) stay as they are.
# Each part is uploaded as PRIVATE as soon as it is ready, then its local video is deleted. Finished work is reused.
#   nohup flock -x ~/bibliotheque-production/gemini_render.lock nice -n 10 ./chain_en.sh > chain_en.log 2>&1 &
set -u
SLUG=a-common-story; PREFIX=A_Common_Story; INC=a-common-story-full-ep; NEP=14
cd ~/bibliotheque-production/$SLUG || exit 1
export BOOK_DIR=$PWD
say() { echo "[$(date +%H:%M:%S)] $*"; }
fail() { say "STOPPED: $*"; echo "$*" > CHAIN_FAILED; exit 1; }
rm -f CHAIN_FAILED
[ "$(ls UPLOADED_EP* 2>/dev/null | wc -l)" -ge $NEP ] && { say "all parts are already uploaded"; exit 0; }
say "waiting for 30 GB of free disk if needed"
while [ "$(df --output=avail -BG ~ | tail -1 | tr -dc 0-9)" -lt 30 ]; do sleep 600; done
# make_audio_kokoro.py reuses segments/<row id>_<speaker>.wav. A segment is kept only if its row (id, speaker, text, voice, speed)
# is the same as when it was made (segments_script.json); everything else is removed, so no sound of an older text is reused.
python3 - <<'PY' || fail "could not check the old segments"
import json, os, glob
P = "A_Common_Story"
rows = json.load(open(P + "_voice_script.json", encoding="utf-8")); V = json.load(open("voices_kokoro.json"))
now = {str(r["id"]): [r["speaker"], r["text"].strip(), V[r["speaker"]]["voice"], V[r["speaker"]]["speed"], V[r["speaker"]]["lang"]] for r in rows}
old = json.load(open("segments_script.json", encoding="utf-8")) if os.path.exists("segments_script.json") else {}
kept = gone = 0
for f in glob.glob("segments/*.wav"):
    i = str(int(os.path.basename(f).split("_")[0])); spk = os.path.basename(f)[:-4].split("_", 1)[1]
    if i in now and old.get(i) == now[i] and spk == now[i][0]: kept += 1
    else: os.remove(f); gone += 1
json.dump({i: v for i, v in now.items()}, open("segments_script.json.new", "w", encoding="utf-8"), ensure_ascii=False)
# the new list is trusted only for rows whose segment was kept or does not exist yet
os.replace("segments_script.json.new", "segments_script.json")
print(f"segments: {kept} kept, {gone} stale removed, {len(now)} rows in the script")
if gone or old != now: [os.remove(x) for x in (P + "_audiobook.mp3", P + "_audiobook_timing.json", P + "_YouTube.mp4") if os.path.exists(x)]
PY
if ! { [ -s ${PREFIX}_audiobook.mp3 ] && [ -s ${PREFIX}_audiobook_timing.json ]; }; then
  say "making the audio (several hours)"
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
KEY=~/.ssh/id_ed25519_bibliotheque_deliver
SSHO="ssh -i $KEY -o IdentitiesOnly=yes -o BatchMode=yes -o ConnectTimeout=20"
# One part at a time (little disk here and on the main server): cut it out of the whole video, send it, drop READY (private upload),
# wait until the server has uploaded it, then delete the local video of that part. A failed upload stops the chain and keeps the files;
# starting the chain again goes on from the first part that is not uploaded.
../venv/bin/python ../pipeline/split_episodes.py > run_split.log 2>&1 || fail "split failed (run_split.log)"
cat run_split.log
N=$(grep -c '^part ' run_split.log)
[ "$N" = "$NEP" ] || fail "the split made $N parts, $NEP expected"
for i in $(seq 1 $N); do
  [ -e UPLOADED_EP$i ] && { rm -f ${PREFIX}_EP$i.mp4; continue; }
  rm -rf stage_ep$i && mkdir -p stage_ep$i
  ln ${PREFIX}_EP$i.mp4 stage_ep$i/${PREFIX}_YouTube.mp4
  cp ${PREFIX}_EP${i}_youtube_description.txt stage_ep$i/${PREFIX}_youtube_description.txt
  say "sending part $i"
  for t in 1 2 3 4 5; do rsync -rt --partial -e "$SSHO" stage_ep$i/ deliver@$(cat "$HOME/.bibliotheque-server"):$INC$i/ && break; sleep 30; done
  DIFF=$(rsync -rtc --dry-run -i -e "$SSHO" stage_ep$i/ deliver@$(cat "$HOME/.bibliotheque-server"):$INC$i/ | grep -c '^[<>]')
  [ "$DIFF" = "0" ] || fail "the copy of part $i differs ($DIFF files); the parts are kept here"
  : > stage_ep$i/READY
  rsync -rt -e "$SSHO" stage_ep$i/READY deliver@$(cat "$HOME/.bibliotheque-server"):$INC$i/ || fail "could not drop READY for part $i"
  ../pipeline/wait_uploaded.sh $INC$i || fail "part $i was not uploaded; the video is kept here"
  : > UPLOADED_EP$i; rm -rf stage_ep$i ${PREFIX}_EP$i.mp4
  say "part $i uploaded (private), local video removed"
done
rm -f ${PREFIX}_YouTube.mp4
say "done: all parts uploaded"
