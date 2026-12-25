#!/bin/bash
# How many times the flyer and VK post links were opened:  bash docs/promo/flyer-clicks.sh
# Reads the web server's logs (kept 14 days). Robots are left out. Prints day, flyer and count; no addresses.
ssh -n -i "$HOME/.ssh/id_ed25519_bibliotheque_server" -o IdentitiesOnly=yes -o BatchMode=yes "root@$(cat "$HOME/.bibliotheque-server")" \
  'zcat -f /var/log/nginx/access.log* | grep -E "\"GET /(ru/)?\?ref=(flyer-(ru|en)|vk)[ &]" | grep -viE "bot|crawl|spider|preview|curl|wget|python|monitor|headless|facebookexternal"' |
  sed -E 's#.*\[([0-9]+/[A-Za-z]+/[0-9]+).*ref=(flyer-[a-z]+|vk).*#\1 \2#' | sort | uniq -c | awk '{print; t+=$1} END {print t+0, "total"}'
