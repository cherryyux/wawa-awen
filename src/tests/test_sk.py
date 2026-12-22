import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = await b.new_page(viewport={'width': 1300, 'height': 820})
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto('http://localhost:8765/index.html'); await pg.wait_for_timeout(500)
        await pg.click('#goBtn'); await pg.wait_for_timeout(300); await pg.click('#play')
        out = []
        for n in [1, 1, 1, 4, 1, 2]:
            for _ in range(n): await pg.click('#nextBtn')
            await pg.click('#play'); await pg.wait_for_timeout(1800); await pg.click('#play')
            out.append((await pg.inner_text('#name'), await pg.inner_text('#sk')))
        await pg.screenshot(path='sk.png')
        print(out); print(errs or 'no page errors'); await b.close()
asyncio.run(main())
