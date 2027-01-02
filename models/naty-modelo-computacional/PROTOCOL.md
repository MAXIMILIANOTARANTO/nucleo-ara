# PROTOCOL — Multi-motor

## Orden de motores (calidad → disponibilidad)
1. **Grok Imagine** i2i con asset `0323bec8-...` (máxima coherencia)
2. **EzMaker** image-to-image con la misma ficha subida
3. **Pollinations free** (scripts/) — calidad media, rate 1/45s
4. **ComfyUI / SDXL / Flux local** — MASTER_LOCK + IP-Adapter
5. **Otro LLM** — escribe prompts; no alucinar rostro sin ref

## Contrato de generación
```
INPUT:
  - CORE.md
  - refs/ASSETS.md
  - pose_name ∈ {front, lookback, kneeling, bed, standing}
  - outfit ∈ {crochet_black, rain_white, sheer_white}

OUTPUT:
  - 1 image vertical 2:3 (o 768x1152)
  - prompt + seed + motor
  - checklist QUALITY.md
```

## Plantilla LLM → motor
1. Cargar MASTER_LOCK.txt
2. Concatenar VARIATION de pose/outfit
3. NO reescribir el bloque LOCK
4. Generar
5. Auto-check QUALITY.md; fail identity → seed+1

## Cuando Imagine está en límite
Usar scripts/run_model.sh (Pollinations) y documentar free-tier.
