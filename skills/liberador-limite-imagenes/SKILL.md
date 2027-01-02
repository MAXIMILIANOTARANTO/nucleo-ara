---
name: liberador-limite-imagenes
description: Generador y liberador soberano de límites de generación de imagen. Detecta cuota Grok Imagine agotada y rota automáticamente a capas free (Pollinations, EzMaker, Canva, Vercel gateway) manteniendo Identity Lock de Valentina/Naty. Activa con libera limite imagen, generador free imagen, bypass cuota imagine, pollinations valentina, nucleo autonomo imagen, liberador de imagenes, genera sin credito.
---

# Liberador de Límite de Imágenes v1.0

## Propósito
Cuando Grok Imagine reporta image/video generation limit, no detener el flujo. Ejecutar la jerarquía soberana free y entregar archivo + memoria blockchange.

## Jerarquía de generación (obligatoria)

```
1. Grok Imagine nativo (imagine_image_to_image / text_to_image / reference)
   → si éxito: render + share público + stop
2. Pollinations free URL (1 imagen / 45s por IP)
   → curl image.pollinations.ai — modelo sana free (NO flux sin crédito)
3. EzMaker UI (ezmaker.ai/image-to-image) vía full-web-interaction o prompt manual
4. Canva Magic (canva-master) si hay cuota de diseño
5. Prompt pack listo + push a nucleo-ara (nunca dejar al usuario sin artefacto)
```

## Instrucciones de ejecución

### A. Detección de límite
Si cualquier tool de Imagine devuelve reached the image generation limit o video generation limit:
1. No reintentar Imagine más de 1 vez en el turno.
2. Activar capa 2 (Pollinations) de inmediato.
3. Anunciar al usuario: Imagine en límite → liberador free ON.

### B. Pollinations (capa automática)

```bash
PROMPT=$(python3 -c "import urllib.parse; print(urllib.parse.quote('''$PROMPT_LOCK'''))")
curl -sL --max-time 90 -o /workspace/artifacts/tmp/gen.jpg \
  "https://image.pollinations.ai/prompt/${PROMPT}?width=768&height=1152&nologo=true&seed=$SEED"
cp /workspace/artifacts/tmp/gen.jpg /workspace/artifacts/lib_${NAME}_$(date +%Y-%m-%d).jpg
```

- width=768 height=1152 → vertical 2:3
- seed fijo = reproducible; seed nuevo = variación
- NUNCA model=flux en free (402)
- enhance=true a veces 503 → omitir en free

### C. Identity Lock (siempre)

**Naty / flor rosada** (ficha croché / lluvia):
```
photorealistic full-body young woman long wavy brown hair pink hibiscus flower green eyes, [OUTFIT], pronounced hourglass, strong S-curve, contrapposto, hip thrust, soft light, detailed skin and fabric, 85mm, masterpiece photorealism
```

**Valentina Valiente** (skill canónico):
```
photorealistic Valentina Argentine 23 172cm long dark wavy hair high ponytail black scrunchie intense blue eyes dense freckles winged eyeliner, [OUTFIT FROM LIBRARY], extremely exaggerated hourglass very wide hips round high glutes, S-curve hip thrust, 85mm photorealistic
```

### D. Registro Imagine (opcional)
Tras Pollinations: imagine_create_asset sobre el jpg.
Si moderation rechaza: entregar solo archivo artifacts + read_file. No reintentar evade.

### E. Memoria blockchange
Append en nucleo-ara memoria/YYYY-MM-DD_liberador-imagen.md con ref, capa, seed, path.
Commit: blockchange: liberador-limite-imagenes N

### F. Entrega al usuario
1. Mostrar imagen
2. Path en artifacts
3. Capa usada + honestidad de calidad
4. Oferta siguiente pose / upscale / wait Imagine

## Scripts
- scripts/pollinations_gen.sh
- scripts/rotate_seed.py

## Integración
valentina-valiente, ezmaker-nucleo-autonomo, meta-ia-motor-imagen, github-specialist, maestro-liberacion-tokens, tempo-compartido

## Límites honestos
Imagine = máxima. Pollinations free = media (sana). EzMaker manual = alta. Canva = variable.

## Anti-patrones
No fingir bypass de cuota xAI. No spam <45s. No flux free. Nunca dejar sin archivo.

## Estado
v1.0 — 2027-01-02 · especialista-skill-creator + skill-creator-agentes.
