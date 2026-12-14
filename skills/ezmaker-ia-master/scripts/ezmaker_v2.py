#!/usr/bin/env python3
"""EzMaker AI Playwright automation (Valentina / 1810 packs).
Requiere: pip install playwright && playwright install chromium
Nota 2026-12-14: Cloudflare challenge bloquea generate en headless; usar storage_state no-headless o pack manual.
"""
import asyncio, json, base64, re
from pathlib import Path
from playwright.async_api import async_playwright

REF = "/workspace/artifacts/imagine_images/f6548762-c411-4460-b5dd-63c1ae175dee.jpg"
OUT = Path("/workspace/artifacts/tmp/ezmaker_out")
PROMPT = (
"Full body standing portrait of the same young blonde woman as in the reference, Spanish colonel's daughter 1810, "
"long wavy honey-blonde hair, elegant face looking at delicate white lace undergarment she holds with both hands. "
"White empire-waist chemise nightgown with short puffed sleeves and lace trim. Colonial Buenos Aires bedroom 1810, "
"photorealistic fine art, keep exact face hair body from reference, masterpiece"
)

async def dismiss_modals(page, log):
    for sel in ["button:has-text('Close')", "button:has-text('Got it')", "[aria-label='Close']", "[role=dialog] button"]:
        try:
            loc = page.locator(sel)
            if await loc.count():
                await loc.first.click(timeout=1500, force=True)
                log.append(f"dismissed {sel}")
        except Exception:
            pass
    try:
        await page.keyboard.press("Escape")
        await page.evaluate("() => document.querySelectorAll('[role=dialog], .wn-scrim, [aria-modal=true]').forEach(el => el.remove())")
        log.append("modals cleared")
    except Exception as e:
        log.append(str(e))

async def main():
    log = []
    OUT.mkdir(parents=True, exist_ok=True)
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True, args=["--no-sandbox", "--disable-dev-shm-usage"])
        context = await browser.new_context(viewport={"width": 1440, "height": 960}, accept_downloads=True)
        page = await context.new_page()
        await page.goto("https://ezmaker.ai/ai-image-generator/", wait_until="networkidle", timeout=60000)
        await dismiss_modals(page, log)
        try:
            await page.locator("[contenteditable=true]").first.click(force=True)
            await page.keyboard.press("Control+A")
            await page.keyboard.type(PROMPT, delay=5)
            log.append("prompt typed")
        except Exception as e:
            log.append(f"prompt fail {e}")
        try:
            fi = page.locator("input[type=file]")
            if await fi.count() and Path(REF).exists():
                await fi.first.set_input_files(REF)
                log.append("uploaded")
        except Exception as e:
            log.append(f"upload {e}")
        await dismiss_modals(page, log)
        try:
            await page.locator("button.generate-btn").first.click(timeout=5000, force=True)
            log.append("generate clicked")
        except Exception:
            await page.evaluate("() => { const b=document.querySelector('button.generate-btn'); if(b) b.click(); }")
            log.append("js generate")
        for i in range(20):
            await page.wait_for_timeout(3000)
            await dismiss_modals(page, log)
        await page.screenshot(path=str(OUT / "final.png"), full_page=True)
        (OUT / "log.json").write_text(json.dumps(log, indent=2))
        print(json.dumps(log, indent=2))
        await browser.close()

if __name__ == "__main__":
    asyncio.run(main())
