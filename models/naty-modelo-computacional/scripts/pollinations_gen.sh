#!/usr/bin/env bash
set -euo pipefail
PROMPT="${1:?prompt required}"
SEED="${2:-$(date +%s)}"
NAME="${3:-naty}"
OUT_DIR="${4:-./out}"
LOCK_FILE="${OUT_DIR}/.pollinations_lock"
mkdir -p "$OUT_DIR"
if [[ -f "$LOCK_FILE" ]]; then
  LAST=$(cat "$LOCK_FILE"); NOW=$(date +%s); WAIT=$((45 - (NOW - LAST)))
  if (( WAIT > 0 )); then echo "RATE_WAIT ${WAIT}s"; sleep "$WAIT"; fi
fi
date +%s > "$LOCK_FILE"
ENCODED=$(python3 -c "import urllib.parse,sys; print(urllib.parse.quote(sys.argv[1]))" "$PROMPT")
URL="https://image.pollinations.ai/prompt/${ENCODED}?width=768&height=1152&nologo=true&seed=${SEED}"
OUT="${OUT_DIR}/${NAME}_${SEED}.jpg"
echo "FETCH $OUT"
curl -sL --max-time 90 -o "$OUT" "$URL"
python3 -c "from PIL import Image; im=Image.open('$OUT'); print(im.size, im.mode)"
echo "OK $OUT"
