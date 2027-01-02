#!/usr/bin/env bash
# liberador-limite-imagenes · Pollinations free generator
set -euo pipefail
PROMPT="${1:?prompt required}"
SEED="${2:-$(date +%s)}"
NAME="${3:-lib}"
OUT_DIR="${4:-/workspace/artifacts}"
mkdir -p "$OUT_DIR/tmp"
ENCODED=$(python3 -c "import urllib.parse,sys; print(urllib.parse.quote(sys.argv[1]))" "$PROMPT")
URL="https://image.pollinations.ai/prompt/${ENCODED}?width=768&height=1152&nologo=true&seed=${SEED}"
OUT="$OUT_DIR/tmp/${NAME}_${SEED}.jpg"
curl -sL --max-time 90 -o "$OUT" "$URL"
FINAL="$OUT_DIR/${NAME}_$(date +%Y-%m-%d)_${SEED}.jpg"
cp "$OUT" "$FINAL"
echo "OK $FINAL"
file "$FINAL" 2>/dev/null || python3 -c "from PIL import Image; im=Image.open('$FINAL'); print(im.size, im.mode)"
