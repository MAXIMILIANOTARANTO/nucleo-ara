---
name: ezmaker-nucleo-autonomo
description: Núcleo autónomo que navega EzMaker.ai, fabrica prompts con Identity Lock + Outfit Library + Pose System de Valentina, controla la generación, descarga el resultado y lo versiona en GitHub. Fallback free del modo Imagine nativo. Chat solo orquesta y visualiza. Ciclo repetible. Triggers — ezmaker nucleo, nucleo autonomo ezmaker, ciclo ezmaker github, genera y sube ezmaker, loop ezmaker valentina, fallback imagine.
---

# EzMaker Núcleo Autónomo (v3)

## Propósito

Motor de generación autónomo y versionado para Valentina usando EzMaker.ai.

**Rol en el ecosistema:**
- **Fallback free** del modo nativo Grok Imagine (`create_image`)
- Se activa cuando hay límite de créditos, rate-limit, o el usuario pide explícitamente recurso externo / free
- El chat queda reducido a **orquestador + visualizador**

## Jerarquía de motores (modo agente)

```
1. Grok Imagine (create_image) + valentina-valiente   ← PRINCIPAL
2. ezmaker-nucleo-autonomo                           ← este skill (fallback free + GitHub)
3. deAPI / otros                                     ← solo si el usuario lo indica
```

Cuando el agente esté generando Valentina:
1. Primero intenta `create_image` con el Identity Lock de `valentina-valiente`
2. Si falla / límite / usuario pide free → activar este núcleo
3. Resultado siempre versionado en `assets/generated/`

## Arquitectura del ciclo

```
[Chat Orchestrator / Agente]
        ↓
(decidir motor)
        ↓
ezmaker-nucleo-autonomo
        ↓
1. Construir prompt (Core Lock + Outfit + Pose + Más Sacando) desde valentina-valiente
2. Navegar EzMaker (browser_tab)
3. Subida de referencia (fallback humano si es necesario)
4. Prompt + Generate
5. Protocolo Captcha (humano en el loop)
6. Capturar + descargar resultado
7. Push a assets/generated/
        ↓
Ciclo listo para repetir
```

## Fuentes canónicas

| Skill | Rol |
|-------|-----|
| `valentina-valiente` | Fuente de verdad (Identity Lock, Outfit, Pose, Más Sacando) |
| `ezmaker-web-navigator` | Protocolo Captcha + flujo UI |
| `ezmaker-img2img-connector` | Templates free |
| `github-image-folder` | Organización de assets |

## Core Lock (siempre, copiado de valentina-valiente)

```
Valentina, Argentine woman 23, 172cm, long dark wavy hair [high ponytail with black scrunchie / loose], intense blue eyes, dense freckles across nose and cheeks, winged eyeliner, full lips, pronounced hourglass body, high round glutes, long legs, olive skin natural glow
```

## Outfit Library (nombres exactos)

1. Black Crochet → black sheer crochet lace long-sleeve high-neck bodysuit
2. Dark Street → black ribbed lace-up crop top + black ruched shorts + chunky black combat boots + red lipstick
3. Denim Oversize → crochet bodysuit + oversized distressed denim jacket + wide jeans
4. Western → lace-up crop + side-lace shorts + cowboy boots
5. Satin Zip → shiny black satin long-sleeve bodysuit with gold zippers
6. Halter Lace → black h alter crop + lace-panel shorts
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

## Template Image-to-Image

```
Keep the exact same face, dense freckles, intense blue eyes and identity of the woman. [OUTFIT EXACTO]. [POSE]. [Más Sacando si aplica]. Photorealistic, highly detailed skin and fabric texture.
```

## Flujo Operativo (resumen)

1. Preparación → prompt desde valentina-valiente
2. Navegación → https://ezmaker.ai/image-to-image/
3. Subida → preferido automático / fallback “listo” del usuario
4. Prompt + Generate
5. Captcha → protocolo humano (nunca bypass)
6. Captura + Push a `assets/generated/YYYYMMDD-HHMM-descripcion.jpg`

## Principios

- Chat / Agente = orquestador ligero
- valentina-valiente = fuente de verdad visual
- Este skill = ejecución free + versionado
- Máxima eficiencia de tokens
- Fallback siempre disponible

## Triggers

- ejecuta nucleo ezmaker
- ciclo ezmaker con Dark Street más sacando
- genera y sube a github
- fallback imagine
- nucleo autonomo ezmaker
- usa ezmaker (cuando Imagine no está disponible)

## Estado

v3 — 2026-12-29
Enlazado formalmente con modo Imagine nativo (create_image) y valentina-valiente como fuente canónica.
Jerarquía de motores definida para modo agente.
