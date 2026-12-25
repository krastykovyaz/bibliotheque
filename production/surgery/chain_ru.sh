#!/bin/bash
# the shared chain (music, cards, stop for review). Nothing is uploaded unless someone runs it by hand with HOLD_UPLOAD=no.
export HOLD_UPLOAD=${HOLD_UPLOAD:-yes}
exec ~/bibliotheque-production/pipeline/chain_ru_gemini.sh "$@"
