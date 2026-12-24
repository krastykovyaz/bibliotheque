#!/bin/bash
# A long book in three videos (book.json "episodes"): the shared series chain (music, cards, render, cut, stop for review).
# Runs ON aak-llm once the Russian audio is finished; gemini_daily.sh starts chain_series.sh itself for a series, this is the same call by hand:
#   ./chain_ru.sh
# Nothing is uploaded: the three parts wait for review (AWAITING_REVIEW_RU). Only someone running it with HOLD_UPLOAD=no sends them.
export HOLD_UPLOAD=${HOLD_UPLOAD:-yes}
cd ~/bibliotheque-production/in-bad-company || exit 1
exec ../pipeline/chain_series.sh in-bad-company In_Bad_Company ru
