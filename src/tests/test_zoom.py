import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = await b.new_page(viewport={'width': 1300, 'height': 820})
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto('http://localhost:8765/index.html'); await pg.wait_for_timeout(500)
        await pg.click('#goBtn'); await pg.wait_for_timeout(2500)
        for n in range(3): await pg.click('#zIn')
        await pg.wait_for_timeout(1500); await pg.locator('#stage').screenshot(path='z_mid.png')
        for n in range(3): await pg.click('#zIn')
        await pg.wait_for_timeout(1500); await pg.locator('#stage').screenshot(path='z_face.png')
        await pg.click('#play')
        for _ in range(9): await pg.click('#nextBtn')
        await pg.click('#play'); await pg.wait_for_timeout(2500); await pg.locator('#stage').screenshot(path='z_side.png')
        print(errs or 'no page errors'); await b.close()
asyncio.run(main())
