#!/usr/bin/env python3
"""EzMaker i2i human navigator v4 — scroll to real form, ProseMirror prompt, wait real result."""
import asyncio, json, re, time, random, hashlib, base64
from pathlib import Path
from playwright.async_api import async_playwright

REF = Path("/workspace/artifacts/imagine_images/f6548762-c411-4460-b5dd-63c1ae175dee.jpg")
OUT = Path("/workspace/artifacts/tmp/ezmaker_run4")
OUT.mkdir(parents=True, exist_ok=True)

PROMPT = (
"Full body standing portrait of the same young blonde woman as in the reference, "
"Spanish colonel's daughter 1810, long wavy honey-blonde hair, soft natural face looking at "
"delicate white lace undergarment she holds with both hands as if putting on period lace underwear. "
"White empire-waist chemise nightgown with short puffed sleeves and lace trim. "
"Colonial Buenos Aires bedroom 1810: dark wooden four-poster bed cream and deep red silk, "
"tall ornate freestanding mirror reflecting her, floral wallpaper, candlelight, Persian rug. "
"Soft warm candle light, photorealistic fine art historical photography, 50mm lens, "
"keep exact face hair body proportions and room from the reference, masterpiece"
)

REF_HASH = hashlib.md5(REF.read_bytes()).hexdigest()
REF_SIZE = REF.stat().st_size
log = []

def L(m):
    print(m, flush=True)
    log.append(m)

async def pause(page, a=300, b=900):
    await page.wait_for_timeout(random.randint(a, b))

async def dismiss_only(page):
    try:
        await page.keyboard.press("Escape")
    except Exception:
        pass
    try:
        await page.evaluate("""() => {
          document.querySelectorAll('[role=dialog][aria-labelledby*=\"whats-new\"], [aria-labelledby=\"whats-new-title\"]').forEach(d => {
            const btn = d.querySelector('button');
            if (btn) btn.click();
            else d.remove();
          });
          document.querySelectorAll('.wn-scrim').forEach(e => e.remove());
          document.querySelectorAll('button').forEach(b => {
            const t = (b.innerText||'').toLowerCase().trim();
            if (t === 'close' || t === 'got it' || t === 'accept' || t === 'accept all') {
              try { b.click(); } catch(e){}
            }
          });
        }""")
    except Exception as e:
        L(f"dismiss: {e}")

