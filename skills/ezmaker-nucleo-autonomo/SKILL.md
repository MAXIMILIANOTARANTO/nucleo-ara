---
name: ezmaker-nucleo-autonomo
description: Núcleo autónomo que navega EzMaker.ai, fabrica prompts con Identity Lock + Outfit Library + Pose System de Valentina, controla la generación, descarga el resultado y lo versiona en GitHub. Chat solo orquesta y visualiza. Ciclo repetible. Absorbe lo mejor de ezmaker-web-navigator, ezmaker-img2img-connector, valentina-valiente y valentina-free. Triggers — ezmaker nucleo, nucleo autonomo ezmaker, ciclo ezmaker github, genera y sube ezmaker, loop ezmaker valentina.
---

# EzMaker Núcleo Autónomo (v2)

## Propósito

Motor de generación autónomo y versionado para Valentina usando EzMaker.ai.

El chat queda reducido a **orquestador + visualizador**.
El skill ejecuta el ciclo completo y deja el resultado en GitHub.

## Arquitectura

```
[Chat Orchestrator]
        ↓
ezmaker-nucleo-autonomo
        ↓
1. Construir prompt (Core Lock + Outfit + Pose + Más Sacando)
2. Navegar EzMaker (browser_tab)
3. Subida de referencia (fallback humano si es necesario)
4. Prompt + Generate
5. Protocolo Captcha (humano en el loop)
6. Capturar + descargar resultado
7. Push a assets/generated/
        ↓
Ciclo listo para repetir
```

## Fuentes absorbidas (dic 2026)

| Skill / Documento | Qué se absorbió |
|-------------------|-----------------|
| `valentina-valiente` | Identity Lock, Outfit Library completa, Pose System, Más Sacando |
| `ezmaker-img2img-connector` | Core Lock corto + template de prompt optimizado |
| `ezmaker-web-navigator` | Protocolo Captcha, flujo Image-to-Image, reglas de operación |
| `valentina-free` | Prioridad free, prompts listos para copiar |

## Core Lock (usar siempre)

```
Valentina, Argentine woman 23, 172cm, long dark wavy hair [high ponytail with black scrunchie / loose], intense blue eyes, dense freckles across nose and cheeks, winged eyeliner, full lips, pronounced hourglass body, high round glutes, long legs, olive skin natural glow
```

## Outfit Library (llamar por nombre exacto)

1. **Black Crochet** → black sheer crochet lace long-sleeve high-neck bodysuit
2. **Dark Street** → black ribbed lace-up crop top + black ruched shorts + chunky black combat boots + red lipstick
3. **Denim Oversize** → crochet bodysuit + oversized distressed denim jacket + wide jeans
4. **Western** → lace-up crop + side-lace shorts + cowboy boots
5. **Satin Zip** → shiny black satin long-sleeve bodysuit with gold zippers
6. **Halter Lace** → black halter crop + lace-panel shorts
7. **Ivory Crochet** → cream ivory crochet short-sleeve bodysuit
8. **Matte Red** → matte red ribbed one-piece thin straps
9. **Sequin** → black sequin long-sleeve bodysuit
10. **Corset Lace** → black off-shoulder lace corset bodysuit
11. **Red Lingerie** → red lace bra + panties + garter belt

## Pose System (añadir cuando se pida dinamismo)

- **Look Back Standing** → three-quarter back view looking over shoulder, pronounced hip thrust, S-curve, contrapposto
- **Mirror Power** → standing in front of mirror, weight on one leg, hand in hair
- **Sofa Hip Pop** → seated, one hip pushed toward camera
- **Bed S-Curve** → lying on side with arched back

Prompt de posing base:
```
strong S-curve line of action, contrapposto, weight on one leg, pronounced hip thrust, arched lower back
```

## Modo Más Sacando

Añadir siempre que el usuario lo pida:
```
extremely exaggerated hourglass figure, very wide hips, extremely round high protruding glutes, thick thighs, deep waist
```

## Template de Prompt final (Image-to-Image)

```
Keep the exact same face, dense freckles, intense blue eyes and identity of the woman. [OUTFIT EXACTO]. [POSE]. [Más Sacando si aplica]. Photorealistic, highly detailed skin and fabric texture.
```

O versión completa (Text-to-Image):
```
Valentina, Argentine woman 23, 172cm, long dark wavy hair in high ponytail with black scrunchie, intense blue eyes, dense freckles, winged eyeliner, full lips, [OUTFIT], pronounced hourglass body, [POSE], photorealistic, soft natural lighting, highly detailed skin and fabric, masterpiece
```

## Flujo Operativo

### 1. Preparación
- Recibir orden del orquestador (ej: “Dark Street + Look Back + más sacando”)
- Construir prompt con las plantillas de arriba
- Elegir imagen de referencia (chat o assets/reference-images/)

### 2. Navegación
- Abrir `https://ezmaker.ai/image-to-image/`
- Cerrar popups (Advent Calendar, etc.)

### 3. Subida
- Preferido: setInputFiles / DataTransfer si el runtime lo permite
- Fallback estable: pedir al usuario que suba la imagen y confirme “listo”

### 4. Prompt + Generate
- Escribir prompt
- Aspect ratio preferido: 2:3 o 9:16
- Click Generate

### 5. Protocolo Captcha (obligatorio)
Si aparece Cloudflare / “Verify you are human”:
1. Detener automatización
2. Avisar claramente al usuario
3. Esperar “listo” / “resuelto”
4. Continuar

Nunca intentar bypassear captchas.

### 6. Captura + Versionado
- Extraer la imagen generada
- Guardar localmente en artifacts
- Push a `assets/generated/YYYYMMDD-HHMM-descripcion.jpg`

## Principios

- Chat = orquestador ligero
- Máxima eficiencia de tokens
- Fallback siempre disponible
- Trazabilidad total en GitHub
- Respeto al protocolo de captcha

## Limitaciones honestas

- Subida automática de archivo sigue siendo el punto débil
- Links temporales de EzMaker expiran
- Sin API pública confiable → solo UI automation
- Video no está soportado de forma estable

## Triggers

- ejecuta nucleo ezmaker
- ciclo ezmaker con Dark Street más sacando
- genera y sube a github
- repite el último ciclo
- nucleo autonomo ezmaker

## Estado

v2 — Mejorado con todo el conocimiento de los skills Valentina y EzMaker del ecosistema (dic 2026).
Listo para primera ejecución controlada.
