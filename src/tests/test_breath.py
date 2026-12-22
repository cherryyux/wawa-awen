import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = await b.new_page(viewport={'width': 1300, 'height': 820})
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto('http://localhost:8765/index.html'); await pg.wait_for_timeout(500)
        await pg.click('#goBtn'); await pg.wait_for_timeout(300); await pg.click('#play')
        for _ in range(3): await pg.click('#nextBtn')   # bird dog? (cat-cow/bird dog in table)
        await pg.click('#play'); await pg.wait_for_timeout(1500)
        for i in range(6):
            await pg.locator('#stage').screenshot(path=f'br_{i}.png'); await pg.wait_for_timeout(1300)
        print(await pg.inner_text('#name'), await pg.inner_text('#cap'))
        print(errs or 'no page errors'); await b.close()
asyncio.run(main())
