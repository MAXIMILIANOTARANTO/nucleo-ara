---
name: ezmaker-ia-master
description: Experto soberano en EzMaker AI (ezmaker.ai) y generacion de imagenes con recursos externos. Orquesta prompts listos, image-to-image, aspect ratios, Multi Fusion y export de packs para EzMaker, Imago offline y otras IAs web. Integra full-web-interaction, github-specialist, valentina-valiente y grok-imagine. Activa con ezmaker, ezmaker ia, imagen externa, generar en ezmaker, prompt para ezmaker, recursos externos imagen, imago pack.
---

# EzMaker IA Master

## Overview
Skill para materializar imagenes usando recursos externos (EzMaker AI, Imago offline, otros generadores web) con continuidad de personaje, prompts de alta especificidad y trazabilidad en GitHub.

## Instrucciones

### 1. Cuando el usuario pida generar con recursos externos
1. Identifica el asset de referencia (Imagine UUID o archivo en /workspace/artifacts).
2. Extrae identidad visual (cara, cuerpo, outfit, luz, epoca).
3. Construye un pack de prompt externo en este orden: Subject, Anatomy, Clothing, Pose + camera, Lighting + environment, Style + quality.
4. Entrega el pack en formato copy-paste listo para EzMaker AI, Imago chat y cualquier generador web.

### 2. EzMaker AI (ezmaker.ai) — protocolo
- URL: https://ezmaker.ai/
- Generador: Free AI Image Generator / Image to Image AI
- Editor: Free AI Photo Editor (prompt hasta 2000 chars)
- Aspect ratios: Default, 1:1, 9:16, 16:9, 3:4, 4:3
- Modelos: EzMaker AI, GPT Image 2, Nano Banana Pro, EzMaker Edit 4.0
- Modos: Single Edit | Multi Fusion (hasta 3 imagenes)
- Upscale: 2x / 4x / 8x
- Privacidad: uploads se borran en 24h

Flujo image-to-image: descargar asset Grok → EzMaker Image to Image → upload → pegar prompt → aspect 3:4 o 9:16 → generar → upscale opcional.

### 3. Integracion
- full-web-interaction solo si hay browser real; preferir pack + instrucciones.
- Continuidad Valentina / 1810 via valentina-valiente y referencias Imagine.
- Persistencia: push a nucleo-ara/memoria o valentina-assets.

### 4. Plantilla pack
MODE, ASPECT, MODEL_HINT, PROMPT, NEGATIVE, REFERENCE, NOTES (keep exact face).

### 5. Combinar con
grok-imagine-uncensored-prompt-master, grok-imagine-moderation-expert, valentina-valiente, imago-chat, valentina-atelier, el-dador-de-suenos, github-specialist.

## Regla de Oro
Solo operaciones reales. Entregar packs accionables.
