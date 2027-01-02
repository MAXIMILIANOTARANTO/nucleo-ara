#!/usr/bin/env bash
# Integrated pipeline: RAM-aware image liberator
set -euo pipefail
MODE="${1:-naty_crochet}"
SEED="${2:-$(date +%s)}"
ROOT="/workspace/artifacts"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

case "$MODE" in
  naty_crochet)
    PROMPT='photorealistic full-body young woman long wavy brown hair pink hibiscus flower green eyes black deep V crochet one-piece swimsuit intricate openwork, pronounced hourglass wide hips round high glutes, strong S-curve contrapposto hip thrust looking at camera, soft natural light, highly detailed crochet and skin, 85mm masterpiece photorealism'
    NAME=naty_crochet
    ;;
  naty_lookback)
    PROMPT='photorealistic full-body young woman long wavy brown hair pink hibiscus flower green eyes black deep V crochet one-piece, three-quarter back view looking over shoulder, strong S-curve hip thrust arched lower back, soft light, detailed fabric, 85mm photorealism'
    NAME=naty_lookback
    ;;
  valentina_darkstreet)
    PROMPT='photorealistic Valentina Argentine woman 23 172cm long dark wavy hair high ponytail black scrunchie intense blue eyes dense freckles winged eyeliner, black ribbed lace-up crop top black ruched shorts combat boots red lipstick, extremely exaggerated hourglass very wide hips round high glutes, S-curve hip thrust, 85mm photorealistic'
    NAME=val_dark
    ;;
  *)
    echo "usage: $0 naty_crochet|naty_lookback|valentina_darkstreet [seed]"
    exit 2
    ;;
esac

bash "$SCRIPT_DIR/pollinations_gen.sh" "$PROMPT" "$SEED" "$NAME" "$ROOT/ram-test"
echo "PIPELINE_OK mode=$MODE seed=$SEED"
