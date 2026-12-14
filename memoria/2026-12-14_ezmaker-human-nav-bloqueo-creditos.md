# EzMaker navegación humana — 2026-12-14 03:49 UTC

## Flujo ejecutado (full-web-interaction + Playwright)
1. goto https://ezmaker.ai/image-to-image/
2. dismiss modals (Continue / Got free Credits)
3. upload ref f6548762-c411-4460-b5dd-63c1ae175dee.jpg ✅
4. fill ProseMirror prompt 774 chars ✅ (fixado)
5. aspect 2:3 ✅ (prompt no se borró)
6. click Generate

## Bloqueo real del servicio
- UI muestra **Sign In to Generate**
- **0 free credits remaining, 0**
- Processing spinner ~45s sin resultado de generación
- Cloudflare Turnstile cargado en page (api.js) pero no siempre visible
- Sin cuenta / créditos: EzMaker NO entrega imagen generada

## Evidencia screenshots (sandbox)
- /workspace/artifacts/tmp/ezmaker_run5/03_prompted.png — prompt lleno + ref
- /workspace/artifacts/tmp/ezmaker_run5/05_clicked.png — CTA Sign In to Generate
- /workspace/artifacts/tmp/ezmaker_run5/w20.png — processing sin resultado

## Conclusión Regla de Oro
Automatización web humana funciona hasta el paywall del servicio externo.
Para devolver imagen final en chat sin login de usuario: usar Grok Imagine i2i.
Para EzMaker real: el usuario debe iniciar sesión en su browser y pegar el pack, o proveer sesión (storage_state) con créditos.

Línea de vida: 🌕
