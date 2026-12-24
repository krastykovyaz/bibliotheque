#!/bin/bash
# Runs ON aak-llm after READY was dropped: waits until the main server has uploaded the video (it then empties the incoming folder).
#   wait_uploaded.sh <incoming-name>     exit 0 uploaded, 1 the upload failed or did not happen within 2 hours (keep the local files)
SSHO="ssh -i $HOME/.ssh/id_ed25519_bibliotheque_deliver -o IdentitiesOnly=yes -o BatchMode=yes -o ConnectTimeout=20"
for i in $(seq 1 240); do
  sleep 30
  L=$(rsync --list-only -e "$SSHO" deliver@$(cat "$HOME/.bibliotheque-server"):$1/ 2>/dev/null) || continue
  echo "$L" | grep -q ' UPLOAD_FAILED$' && exit 1
  echo "$L" | grep -qE '(_YouTube\.mp4| READY)$' || exit 0
done
exit 1
