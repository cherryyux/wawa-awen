import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--autoplay-policy=no-user-gesture-required'])
        pg = await b.new_page(viewport={'width': 1300, 'height': 820})
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto('http://localhost:8765/index.html'); await pg.wait_for_timeout(500)
        await pg.click('#goBtn'); await pg.wait_for_timeout(300); await pg.click('#play')
        # (number of next clicks, play seconds, name)
        plan = [(1, 3, 'seat'), (1, 6, 'catcow'), (2, 5, 'downdog'), (3, 9, 'sunA'), (1, 4.5, 'lunge'), (4, 3, 'chair'),
                (1, 3.5, 'climbers'), (13, 6, 'kneelkick'), (2, 4, 'lie'), (19, 2.5, 'seatarms'), (17, 3, 'deadbug'), (16, 3, 'savasana')]
        for n, secs, name in plan:
            for _ in range(n): await pg.click('#nextBtn')
            await pg.click('#play'); await pg.wait_for_timeout(int(secs * 1000)); await pg.click('#play')
            await pg.locator('#stage').screenshot(path=f'c_{name}.png')
        print(errs or 'no page errors')
        await b.close()
asyncio.run(main())
