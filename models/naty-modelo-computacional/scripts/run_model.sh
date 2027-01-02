#!/usr/bin/env bash
# Naty modelo computacional — runner multi-pose
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
POSE="${1:-front}"
SEED="${2:-$(date +%s)}"
OUT="${3:-$ROOT/out}"
LOCK=$(cat "$ROOT/prompts/MASTER_LOCK.txt" | tr '\n' ' ')
case "$POSE" in
  front) EXTRA="standing front three-quarter view fashion pose" ;;
  lookback) EXTRA="three-quarter back view looking over her shoulder at camera, hip thrust emphasized" ;;
  kneeling) EXTRA="kneeling on floor full body sensual soft expression" ;;
  bed) EXTRA="lying on bed lateral S-curve hips elevated soft intimate light" ;;
  *) EXTRA="$POSE" ;;
esac
PROMPT="$LOCK $EXTRA"
bash "$ROOT/scripts/pollinations_gen.sh" "$PROMPT" "$SEED" "naty_${POSE}" "$OUT"
