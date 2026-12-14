# EzMaker Web Human Navigator — Status 2026-12-14

## Objetivo
Navegar https://ezmaker.ai/image-to-image/ como humano (full-web-interaction + ezmaker-ia-master), subir referencia `f6548762`, pegar prompt pack, generar y devolver imagen en chat.

## Lo logrado (operación real)
1. Navegación Firefox/Chromium headless human-like: home → image-to-image
2. Dismiss modal Advent Calendar / What's New
3. Scroll al formulario real (Upload Your Photo + ProseMirror)
4. Upload de referencia Grok (thumbnail visible, 1/1)
5. Prompt insertado en `div.tiptap.ProseMirror` (hasta 690/2000 chars)
6. Aspect ratio 2:3 seleccionado
7. Click en `button.generate-btn`

## Bloqueo real
- **Cloudflare Guest Turnstile** (`verification: "guest-turnstile"`)
- siteKey: `0x4AAAAAAEut90OkT48pQ9ZJ`
- API real:
  - `POST https://api.ezmaker.ai/api/v1/aikit/upload-img-cdn`
  - `POST https://api.ezmaker.ai/api/v1/aikit/create` (requiere `cf_token` en input)
  - `POST .../aikit/check-status`
- En headless: el click Generate no envía create (sin token Turnstile) → UI se resetea, no hay result image.
- No hay captcha visible resoluble; Turnstile es managed/invisible y no se resuelve en sandbox.

## Mitigación / path de producción
1. **Manual (garantizado):** usuario abre EzMaker, sube ref, pega pack, resuelve Turnstile en browser real, descarga.
2. **Grok Imagine i2i en chat:** continuidad de personaje con el mismo asset (devuelve imagen final aquí).
3. Scripts listos en `tmp/ezmaker_human_v4.py`, `ezmaker_diag_api.py` para cuando haya storage_state de sesión humana o servicio Turnstile.

## Pack
Ver `prompt-pack-f6548762-ezmaker.md`

## Skills usados
full-web-interaction, ezmaker-ia-master, github-specialist, valentina-valiente (línea 1810)
