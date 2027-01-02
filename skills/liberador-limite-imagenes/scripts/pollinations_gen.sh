#!/usr/bin/env bash
# liberador-limite-imagenes v1.1 — Pollinations free (rate-safe)
set -euo pipefail
PROMPT="${1:?prompt required}"
SEED="${2:-$(date +%s)}"
NAME="${3:-lib}"
OUT_DIR="${4:-/workspace/artifacts}"
LOCK_FILE="${OUT_DIR}/tmp/.pollinations_lock"
mkdir -p "$OUT_DIR/tmp"

# Rate limit 45s
if [[ -f "$LOCK_FILE" ]]; then
  LAST=$(cat "$LOCK_FILE")
  NOW=$(date +%s)
  WAIT=$((45 - (NOW - LAST)))
  if (( WAIT > 0 )); then
    echo "RATE_WAIT ${WAIT}s"
    sleep "$WAIT"
  fi
fi
date +%s > "$LOCK_FILE"

ENCODED=$(python3 -c "import urllib.parse,sys; print(urllib.parse.quote(sys.argv[1]))" "$PROMPT")
URL="https://image.pollinations.ai/prompt/${ENCODED}?width=768&height=1152&nologo=true&seed=${SEED}"
OUT="$OUT_DIR/tmp/${NAME}_${SEED}.jpg"
echo "FETCH seed=$SEED name=$NAME"
HTTP=$(curl -sL --max-time 90 -w "%{http_code}" -o "$OUT" "$URL" || true)
if [[ ! -s "$OUT" ]]; then
  echo "FAIL empty body http=$HTTP"
  exit 1
fi
python3 - << PY
from PIL import Image
im = Image.open("$OUT")
im.verify()
print("OK_SIZE", im.size if hasattr(im,'size') else 'verified')
PY
python3 - << PY
from PIL import Image
im = Image.open("$OUT")
print("DIM", im.size, im.mode)
PY
FINAL="$OUT_DIR/${NAME}_$(date +%Y-%m-%d)_${SEED}.jpg"
cp "$OUT" "$FINAL"
echo "OK $FINAL"
