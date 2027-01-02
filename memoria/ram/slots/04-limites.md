# Slot 04 — LÍMITES Y ESPACIO (HOT)

## Límites detectados
| Recurso | Estado | Acción liberadora |
|---------|--------|-------------------|
| Grok Imagine images | LÍMITE | Pollinations / EzMaker |
| Grok Imagine video | LÍMITE | esperar reset / frames still |
| Contexto chat tokens | alto (hilo largo) | RAM slots + PUNTERO |
| Canva public links | 403 | no usar; Imagine share |
| Pollinations free | 1 img/45s | rate-limit respetado |

## Cómo el repo da espacio y límite
1. **Espacio de contexto:** offload cuerpos a slots → chat solo lee PAGE-TABLE
2. **Espacio de historial:** swap/ para hilos fríos; hot = 5 slots
3. **Límite de generación:** liberador-limite-imagenes usa repo para prompts + artifacts metadata
4. **Límite de skills en contexto:** skills viven en GitHub; runtime = name + URL
5. **Versionado:** cada push = snapshot de RAM (git = checkpoint)

## Comando de liberacion de contexto (agente)
1. Escribir delta en slot relevante
2. Actualizar PAGE-TABLE (HOT/COLD)
3. Responder usuario con: 3 bullets + links + siguiente acción
4. Si > 5 slots HOT → mover el más viejo a swap/

## Métricas objetivo
- Chat response body < 40 líneas cuando RAM está cargada
- 0 reinyección de SKILL.md completos (solo name + path)
- 1 commit blockchange por lote de trabajo
