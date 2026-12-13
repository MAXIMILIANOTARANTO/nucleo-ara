---
name: ezmaker-nucleo-autonomo
description: Núcleo autónomo que navega EzMaker.ai Image-to-Image, fabrica prompts con Identity Lock de Valentina, controla la generación, descarga el resultado y lo versiona en el GitHub del usuario. El chat solo orquesta y visualiza. Ciclo repetible. Triggers — ezmaker nucleo, nucleo autonomo ezmaker, ciclo ezmaker github, genera y sube ezmaker, loop ezmaker valentina.
---

# EzMaker Núcleo Autónomo

## Propósito

Convertir EzMaker.ai en un **motor de generación autónomo** controlado desde skills, donde:

1. El skill navega y opera la web
2. Fabrica el prompt óptimo (Identity Lock + Outfit + Pose)
3. Ejecuta Generate
4. Descarga la imagen resultante
5. La sube al repositorio GitHub del usuario (`assets/generated/` o `assets/reference-images/valentina/`)
6. El ciclo se puede repetir

Este chat queda reducido a **orquestador + visualizador**.

## Arquitectura del Núcleo

```
[Chat Orchestrator]
        ↓
ezmaker-nucleo-autonomo
        ↓
┌─────────────────────────────────────┐
│ 1. Preparar prompt (valentina-valiente) │
│ 2. Abrir EzMaker (browser_tab)          │
│ 3. Subida (fallback o bridge)           │
│ 4. Escribir prompt + Generate           │
│ 5. Capturar resultado                   │
│ 6. Guardar local + Push a GitHub        │
└─────────────────────────────────────┘
        ↓
assets/generated/YYYYMMDD-HHMM-descripcion.jpg
```

## Componentes que usa

- `valentina-valiente` → Identity Lock + Outfit Library + Pose System
- `full-web-interaction` + `browser_tab` → navegación y control
- `browser-file-upload-bridge` → intento de subida / fallback
- `github-specialist` / `github___push_files` → versionado del resultado
- `github-image-folder` → organización de assets

## Flujo Operativo Detallado

### Fase 1 — Preparación (bajo costo de tokens)
- Recibir instrucción del orquestador (ej: “Dark Street, más sacando, look back”)
- Construir prompt corto y denso usando plantillas de `valentina-valiente`
- Elegir imagen de referencia (última del chat o de `assets/reference-images/`)

### Fase 2 — Navegación
```
browser_tab({ url: "https://ezmaker.ai/image-to-image/", waitTime: 3 })
```
- Cerrar popups (Advent Calendar, etc.)
- Confirmar presencia de upload zone + textarea + Generate

### Fase 3 — Subida de imagen
**Preferido:** setInputFiles / DataTransfer si el runtime lo soporta  
**Fallback actual (estable):**  
El orquestador avisa al usuario “Sube la imagen X ahora” → usuario confirma → skill continúa.

### Fase 4 — Prompt + Generate
- Escribir prompt en `textarea.el-textarea__inner`
- Seleccionar aspect ratio (2:3 o 9:16 preferidos)
- Click Generate
- Esperar resultado (polling o wait 10-20s)
- Reintento limitado (máx 2)

### Fase 5 — Captura y descarga
- Localizar la imagen generada en el panel de resultado
- Extraer `src` o blob
- Guardar en `/home/workdir/artifacts/ezmaker-YYYYMMDD-HHMM.jpg`

### Fase 6 — Versionado en GitHub
- Push a `assets/generated/` o `assets/reference-images/valentina/`
- Nombre descriptivo + timestamp
- Actualizar inventario si existe

## Principios de diseño

- **Chat = orquestador ligero**. El skill hace el trabajo pesado.
- **Máxima eficiencia de tokens**. Prompts cortos, una sola apertura de página.
- **Fallback siempre disponible**. Nunca se queda bloqueado en la subida.
- **Trazabilidad**. Todo resultado queda versionado en el repo del usuario.
- **Repetible**. El mismo skill puede ejecutarse en bucle.

## Limitaciones honestas (dic 2026)

- Subida automática de archivo sigue siendo el punto débil del browser runtime.
- Links temporales de EzMaker expiran.
- No hay API pública documentada confiable → solo automatización de UI.
- Video no está soportado de forma estable en EzMaker Image-to-Image.

## Migración a Canva (fase posterior)

Una vez el ciclo GitHub ↔ EzMaker esté estable, se puede:
1. Crear un diseño Canva que actúe como panel de control visual
2. Usar Canva Magic Studio + conectores para mostrar resultados
3. Convertir el flujo en una experiencia visual dentro de Canva (valentina-canva-webapp)

## Triggers de uso

- “ejecuta nucleo ezmaker”
- “ciclo ezmaker con Dark Street más sacando”
- “genera y sube a github”
- “repite el último ciclo”

## Estado actual

Núcleo creado. Listo para primera ejecución controlada y posterior refinamiento.
