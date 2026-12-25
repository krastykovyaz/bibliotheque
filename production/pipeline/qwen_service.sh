#!/bin/bash
# Qwen voicing service, runs ON aak-llm (CPU, no daily quota). It works through pipeline/qwen_queue.txt, one book at a time:
#   "<slug> <Prefix> <ru|en>" per line, in order. For each line: audio, then (when the book has its picture assets) a video.
# Results: ~/bibliotheque-production/qwen_out/<slug>-<lang>/  (book.wav, <Prefix>_<lang>_QWEN.mp4).
# Nothing is uploaded or published, the book folders are only read, and no production file name is used.
# Started by cron (every 10 minutes and after a reboot) under flock, so only one copy runs; it leaves when the queue is done.
# Add a book: add a line to the queue. Do it again: delete its folder in qwen_out. After an error: delete the FAILED file there.
# Log: ~/bibliotheque-production/qwen_service.log. Stop: kill the PID in qwen_service.pid.
export PATH=/usr/local/bin:/usr/bin:/bin:$PATH
ROOT=$HOME/bibliotheque-production
QWEN_HOME=${QWEN_HOME:-$HOME/tts-trial}
export QWEN_HOME
OUT=$ROOT/qwen_out
log() { echo "[$(date '+%F %H:%M:%S %Z')] $*" >> "$ROOT/qwen_service.log"; }
echo $$ > "$ROOT/qwen_service.pid"
mkdir -p "$OUT"

render() {   # slug Prefix lang dir: a video from the finished audio, in a copy of the book folder
  local slug=$1 P=$2 L=$3 D=$4 W=$4/work assets=video_assets
  [ "$L" = ru ] && assets=video_assets_ru
  [ -d "$ROOT/$slug/$assets" ] || { log "$slug ($L): no $assets, audio only"; return 0; }
  rm -rf "$W"; mkdir -p "$W"
  rsync -a --exclude='segments*' --exclude=models --exclude=raw --exclude='*.mp3' --exclude='*.wav' --exclude='*.mp4' --exclude=scenes "$ROOT/$slug/" "$W/" || return 1
  (
    cd "$W" || exit 1
    export BOOK_DIR=$W BOOK_LANG=$L
    ffmpeg -loglevel error -y -i "$D/book.wav" -b:a 192k qwen_voice.mp3 || exit 1
    "$ROOT/venv/bin/python" "$ROOT/pipeline/add_music.py" --src qwen_voice.mp3 --timing "$D/qwen_voice_timing.json" --out qwen.mp3 --out-timing qwen_timing.json > "$D/music.log" 2>&1 || exit 1
    flock -x "$ROOT/gemini_render.lock" nice -n 10 "$ROOT/venv/bin/python" "$ROOT/pipeline/make_video.py" --workers 2 --audio qwen.mp3 --timing qwen_timing.json --out "$D/${P}_${L}_QWEN.mp4" > "$D/video.log" 2>&1
  )
  local rc=$?
  rm -rf "$W"
  [ $rc -eq 0 ] && [ -s "$D/${P}_${L}_QWEN.mp4" ]
}

while :; do
  next=""
  while read -r slug P L; do
    case "$slug" in ''|\#*) continue;; esac
    D=$OUT/$slug-${L:-ru}
    [ -e "$D/FAILED" ] || [ -e "$D/DONE" ] && continue
    next="$slug $P ${L:-ru}"; break
  done < "$ROOT/pipeline/qwen_queue.txt"
  [ -z "$next" ] && break
  read -r slug P L <<< "$next"
  # one voicing job at a time: the first trial scripts in QWEN_HOME go first
  while pgrep -f "[b]ook_qwen.py|[q]ueue_balda.sh" > /dev/null; do sleep 120; done
  if [ "$(df --output=avail -BG "$HOME" | tail -1 | tr -dc 0-9)" -lt 6 ]; then log "less than 6 GB free: stopping"; break; fi
  D=$OUT/$slug-$L
  mkdir -p "$D"
  S=$ROOT/$slug/${P}_voice_script.json
  [ "$L" = ru ] && S=$ROOT/$slug/${P}_voice_script_ru.json
  [ -s "$S" ] || { log "$slug ($L): no voice script"; : > "$D/FAILED"; continue; }
  if [ ! -s "$D/book.wav" ] || [ ! -s "$D/qwen_voice_timing.json" ]; then
    log "$slug ($L): audio started"
    nice -n 10 "$QWEN_HOME/venv/bin/python" "$ROOT/pipeline/qwen_audio.py" "$S" "$D" "$L" > "$D/audio.log" 2>&1 < /dev/null \
      || { log "$slug ($L): audio failed (see audio.log)"; : > "$D/FAILED"; continue; }
    log "$slug ($L): audio finished"
  fi
  if render "$slug" "$P" "$L" "$D"; then : > "$D/DONE"; log "$slug ($L): done"; else : > "$D/FAILED"; log "$slug ($L): video failed (see music.log, video.log)"; fi
done
rm -f "$ROOT/qwen_service.pid"
