"""Voice: the sprite preloads, the first Start waits for it, and cues play in both series."""
import asyncio
from playwright.async_api import async_playwright
HOOK = """window.__starts = 0; const _o = AudioBufferSourceNode.prototype.start;
AudioBufferSourceNode.prototype.start = function(...a){window.__starts++; return _o.apply(this, a)};"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--autoplay-policy=no-user-gesture-required'])
        for lvl in (2, 11):
            ctx = await b.new_context(viewport={'width': 390, 'height': 844})
            pg = await ctx.new_page(); await pg.add_init_script(HOOK)
            errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
            reqs = []; pg.on('request', lambda r: reqs.append(r.url.split('/')[-1]) if r.url.endswith('.mp3') else None)
            # slow the sprite down so the wait is visible
            async def slow(route):
                await asyncio.sleep(1.5); await route.continue_()
            await pg.route('**/*.mp3', slow)
            await pg.goto('http://localhost:8765/index.html'); await pg.evaluate(f"localStorage.setItem('ffb.level','{lvl}')")
            await pg.goto('http://localhost:8765/index.html'); await pg.wait_for_timeout(200)
            await pg.click('#goBtn'); await pg.wait_for_timeout(300)
            during = await pg.locator('#goBtn').inner_text()
            await pg.wait_for_timeout(5000)
            started = await pg.evaluate('window.__starts')
            hidden = await pg.evaluate("document.getElementById('start').hidden")
            print(f'level {lvl}: sprites requested {sorted(set(reqs))}; button while loading: {during!r}; start screen hidden: {hidden}; clips played: {started}; errors: {errs or "none"}')
            await ctx.close()
        await b.close()
asyncio.run(main())
