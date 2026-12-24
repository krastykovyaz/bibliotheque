#!/bin/bash
# From the Mac: episode thumbnails to the main server's incoming folders, the book to aak-llm, and chain_en.sh started there.
# The complete edition, fourteen videos, incoming folders a-common-story-full-ep<N> (the nine videos of the abridged edition are not touched).
# Does NOT create a YouTube playlist, does NOT publish anything: every part is uploaded PRIVATE. Run again any time; finished work on aak-llm is reused.
#   production/a-common-story/launch_en.sh
set -e
SLUG=a-common-story; PREFIX=A_Common_Story; INC=a-common-story-full-ep; NEP=14
HERE="$(cd "$(dirname "$0")" && pwd)"; ROOT="$HERE/../.."; cd "$HERE"
PY="$ROOT/production/pipeline/.venv/bin/python"; K=~/.ssh/id_ed25519_bibliotheque_server
ssh -n -o ConnectTimeout=25 -o BatchMode=yes aak-llm 'echo aak-llm is up' || { echo "aak-llm does not answer; try again later"; exit 1; }
[ -d video_assets ] || BOOK_DIR=$PWD $PY ../pipeline/make_video_assets.py
BOOK_DIR=$PWD $PY ../pipeline/make_episode_thumbs.py >/dev/null
# all the thumbnails in ONE connection (the main server resets connections that come too fast), tried a few times
ST=$(mktemp -d)
for i in $(seq 1 $NEP); do mkdir -p $ST/$INC$i && cp ${PREFIX}_EP${i}_thumbnail.png $ST/$INC$i/${PREFIX}_thumbnail.png; done
OK=0
for t in 1 2 3 4 5 6; do
  if COPYFILE_DISABLE=1 tar --no-xattrs -C $ST -cf - . | ssh -i $K -o IdentitiesOnly=yes -o ConnectTimeout=25 root@$(cat "$HOME/.bibliotheque-server") "tar -C /srv/bibliotheque-incoming --no-same-owner -xf - && chown -R deliver:deliver /srv/bibliotheque-incoming/$INC* && ls -d /srv/bibliotheque-incoming/$INC*/${PREFIX}_thumbnail.png | wc -l"; then OK=1; break; fi
  echo "the main server did not take the thumbnails (try $t), waiting 2 minutes"; sleep 120
done
rm -rf $ST
[ $OK = 1 ] || { echo "the thumbnails are not on the main server; nothing was started. Run this script again later."; exit 1; }
ssh -n aak-llm "mkdir -p ~/bibliotheque-production/pipeline ~/bibliotheque-production/$SLUG && cd ~/bibliotheque-production/$SLUG && ln -sfn ../models models"
scp -q ../pipeline/*.py ../pipeline/wait_uploaded.sh aak-llm:bibliotheque-production/pipeline/
if ssh -n aak-llm "cd ~/bibliotheque-production/$SLUG && [ -f chain_en.pid ] && kill -0 \$(cat chain_en.pid) 2>/dev/null"; then
  echo "the chain is already running on aak-llm (tail -f ~/bibliotheque-production/$SLUG/chain_en.log)"; exit 0
fi
scp -q book.json ${PREFIX}_voice_script.json voices_kokoro.json chain_en.sh aak-llm:bibliotheque-production/$SLUG/
rsync -a --delete video_assets aak-llm:bibliotheque-production/$SLUG/
ssh -n aak-llm "cd ~/bibliotheque-production/$SLUG && chmod +x chain_en.sh ../pipeline/wait_uploaded.sh && (nohup flock -x ~/bibliotheque-production/gemini_render.lock nice -n 10 ./chain_en.sh > chain_en.log 2>&1 & echo \$! > chain_en.pid) && sleep 3 && cat chain_en.log; echo 'started; follow it with: ssh aak-llm tail -f bibliotheque-production/$SLUG/chain_en.log'"
