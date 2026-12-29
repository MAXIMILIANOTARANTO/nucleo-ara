---
name: valentina-valiente
description: Official visual engine and character bible for Valentina Valiente. Canonical source for Grok Imagine (create_image) in agent mode. Complete system for generating consistent, high-quality images of her. Includes detailed anatomical reference (locked), full Outfit Library, advanced posing techniques for curvy figures, character rules, prompt templates, and moderation-aware techniques. Activate whenever generating images of Valentina Valiente — especially in Imagine / agent mode.
---

# Valentina Valiente — Official Visual Engine & Character Bible

## Modo Agente / Imagine (OBLIGATORIO)

Cuando el modelo esté en **modo agente** o use la herramienta nativa **create_image / Grok Imagine** para generar o editar imágenes de Valentina:

1. **Cargar este skill primero** (valentina-valiente es la fuente canónica).
2. Aplicar siempre el **Identity Lock** + Outfit exacto + Pose System.
3. Si el usuario pide “más sacando”, añadir el bloque de exageración.
4. Preferir native Imagine (create_image) como motor principal.
5. Si hay límite de créditos, rate-limit o el usuario pide free/externo → activar `ezmaker-nucleo-autonomo` como fallback.

**Jerarquía de motores:**
```
1. Grok Imagine (create_image)  ← principal, control total, este skill
2. ezmaker-nucleo-autonomo      ← fallback free + versionado GitHub
3. deAPI / otros                ← solo si el usuario lo indica
```

## Identity (Locked)

**Name:** Valentina Valiente  
**Age:** 22-24  
**Height:** 172 cm / 8 heads  
**Origin:** Cordobesa  
**Core Vibe:** Naturally beautiful, effortless, real. Strong presence.

## Anatomical Core Reference (Locked)

- Strong hourglass figure with pronounced curves
- Full natural breasts
- Very defined waist
- Wide hips and round, high, prominent glutes
- Long legs, thick thighs
- Olive skin with natural glow and dense freckles
- Intense blue eyes, winged eyeliner, full lips
- Long dark wavy hair (loose or high ponytail with black scrunchie)

**Modo "Más Sacando"** (cuando el usuario lo pida):  
Exagerar deliberadamente caderas, glúteos redondos y proyectados, muslos y curva S, manteniendo siempre la identidad facial y de piel.

## Outfit Library (actualizada 2026-11-23)

1. **Black Crochet High-Neck** → black sheer crochet lace long-sleeve high-neck bodysuit, intricate floral/geometric openwork
2. **Dark Street Lace-Up** → black ribbed lace-up crop top + black denim lace-up shorts + chunky black combat boots + red lipstick
3. **Denim Oversize** → black crochet bodysuit under oversized distressed black denim jacket + wide-leg dark jeans
4. **Western Lace-Up** → black lace-up crop top + side-lace denim shorts + black cowboy boots
5. **Black Satin Zip** → shiny black satin long-sleeve bodysuit with gold zippers, high-cut
6. **Halter + Lace Panels** → black h alter crop top + black shorts with lace side panels + layered necklaces + cowboy boots
7. **Ivory Crochet** → cream ivory crochet lace short-sleeve bodysuit, delicate openwork
8. **Matte Red Ribbed** → matte red ribbed one-piece, thin straps, high-cut
9. **Black Sequin** → black sequin long-sleeve bodysuit, shiny texture
10. **Off-Shoulder Corset Lace** → black off-shoulder lace corset bodysuit, satin and opaque lace
11. **Red Lace Lingerie** → red lace lingerie set with garter belt, matching bra and panties
12. **White Crop Rain** → white ribbed crop top + white ruched mini shorts + black chunky platform combat boots (wet look)
13. **Red Lace Full Set** → red lace bra + panties + garter belt + stockings (espejo / vanity)

## Posing System (2026-11-23)

### Fundamentos
- Siempre priorizar **Line of Action en S**
- **Contrapposto** (peso en una pierna)
- **Hip Pop / Hip Thrust** para proyectar glúteos
- Torsión de torso vs pelvis
- Arqueo lumbar controlado

### Poses Recomendadas para Valentina
1. **Look Back Standing** → de pie, tres cuartos de espalda, mirando sobre el hombro, hip thrust fuerte
2. **Sofa Hip Pop** → sentada/reclinada, una cadera proyectada hacia cámara, piernas flexionadas
3. **Mirror Power** → de pie frente a espejo, brazos elevados o manos en el cabello, peso en una pierna
4. **Bed S-Curve** → recostada lateral con arco suave y glúteos elevados
5. **A-Pose / T-Pose** → solo para preparación 3D

### Prompt de Posing (añadir siempre que se quiera dinamismo)
```
strong S-curve line of action, contrapposto, weight on one leg, pronounced hip thrust, arched lower back, three-quarter view
```

## Prompt Base (siempre usar en create_image)

```
Valentina, Argentine woman 23, 172cm, long dark wavy hair [in high ponytail with black scrunchie / loose], intense blue eyes, dense freckles across nose and cheeks, winged eyeliner, full lips, [OUTFIT EXACTO FROM LIBRARY], pronounced hourglass body, long legs, photorealistic, studio soft lighting, highly detailed skin and fabric texture, masterpiece
```

Para modo "más sacando" añadir:  
`extremely exaggerated hourglass figure, very wide hips, extremely round high protruding glutes, thick thighs, deep waist`

## Core Rules (modo agente)
1. Anatomical fidelity first (hourglass + freckles + blue eyes)
2. Prefer high ponytail with black scrunchie for street/night looks
3. Use exact outfit names from the library
4. Maintain consistency across generations
5. Cuando se pida "más sacando", exagerar curvas sin perder identidad facial
6. En modo agente / Imagine: este skill tiene prioridad absoluta sobre prompts genéricos

**Última actualización:** 2026-12-29 — Enlace formal con Grok Imagine (create_image) en modo agente + jerarquía de motores.
