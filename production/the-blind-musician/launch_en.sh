#!/bin/bash
# From the Mac: episode thumbnails to the main server's incoming folders, the book to aak-llm, and chain_en.sh started there.
# Does NOT create a YouTube playlist, does NOT drop READY. Run again any time; finished work on aak-llm is reused.
#   production/the-blind-musician/launch_en.sh
set -e
SLUG=the-blind-musician; PREFIX=The_Blind_Musician
HERE="$(cd "$(dirname "$0")" && pwd)"; ROOT="$HERE/../.."; cd "$HERE"
PY="$ROOT/production/pipeline/.venv/bin/python"; K=~/.ssh/id_ed25519_bibliotheque_server
ssh -n -o ConnectTimeout=25 -o BatchMode=yes aak-llm 'echo aak-llm is up' || { echo "aak-llm does not answer; try again later"; exit 1; }
[ -d video_assets ] || BOOK_DIR=$PWD $PY ../pipeline/make_video_assets.py
BOOK_DIR=$PWD $PY ../pipeline/make_episode_thumbs.py >/dev/null
for i in 1 2 3 4 5 6; do
  ssh -n -i $K -o IdentitiesOnly=yes root@$(cat "$HOME/.bibliotheque-server") "mkdir -p /srv/bibliotheque-incoming/$SLUG-ep$i && chown deliver:deliver /srv/bibliotheque-incoming/$SLUG-ep$i"
  scp -q -i $K -o IdentitiesOnly=yes ${PREFIX}_EP${i}_thumbnail.png root@$(cat "$HOME/.bibliotheque-server"):/srv/bibliotheque-incoming/$SLUG-ep$i/${PREFIX}_thumbnail.png
  ssh -n -i $K -o IdentitiesOnly=yes root@$(cat "$HOME/.bibliotheque-server") "chown -R deliver:deliver /srv/bibliotheque-incoming/$SLUG-ep$i"
done
# free space on the main server, keeping 700 MB for the site
BUDGET_MB=$(ssh -n -i $K -o IdentitiesOnly=yes root@$(cat "$HOME/.bibliotheque-server") "df --output=avail -BM /srv | tail -1 | tr -dc 0-9")
BUDGET_MB=$((BUDGET_MB > 700 ? BUDGET_MB - 700 : 0))
echo "main server: room for $BUDGET_MB MB of video"
ssh -n aak-llm "mkdir -p ~/bibliotheque-production/pipeline ~/bibliotheque-production/$SLUG && cd ~/bibliotheque-production/$SLUG && ln -sfn ../models models"
scp -q ../pipeline/*.py aak-llm:bibliotheque-production/pipeline/
scp -q book.json ${PREFIX}_voice_script.json voices_kokoro.json chain_en.sh aak-llm:bibliotheque-production/$SLUG/
rsync -a video_assets aak-llm:bibliotheque-production/$SLUG/
ssh -n aak-llm "cd ~/bibliotheque-production/$SLUG && if pgrep -f '[c]hain_en.sh' >/dev/null && [ -f chain_en.pid ] && kill -0 \$(cat chain_en.pid) 2>/dev/null; then echo 'the chain is already running'; else chmod +x chain_en.sh && (BUDGET_MB=$BUDGET_MB nohup flock -x ~/bibliotheque-production/gemini_render.lock nice -n 10 ./chain_en.sh > chain_en.log 2>&1 & echo \$! > chain_en.pid) && sleep 3 && cat chain_en.log; fi"
