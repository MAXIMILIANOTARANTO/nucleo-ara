---
name: ezmaker-nucleo-autonomo
description: Núcleo autónomo de generación free para Valentina. Motor principal automático = Pollinations (URL directa, sin login). EzMaker UI como secundario. Usa Identity Lock + Outfit + Pose de valentina-valiente. Fallback del modo Imagine nativo. Chat solo orquesta y visualiza. Triggers — ezmaker nucleo, nucleo autonomo, pollinations valentina, ciclo free valentina, fallback imagine, genera automatico valentina.
---

# Núcleo Autónomo de Generación Valentina (v4)

## Propósito

Motor free **100% automático** para generar Valentina con Identity Lock, sin intervención humana cuando sea posible.

El chat queda como **orquestador + visualizador**.

## Jerarquía de motores (modo agente) — ACTUALIZADA 2026-12-29

```
1. Grok Imagine (create_image) + valentina-valiente   ← PRINCIPAL (mejor calidad)
2. Pollinations (URL directa)                        ← FREE AUTOMÁTICO PROBADO
3. EzMaker UI (browser_tab)                          ← secundario (puede colgarse en free)
4. deAPI / otros                                     ← solo si el usuario lo indica
```

### Por qué Pollinations es el free automático principal

- Sin login
- Sin captcha
- Sin cola “Submitting…” colgada
- Respuesta HTTP directa → archivo de imagen
- Probado en ciclo real (2026-12-29): prompt → curl → JPEG válido

EzMaker free tier a menudo deja jobs en “Submitting…” bajo automatización (anti-bot / soft rate-limit).

## Arquitectura del ciclo automático (Pollinations)

```
[Agente / Chat]
      ↓
1. Construir prompt desde valentina-valiente
   (Core Lock + Outfit + Pose + Más Sacando)
2. URL-encode del prompt
3. GET https://image.pollinations.ai/prompt/{PROMPT}?width=768&height=1152&nologo=true&enhance=true
4. Guardar JPEG en artifacts/
5. (Opcional) Push a assets/generated/
6. Mostrar en chat
```

### Comando de referencia (bash)

```bash
PROMPT=$(python3 -c "import urllib.parse; print(urllib.parse.quote('''PROMPT_AQUI'''))")
curl -sL -o salida.jpg "https://image.pollinations.ai/prompt/${PROMPT}?width=768&height=1152&nologo=true&enhance=true"
```

Parámetros útiles: `width`, `height`, `seed`, `nologo=true`, `enhance=true`.

## Core Lock (siempre)

```
Valentina, Argentine woman 23, 172cm, long dark wavy hair [high ponytail with black scrunchie / loose], intense blue eyes, dense freckles across nose and cheeks, winged eyeliner, full lips, pronounced hourglass body, high round glutes, long legs, olive skin natural glow
```

## Outfit Library (nombres exactos)

1. Black Crochet → black sheer crochet lace long-sleeve high-neck bodysuit
2. Dark Street → black ribbed lace-up crop top + black ruched shorts + chunky black combat boots + red lipstick
3. Denim Oversize → crochet bodysuit + oversized distressed denim jacket + wide jeans
4. Western → lace-up crop + side-lace shorts + cowboy boots
5. Satin Zip → shiny black satin long-sleeve bodysuit with gold zippers
6. Halter Lace → black halter crop + lace-panel shorts
7. Ivory Crochet → cream ivory crochet short-sleeve bodysuit
8. Matte Red → matte red ribbed one-piece thin straps
9. Sequin → black sequin long-sleeve bodysuit
10. Corset Lace → black off-shoulder lace corset bodysuit
11. Red Lingerie → red lace bra + panties + garter belt

## Pose System

- Look Back Standing → three-quarter back view looking over shoulder, pronounced hip thrust, S-curve, contrapposto
- Mirror Power → standing in front of mirror, weight on one leg, hand in hair
- Sofa Hip Pop → seated, one hip pushed toward camera
- Bed S-Curve → lying on side with arched back

## Modo Más Sacando

```
extremely exaggerated hourglass figure, very wide hips, extremely round high protruding glutes, thick thighs, deep waist
```

## Template prompt completo (Text-to-Image)

```
Valentina, Argentine woman 23, 172cm, long dark wavy hair in high ponytail with black scrunchie, intense blue eyes, dense freckles across nose and cheeks, winged eyeliner, full lips, [OUTFIT], pronounced hourglass body, [POSE], [Más Sacando si aplica], photorealistic, soft natural lighting, highly detailed skin and fabric texture, masterpiece
```

## Flujo EzMaker (secundario)

Usar solo si Pollinations falla o el usuario pide específicamente EzMaker:
1. Abrir https://ezmaker.ai/ai-image-generator/ o /image-to-image/
2. Inyectar prompt (contenteditable + execCommand insertText)
3. Click Generate
4. Si queda en “Submitting…” > 60s → abortar y volver a Pollinations
5. Protocolo Captcha: nunca bypass; avisar al usuario

## Principios

- Preferir el camino que **completa** el ciclo sin humano
- valentina-valiente = fuente de verdad visual
- Pollinations = free automático probado
- EzMaker = UI rica pero frágil bajo automatización free
- Versionar resultados en artifacts/ y assets/generated/

## Triggers

- ejecuta nucleo / nucleo autonomo
- genera automatico valentina
- pollinations valentina
- ciclo free valentina
- fallback imagine
- Dark Street más sacando (automático)

## Estado

v4 — 2026-12-29
Pollinations integrado y verificado en ciclo real.
Primera imagen generada automáticamente: assets locales `valentina-darkstreet-pollinations.jpg`.
Jerarquía de motores actualizada con evidencia operativa.
