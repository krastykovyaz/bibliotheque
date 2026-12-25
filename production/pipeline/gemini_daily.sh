#!/bin/bash
# Daily Gemini (free tier) audio, runs ON aak-llm from cron. Reads gemini_queue.txt ("slug Prefix [lang]" per line, in order; lang is ru, the default,
# or en), makes <Prefix>_RU_audiobook.mp3 (ru) or <Prefix>_GEMINI_audiobook.mp3 (en: the English re-voicing, the published Kokoro files
# <Prefix>_audiobook.* are never touched) for each book that has none (chunk mode, about 55-60 requests a day over all models), and after a
# finished book starts its video chain in the background (ru: chain_ru.sh, uploads private; en: pipeline/chain_en_gemini.sh, uploads private; one render at
# a time). The English chain uploads too (files with the GEMINI infix).
# Finished videos are uploaded PRIVATE at once, without waiting for review (user, 2026-12-25): HOLD_UPLOAD=no on the chain calls below.
# Free quota resets at midnight Pacific = 09:00 CET: the cron lines run at 09:10 and 12:10 CET (see `crontab -l`, they are marked
# "bibliotheque gemini daily"). A book whose voices_gemini.json, Russian script or video_assets_ru is not there yet is skipped for the day.
# Exit code 3 of the audio script (daily quota used up) stops the whole run; finished chunks are kept and the next run goes on.
#
# TO REMOVE THE SCHEDULE: run `crontab -e` and delete the two lines marked "bibliotheque gemini daily" (or: crontab -l | grep -v 'bibliotheque gemini daily' | crontab -).
# To stop a run in progress: kill the PID in gemini_daily.lock (do not kill other jobs). To skip a book: delete its line from gemini_queue.txt.
# Log: gemini_daily.log (timestamps, book names, counts; never the key or any text).
export PATH=/usr/local/bin:/usr/bin:/bin:$PATH
ROOT=$HOME/bibliotheque-production
LOG=$ROOT/gemini_daily.log
LOCK=$ROOT/gemini_daily.lock
log() { echo "[$(date '+%F %H:%M:%S %Z')] $*" >> "$LOG"; }
if [ -f "$LOCK" ] && kill -0 "$(cat "$LOCK" 2>/dev/null)" 2>/dev/null; then log "another run is active (pid $(cat "$LOCK")): leaving"; exit 0; fi
echo $$ > "$LOCK"
trap 'rm -f "$LOCK"' EXIT
log "run start (pid $$)"
# Models are tried in a cycle: when one has used up its daily quota (exit code 3) the next one goes on with the same book, then the next book.
# The user accepted that a model may change a word here and there; the Russian text files stay the original.
MODELS="gemini-3.8-flash-tts gemini-3.1-flash-tts-preview gemini-2.5-flash-preview-tts"

is_series() { python3 -c "import json,sys; sys.exit(0 if len(json.load(open(sys.argv[1]+'/book.json')).get('episodes') or [])>1 else 1)" "$1" 2>/dev/null; }

start_chain() {   # slug Prefix [lang]: video + package in the background, one render at a time, no delivery
  local slug=$1 P=$2 L=${3:-ru} d=$ROOT/$1
  if is_series "$d"; then   # a long book: several videos, one chain for both languages
    local done_=UPLOADED_RU fail_=CHAIN_RU_FAILED started=CHAIN_RU_STARTED log_=chain_ru.log
    [ "$L" = en ] && { done_=UPLOADED_EN_GEMINI; fail_=CHAIN_EN_GEMINI_FAILED; started=CHAIN_EN_GEMINI_STARTED; log_=chain_en_gemini.log; }
    [ -e "$d/$done_" ] && return
    [ -e "$d/$fail_" ] && { log "$slug ($L): the video chain failed earlier ($fail_), not restarting"; return; }
    [ -e "$d/$started" ] && return
    : > "$d/$started"
    ( cd "$d" && HOLD_UPLOAD=no WORKERS=2 setsid nohup flock -x "$ROOT/gemini_render.lock" nice -n 10 ../pipeline/chain_series.sh "$slug" "$P" "$L" > "$log_" 2>&1 < /dev/null & )
    log "$slug ($L): series chain started in the background (waits for the render lock)"
    return
  fi
  if [ "$L" = en ]; then
    [ -e "$d/UPLOADED_EN_GEMINI" ] && return
    [ -s "$d/${P}_GEMINI_YouTube.mp4" ] && return
    [ -e "$d/CHAIN_EN_GEMINI_FAILED" ] && { log "$slug (en): the video chain failed earlier (CHAIN_EN_GEMINI_FAILED), not restarting"; return; }
    [ -e "$d/CHAIN_EN_GEMINI_STARTED" ] && return
    : > "$d/CHAIN_EN_GEMINI_STARTED"
    ( cd "$d" && HOLD_UPLOAD=no WORKERS=2 setsid nohup flock -x "$ROOT/gemini_render.lock" nice -n 10 ../pipeline/chain_en_gemini.sh "$slug" "$P" > chain_en_gemini.log 2>&1 < /dev/null & )
    log "$slug (en): video chain started in the background (waits for the render lock)"
    return
  fi
  [ -e "$d/UPLOADED_RU" ] && return
  [ -s "$d/${P}_RU_YouTube.mp4" ] && return
  [ -e "$d/CHAIN_RU_STARTED" ] && [ ! -e "$d/CHAIN_RU_FAILED" ] && return
  [ -e "$d/CHAIN_RU_FAILED" ] && { log "$slug: the video chain failed earlier (CHAIN_RU_FAILED), not restarting"; return; }
  : > "$d/CHAIN_RU_STARTED"
  ( cd "$d" && HOLD_UPLOAD=no WORKERS=2 setsid nohup flock -x "$ROOT/gemini_render.lock" nice -n 10 ../pipeline/chain_ru_gemini.sh "$slug" "$P" > chain_ru.log 2>&1 < /dev/null & )
  log "$slug: video chain started in the background (waits for the render lock)"
}

