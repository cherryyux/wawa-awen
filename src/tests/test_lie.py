import asyncio, sys
from playwright.async_api import async_playwright
NAMES = sys.argv[1:] or ['Inner thigh lifts', 'Dancer kicks', 'Kick and tap', 'Glute taps']
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = await b.new_page(viewport={'width': 1300, 'height': 820})
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto('http://localhost:8765/index.html'); await pg.wait_for_timeout(500)
        await pg.click('#goBtn'); await pg.wait_for_timeout(800); await pg.click('#play')
        for i, n in enumerate(NAMES):
            for _ in range(80):
                if (await pg.locator('h2').first.inner_text()).strip() == n: break
                await pg.click('#nextBtn'); await pg.wait_for_timeout(60)
            await pg.click('#play'); await pg.wait_for_timeout(6500); await pg.click('#play')
            await pg.locator('#stage').screenshot(path=f'lie_{i}.png')
        print(errs or 'no page errors'); await b.close()
asyncio.run(main())
