# Naty Display (GitHub Pages)

Web display del sistema **Naty Modelo Computacional** con motor **EzMaker**.

## Activar Pages
Repo Settings → Pages → Source: **Deploy from a branch** → branch `main` → folder `/docs`
O usar workflow `.github/workflows/pages.yml` (Actions → Pages).

## URL esperada
https://MAXIMILIANOTARANTO.github.io/nucleo-ara/

## Flujo EzMaker (motor principal)
1. Elegir pose + outfit en el display
2. Copiar prompt LOCK
3. Abrir https://ezmaker.ai/image-to-image/
4. Subir ficha croché (asset 0323bec8…)
5. Pegar prompt → Generate → Upscale opcional

## Fallback automático
Pollinations free genera preview en el browser (calidad media).

## Investigación 2027-01-02
- EzMaker: free UI, i2i en https://ezmaker.ai/image-to-image/
- API guest `api.ezmaker.ai` existe (gist ayashiiiyo) pero **image-to-image no provenLive**
- Display no finge API i2i: automatiza prompt + deep-link + free backend

## Links
- Modelo: /models/naty-modelo-computacional/
- Ficha: https://grok.com/imagine/post/0323bec8-5b9e-4b4c-bb36-2b1ccae3a6f1?source=agent