while read -r slug P L; do
  [ -z "$slug" ] && continue
  case "$slug" in \#*) continue;; esac
  L=${L:-ru}
  if [ "$L" = en ]; then   # English re-voicing: its own script, voices, output names and segments folder (never the Kokoro ones)
    SCRIPT="${P}_voice_script.json"; VOICES=voices_gemini_en.json; NAME="${P}_GEMINI_audiobook"; SEG=segments_gemini_en; ALOG=run_audio_en_gemini_daily.log
    CHAINF=../pipeline/chain_en_gemini.sh; ASSETS=video_assets; TAGL="$slug (en)"
  else
    SCRIPT="${P}_voice_script_ru.json"; VOICES=voices_gemini.json; NAME="${P}_RU_audiobook"; SEG=segments_gemini_ru; ALOG=run_audio_ru_daily.log
    CHAINF=chain_ru.sh; ASSETS=video_assets_ru; TAGL="$slug"
  fi
  export BOOK_LANG=$L
  d=$ROOT/$slug
  [ -d "$d" ] || { log "$TAGL: folder missing, skipped"; continue; }
  cd "$d" || continue
  if [ -s "$NAME.mp3" ] && [ -s "${NAME}_timing.json" ]; then start_chain "$slug" "$P" "$L"; continue; fi
  miss=""
  if is_series "$d"; then CHAINF=../pipeline/chain_series.sh; TH=""; [ "$L" = ru ] && TH=_RU; [ -s "${P}${TH}_EP1_thumbnail.png" ] || miss=" ${P}${TH}_EP1_thumbnail.png"; fi
  for f in "$VOICES" "$SCRIPT" "$CHAINF"; do [ -s "$f" ] || miss="$miss $f"; done
  [ -d "$ASSETS" ] || miss="$miss $ASSETS"
  [ -n "$miss" ] && { log "$TAGL: not ready (missing:$miss), skipped for today"; continue; }
  if ! ../venv/bin/python - "$SCRIPT" "$VOICES" <<'PY'
import json, sys
v = json.load(open(sys.argv[2], encoding="utf-8"))
def ok(s): return bool(v.get(s, {}).get("voice") or v.get(v.get(s, {}).get("as"), {}).get("voice"))   # {"as": "OTHER"} borrows OTHER's voice
need = {r["speaker"] for r in json.load(open(sys.argv[1], encoding="utf-8")) if r["text"].strip()}
sys.exit(0 if all(ok(s) for s in need) else 1)
PY
  then log "$TAGL: $VOICES does not cover every speaker yet, skipped for today"; continue; fi
  rc=3
  for M in $MODELS; do
    log "$TAGL: audio (chunk mode) with $M"
    GEMINI_TTS_MODEL=$M BOOK_DIR=$PWD nice -n 10 ../venv/bin/python ../pipeline/make_audio_gemini.py --chunk --script "$SCRIPT" \
      --voices "$VOICES" --name "$NAME" --seg-dir "$SEG" > "$ALOG" 2>&1 < /dev/null
    rc=$?
    log "$TAGL: $M exit code $rc ($(grep -c '^  chunk ' "$ALOG") chunks reported this run)"
    [ $rc -eq 3 ] && { log "$TAGL: $M quota used up, next model"; continue; }
    # one model may refuse a passage (no audio, e.g. its safety filter on a classic) that another model reads
    [ $rc -ne 0 ] && grep -q "no audio in the answer" "$ALOG" && { log "$TAGL: $M gave no audio for a passage, next model"; continue; }
    break
  done
  if [ $rc -eq 3 ]; then log "all models' quotas used up: stopping for today"; break; fi
  if [ $rc -eq 0 ] && [ -s "$NAME.mp3" ]; then log "$TAGL: audio finished"; start_chain "$slug" "$P" "$L"; else log "$TAGL: audio not finished (see $slug/$ALOG)"; fi
done < "$ROOT/pipeline/gemini_queue.txt"
log "run end"
