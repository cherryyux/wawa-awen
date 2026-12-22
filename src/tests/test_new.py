import asyncio
from playwright.async_api import async_playwright
# per segment: list of (seconds to play before the shot, file)
PLAN = [('Sun salutation B', [(26.2, 'n_sunb0'), (3, 'n_sunb1'), (3, 'n_sunb2'), (3, 'n_sunb3'), (3, 'n_sunb4'), (3, 'n_sunb5')])]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = await b.new_page(viewport={'width': 1300, 'height': 820})
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto('http://localhost:8765/index.html'); await pg.wait_for_timeout(500)
        await pg.click('#goBtn'); await pg.wait_for_timeout(600); await pg.click('#play'); await pg.wait_for_timeout(200)
        for name, shots in PLAN:
            for _ in range(80):
                if (await pg.locator('#name').inner_text()).strip().startswith(name): break
                await pg.click('#nextBtn'); await pg.wait_for_timeout(40)
            await pg.click('#play')
            for w, fn in shots:
                await pg.wait_for_timeout(int(w * 1000)); await pg.locator('#stage').screenshot(path=fn + '.png')
            await pg.click('#play'); await pg.wait_for_timeout(100)
        print(errs or 'no page errors'); await b.close()
asyncio.run(main())