async def main():
    async with async_playwright() as p:
        browser = await p.firefox.launch(headless=True, firefox_user_prefs={
            "dom.webdriver.enabled": False,
        })
        context = await browser.new_context(
            viewport={"width": 1440, "height": 1100},
            locale="en-US",
            timezone_id="America/Argentina/Buenos_Aires",
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:133.0) Gecko/20100101 Firefox/133.0",
            accept_downloads=True,
        )
        await context.add_init_script("""
          Object.defineProperty(navigator, 'webdriver', { get: () => undefined });
        """)
        page = await context.new_page()
        page.set_default_timeout(90000)

        net_imgs = []
        def on_resp(resp):
            try:
                url = resp.url
                ct = resp.headers.get("content-type","")
                if resp.status==200 and ("image" in ct or any(x in url for x in [".png",".jpg",".webp","generated","result","output"])):
                    if "/demo/ezmaker/" in url and "announcement" in url:
                        return
                    net_imgs.append(url)
            except Exception:
                pass
        page.on("response", on_resp)

        L("goto i2i")
        await page.goto("https://ezmaker.ai/image-to-image/", wait_until="domcontentloaded", timeout=90000)
        await pause(page, 2000, 3000)
        await dismiss_only(page)
        await pause(page, 800, 1200)
        await dismiss_only(page)
        await page.screenshot(path=str(OUT/"01_loaded.png"), full_page=False)
        L(f"title={await page.title()}")

        txt = await page.inner_text("body")
        if re.search(r"just a moment|cloudflare|checking your browser", txt, re.I):
            L("CF wait")
            await page.wait_for_timeout(20000)
            await dismiss_only(page)

        L("scroll to form")
        scrolled = await page.evaluate("""() => {
          const lab = [...document.querySelectorAll('label, h1, h2, h3, div, span')].find(e =>
            /Upload Your Photo|Upload Image/i.test(e.innerText||'')
          );
          if (lab) { lab.scrollIntoView({block:'center'}); return lab.innerText.slice(0,40); }
          window.scrollTo(0, 900);
          return 'scrolled-y900';
        }""")
        L(f"scroll: {scrolled}")
        await pause(page, 600, 1000)

        L("upload")
        fi = page.locator("input[type=file]")
        n = await fi.count()
        L(f"file inputs={n}")
        if n and REF.exists():
            await fi.first.set_input_files(str(REF))
            L("set_input_files done")
            await pause(page, 2500, 4000)
        else:
            L("NO FILE INPUT")
        await page.screenshot(path=str(OUT/"02_uploaded.png"))

        preview = await page.evaluate("""() => {
          const imgs = [...document.querySelectorAll('img')].filter(i => i.naturalWidth>200);
          return imgs.map(i => ({w:i.naturalWidth,h:i.naturalHeight,alt:i.alt||'',src:i.src.slice(0,100)}));
        }""")
        L(f"previews={len(preview)}")

        L("fill ProseMirror")
        await page.evaluate("""() => {
          const el = document.querySelector('div.tiptap.ProseMirror, [aria-label=\"Prompt\"]');
          if (el) el.scrollIntoView({block:'center'});
        }""")
        await pause(page, 400, 700)

        prompt_loc = page.locator('div.tiptap.ProseMirror, [aria-label="Prompt"]')
        filled = False
        if await prompt_loc.count():
            el = prompt_loc.first
            await el.click(force=True)
            await pause(page, 200, 400)
            await page.keyboard.press("Control+A")
            await page.keyboard.press("Backspace")
            await pause(page, 100, 200)
            await page.keyboard.insert_text(PROMPT)
            await pause(page, 500, 900)
            await page.evaluate("""() => {
              const el = document.querySelector('div.tiptap.ProseMirror, [aria-label=\"Prompt\"]');
              if (el) {
                el.dispatchEvent(new InputEvent('input', {bubbles:true, data: el.innerText}));
                el.dispatchEvent(new Event('change', {bubbles:true}));
              }
            }""")
            filled = True
            L("insert_text done")
        else:
            filled = await page.evaluate("""(t) => {
              const el = document.querySelector('div.tiptap.ProseMirror') || document.querySelector('[contenteditable=true]');
              if (!el) return false;
              el.focus();
              el.innerHTML = '';
              el.innerText = t;
              el.dispatchEvent(new InputEvent('input', {bubbles:true}));
              return true;
            }""", PROMPT)
            L(f"js fill={filled}")

        prompt_text = await page.evaluate("""() => {
          const el = document.querySelector('div.tiptap.ProseMirror, [aria-label=\"Prompt\"]');
          return el ? (el.innerText||'').slice(0,120) : 'NONE';
        }""")
        L(f"prompt_check: {prompt_text!r}")

        for ratio in ["2:3", "3:4", "9:16"]:
            try:
                loc = page.locator(f"button:has-text('{ratio}'), [role=button]:has-text('{ratio}')")
                if await loc.count():
                    await loc.first.click(force=True, timeout=2000)
                    L(f"aspect {ratio}")
                    await pause(page, 300, 500)
                    break
            except Exception:
                pass

        await page.screenshot(path=str(OUT/"03_ready.png"))

        prompt_text2 = await page.evaluate("""() => {
          const el = document.querySelector('div.tiptap.ProseMirror');
          return el ? (el.innerText||'').slice(0,80) : 'NONE';
        }""")
        L(f"prompt_after_aspect: {prompt_text2!r}")
        if len(prompt_text2) < 40:
            L("RE-FILL prompt")
            await page.evaluate("""(t) => {
              const el = document.querySelector('div.tiptap.ProseMirror');
              if (!el) return;
              el.focus();
              el.innerText = t;
              el.dispatchEvent(new InputEvent('input', {bubbles:true}));
            }""", PROMPT)

        L("click generate")
        await page.evaluate("""() => {
          const el = document.querySelector('button.generate-btn');
          if (el) el.scrollIntoView({block:'center'});
        }""")
        await pause(page, 400, 700)
        await dismiss_only(page)

        clicked = False
        for attempt in range(4):
            try:
                gen = page.locator("button.generate-btn")
                if await gen.count():
                    await gen.first.click(force=True, timeout=5000)
                    clicked = True
                    L(f"clicked generate-btn {attempt}")
                    break
            except Exception as e:
                L(f"click err {attempt}: {e}")
            try:
                r = await page.evaluate("""() => {
                  const b = document.querySelector('button.generate-btn');
                  if (b) { b.click(); return (b.innerText||'ok'); }
                  return null;
                }""")
                if r:
                    clicked = True
                    L(f"js click {r}")
                    break
            except Exception as e:
                L(f"js {e}")
            await pause(page, 500, 800)

        await page.screenshot(path=str(OUT/"04_clicked.png"))
        L(f"clicked={clicked}")

        L("wait generation")
        final = OUT / "ezmaker_result.jpg"
        saved = False
        seen_processing = False

        for i in range(48):
            await page.wait_for_timeout(2500)
            if i % 4 == 0:
                await page.screenshot(path=str(OUT / f"w{i:02d}.png"))
                await dismiss_only(page)

            state = await page.evaluate("""() => {
              const txt = (document.body.innerText||'');
              const bad = /announcement|calendar|logo|advent|favicon|icon|sprite|ez-maker-2/i;
              const demo = /\\/demo\\/ezmaker\\/(image-editor|announcement|text-to-image)/i;
              const imgs = [...document.querySelectorAll('img')].filter(i =>
                i.naturalWidth >= 512 && !bad.test(i.src+i.alt) && !demo.test(i.src)
              ).map(i => ({
                w:i.naturalWidth, h:i.naturalHeight,
                src:i.src, alt:(i.alt||'').slice(0,60)
              }));
              return {
                imgs,
                processing: /generat(ing|e\\.\\.\\.)|processing|please wait|loading/i.test(txt),
                err: /error|failed|try again|quota|rate limit|sign.?up/i.test(txt),
                cf: /just a moment|cloudflare/i.test(txt),
                promptLen: (document.querySelector('div.tiptap.ProseMirror')||{}).innerText?.length || 0
              };
            }""")
            if state["processing"]:
                seen_processing = True
            L(f"t{i}: imgs={len(state['imgs'])} proc={state['processing']} err={state['err']} promptLen={state['promptLen']} cf={state['cf']}")

            for im in state["imgs"]:
                if "Reference" in im.get("alt",""):
                    continue
                src = im["src"]
                if re.search(r"/demo/ezmaker/(image-editor|announcement|text-to-image)", src):
                    continue
                try:
                    if src.startswith("blob:"):
                        data = await page.evaluate("""async (url) => {
                          const r = await fetch(url); const b = await r.blob();
                          return Array.from(new Uint8Array(await b.arrayBuffer()));
                        }""", src)
                        raw = bytes(data)
                        if len(raw) < 40000:
                            continue
                        h = hashlib.md5(raw).hexdigest()
                        if h == REF_HASH or len(raw) == REF_SIZE:
                            L(f"skip ref blob {len(raw)}")
                            continue
                        if seen_processing or i >= 6:
                            final.write_bytes(raw)
                            saved = True
                            L(f"SAVED blob {im['w']}x{im['h']} bytes={len(raw)} hash={h[:8]}")
                            break
                    elif src.startswith("http") and ("temp.ezmaker" in src or "cdn" in src or "result" in src or "generated" in src or "output" in src):
                        if "/demo/ezmaker/" in src and "image-editor" in src:
                            continue
                        data = await page.evaluate("""async (url) => {
                          try {
                            const r = await fetch(url);
                            if (!r.ok) return null;
                            return Array.from(new Uint8Array(await r.arrayBuffer()));
                          } catch(e) { return null; }
                        }""", src)
                        if data and len(data) > 50000:
                            raw = bytes(data)
                            h = hashlib.md5(raw).hexdigest()
                            if h == REF_HASH:
                                continue
                            if seen_processing or i >= 8:
                                final.write_bytes(raw)
                                saved = True
                                L(f"SAVED http {len(raw)} {src[:90]}")
                                break
                except Exception as e:
                    L(f"extract: {e}")
            if saved:
                break

            if i >= 10 and not state["processing"]:
                try:
                    cdata = await page.evaluate("""() => {
                      const cs = [...document.querySelectorAll('canvas')];
                      if (!cs.length) return null;
                      const c = cs.sort((a,b)=>(b.width*b.height)-(a.width*a.height))[0];
                      if (c.width < 400) return null;
                      return c.toDataURL('image/jpeg', 0.93);
                    }""")
                    if cdata and cdata.startswith("data:image"):
                        raw = base64.b64decode(cdata.split(",",1)[1])
                        if len(raw) > 50000 and hashlib.md5(raw).hexdigest() != REF_HASH:
                            final.write_bytes(raw)
                            saved = True
                            L(f"SAVED canvas {len(raw)}")
                            break
                except Exception as e:
                    L(f"canvas {e}")

        await page.screenshot(path=str(OUT/"05_end.png"), full_page=True)

        if not saved:
            try:
                for sel in ["button:has-text('Download')", "a:has-text('Download')", "a[download]"]:
                    loc = page.locator(sel)
                    if await loc.count():
                        async with page.expect_download(timeout=10000) as di:
                            await loc.first.click(force=True)
                        d = await di.value
                        await d.save_as(str(final))
                        if final.exists() and final.stat().st_size > 30000:
                            if hashlib.md5(final.read_bytes()).hexdigest() != REF_HASH:
                                saved = True
                                L(f"download saved {final.stat().st_size}")
                                break
            except Exception as e:
                L(f"dl: {e}")

        if not saved and net_imgs:
            L(f"net candidates: {len(net_imgs)}")
            for url in reversed(net_imgs):
                if re.search(r"/demo/ezmaker/(image-editor|announcement)", url):
                    continue
                if not any(x in url for x in [".jpg",".png",".webp","result","generated","output","temp.ezmaker"]):
                    continue
                try:
                    data = await page.evaluate("""async (url) => {
                      try {
                        const r = await fetch(url);
                        if (!r.ok) return null;
                        return Array.from(new Uint8Array(await r.arrayBuffer()));
                      } catch(e) { return null; }
                    }""", url)
                    if data and len(data) > 60000:
                        raw = bytes(data)
                        if hashlib.md5(raw).hexdigest() != REF_HASH:
                            final.write_bytes(raw)
                            saved = True
                            L(f"net save {len(raw)} {url[:80]}")
                            break
                except Exception:
                    pass

        summary = {
            "saved": saved,
            "size": final.stat().st_size if final.exists() else 0,
            "same_as_ref": (hashlib.md5(final.read_bytes()).hexdigest()==REF_HASH) if final.exists() else None,
            "hash": hashlib.md5(final.read_bytes()).hexdigest() if final.exists() else None,
            "seen_processing": seen_processing,
            "clicked": clicked,
            "prompt_check": prompt_text,
            "log_tail": log[-40:],
            "net_count": len(net_imgs),
        }
        print(json.dumps(summary, indent=2, ensure_ascii=False))
        (OUT/"summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False))
        (OUT/"log.json").write_text(json.dumps(log, indent=2, ensure_ascii=False))
        await browser.close()

asyncio.run(main())
