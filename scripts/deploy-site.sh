#!/usr/bin/env bash
# Deploys the site to the main server: builds the main branch from a fresh clone for the real address,
# copies the result over and restarts the service. Commit and push first.
#   scripts/deploy-site.sh
# Settings (defaults are for this project): SERVER, SERVER_KEY, SITE_URL, REPO_URL
set -euo pipefail
SERVER=${SERVER:-root@31.207.7.3}
KEY=${SERVER_KEY:-$HOME/.ssh/id_ed25519_bibliotheque_server}
URL=${SITE_URL:-https://biblio.unilu.space}
REPO=${REPO_URL:-https://github.com/krastykovyaz/bibliotheque.git}
TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT
echo "building from a fresh clone of $REPO for $URL ..."
git clone -q --depth 1 "$REPO" "$TMP/src"   # the build needs no history; a full clone is over 1 GB and broke off
rm -rf "$TMP/src/public/pdf"   # the server keeps no PDFs (downloads come from the git repository); they must not be in the build either
(cd "$TMP/src" && npm ci --no-audit --no-fund >/dev/null 2>&1 && SITE_URL="$URL" npm run build >/dev/null)
ssh_() { ssh -i "$KEY" -o IdentitiesOnly=yes -o BatchMode=yes -o ConnectTimeout=20 "$SERVER" "$@"; }
ssh_ 'git -C /opt/bibliotheque pull --ff-only -q; rm -rf /opt/bibliotheque/dist.new /opt/bibliotheque/dist.old'
# The disk has no room for a second copy of the site (over 100,000 pages), so the live folder is updated in place:
# first the new scripts and styles, then the changed pages (rsync writes each beside the old one and renames it),
# and only at the end are files that no longer exist removed. No -t/-p: an unchanged file is not touched.
send() { rsync -rlz --checksum "$@" -e "ssh -i $KEY -o IdentitiesOnly=yes -o BatchMode=yes -o ConnectTimeout=20 -o ServerAliveInterval=30 -o ServerAliveCountMax=10" "$TMP/src/dist/" "$SERVER:/opt/bibliotheque/dist/"; }
send --include=/client/ --include='/client/_astro/***' --exclude='*'
send
ssh_ 'systemctl restart bibliotheque && sleep 3 && echo "service: $(systemctl is-active bibliotheque)"'
send --delete
# The PDFs and pictures are in the checkout (public/) and again in the build (dist/client): keep one copy on disk, hard-linked.
ssh_ 'cd /opt/bibliotheque && find public -type f -size +64k -print0 | while IFS= read -r -d "" f; do t="dist/client/${f#public/}"; if [ -f "$t" ] && ! [ "$t" -ef "$f" ] && cmp -s "$f" "$t"; then ln -f "$f" "$t"; fi; done'
curl -s -o /dev/null -m 20 -w "live site $URL/: %{http_code}\n" "$URL/"
