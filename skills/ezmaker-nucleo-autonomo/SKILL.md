---
name: ezmaker-nucleo-autonomo
description: Núcleo autónomo free para Valentina. Motor automático = Pollinations (1 img/45s free). Prompt optimizado fotorealista + Identity Lock. Fallback de Imagine nativo. Triggers — nucleo autonomo, genera automatico valentina, pollinations valentina, ciclo free valentina.
---

# Núcleo Autónomo Valentina (v4.1)

## Jerarquía de calidad (2026-12-29)

```
1. Grok Imagine (create_image) + valentina-valiente  ← MEJOR calidad y coherencia
2. Pollinations free URL (1 imagen / 45 segundos IP) ← automático, calidad media (modelo sana)
3. EzMaker UI                                         ← frágil bajo automatización free
```

**Hecho verificado:** FLUX/turbo en Pollinations requieren crédito. Free clásico usa modelo `sana` (~768 área, estilo semi-digital). Rate limit: **1 imagen cada 45 segundos por IP**.

## Prompt optimizado (usar siempre en free automático)

```
photorealistic full-body portrait of Valentina, Argentine woman age 23 height 172cm, long dark wavy hair in high ponytail with black scrunchie, intense blue eyes, dense natural freckles across nose and cheeks, winged eyeliner, full lips, olive skin natural glow, black ribbed lace-up crop top, black ruched shorts, chunky black combat boots, red lipstick, extremely exaggerated hourglass figure, very wide hips, extremely round high protruding glutes, thick thighs, deep waist, three-quarter back view looking over her shoulder at camera, strong S-curve line of action, contrapposto, weight on one leg, pronounced hip thrust, arched lower back, soft natural studio lighting, highly detailed skin texture, sharp focus, 85mm lens, shallow depth of field, masterpiece photorealism
```

Variantes cortas (si el free rechaza prompts largos):
- Añadir siempre: `photorealistic`, `85mm lens`, `detailed skin texture`, `not CGI`
- Más Sacando: `extremely exaggerated hourglass, very wide hips, extremely round high protruding glutes`
- Look Back: `three-quarter back view looking over her shoulder, hip thrust, S-curve`

## Comando automático (bash)

```bash
# Respetar 45s entre llamadas
PROMPT=$(python3 -c "import urllib.parse; print(urllib.parse.quote('''PROMPT_OPTIMIZADO'''))")
curl -sL -o valentina.jpg \
  "https://image.pollinations.ai/prompt/${PROMPT}?width=768&height=1152&nologo=true&seed=SEED"
```

- `width=768&height=1152` → vertical 2:3 (se escala al área free ~768²)
- `seed` fijo → reproducible; cambiar seed → variación
- No usar `model=flux` en free (402 Payment Required)
- `enhance=true` a veces 503 en free

## Core Lock (fuente: valentina-valiente)

Valentina, Argentine 23, 172cm, pelo oscuro cola alta scrunchie negra, ojos azul intensos, pecas densas, winged eyeliner, labios carnosos, hourglass pronunciado, glúteos altos redondos.

## Outfit prioritario

**Dark Street** → black ribbed lace-up crop top + black ruched/denim lace-up shorts + chunky combat boots + red lipstick

## Límites honestos del free automático

| Aspecto | Realidad free Pollinations |
|---------|----------------------------|
| Velocidad | 1 / 45s por IP |
| Modelo | sana (no FLUX) |
| Estilo | semi-digital / illustration-leaning |
| Coherencia facial | media (pecas/ojos azules no siempre fuertes) |
| Fotorealismo | inferior a Grok Imagine |

Para máxima coherencia y calidad: **esperar reset de Grok Imagine** y usar create_image + valentina-valiente.

## Archivos generados (ciclo 2026-12-29)

- `artifacts/valentina-darkstreet-pollinations.jpg` — primera automática
- `artifacts/valentina-hq-optimized.jpg` — prompt optimizado

## Triggers

- genera automatico valentina
- nucleo autonomo / pollinations valentina
- Dark Street más sacando automático

## Estado

v4.1 — límites free documentados, prompt optimizado, jerarquía de calidad clara.
