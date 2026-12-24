import asyncio
from playwright.async_api import async_playwright
SHOTS = [('Sun salutation A', [(21.6, 'lv_kpdown'), (4, 'lv_cobra')]), ('Plank and low hover', [(4, 'lv_kneeplank')]),
         ('Boat pose', [(4, 'lv_boat')]), ('Forearm plank', [(4, 'lv_fplank')]), ('Side plank, right', [(4, 'lv_side')])]
async def go_to(pg, name):
    for _ in range(90):
        if (await pg.locator('#name').inner_text()).replace('\u00a0', ' ').strip().startswith(name): return True
        await pg.click('#nextBtn'); await pg.wait_for_timeout(30)
    return False
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = await b.new_page(viewport={'width': 1300, 'height': 820})
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto('http://localhost:8765/index.html'); await pg.wait_for_timeout(700)
        lv = await pg.evaluate("[...document.querySelectorAll('#lvls button')].map(b => b.textContent + (b.getAttribute('aria-pressed') === 'true' ? ' *' : ''))")
        print('levels:', lv, '| clock', await pg.locator('#clock').inner_text())
        await pg.locator('#stage').screenshot(path='lv_start.png')
        await pg.click('#lvls button[data-id="1"]'); await pg.wait_for_timeout(900)
        lv = await pg.evaluate("[...document.querySelectorAll('#lvls button')].map(b => b.textContent + (b.getAttribute('aria-pressed') === 'true' ? ' *' : ''))")
        print('after click:', lv, '| clock', await pg.locator('#clock').inner_text())
        await pg.click('#goBtn'); await pg.wait_for_timeout(500); await pg.click('#play'); await pg.wait_for_timeout(200)
        for name, shots in SHOTS:
            ok = await go_to(pg, name)
            await pg.click('#play')
            for w, fn in shots:
                await pg.wait_for_timeout(int(w * 1000)); await pg.locator('#stage').screenshot(path=fn + '.png')
            await pg.click('#play'); await pg.wait_for_timeout(80)
            print(name, 'found' if ok else 'NOT FOUND')
        await pg.goto('http://localhost:8765/index.html'); await pg.wait_for_timeout(700)
        print('resume button after reload:', await pg.locator('#resumeBtn').is_visible(), await pg.locator('#resumeBtn').inner_text())
        await pg.click('#lvls button[data-id="3"]'); await pg.wait_for_timeout(900)
        print('advanced clock', await pg.locator('#clock').inner_text())
        await pg.click('#lang'); await pg.wait_for_timeout(300)
        print('TR levels:', await pg.evaluate("[...document.querySelectorAll('#lvls button')].map(b => b.textContent)"))
        await pg.locator('#stage').screenshot(path='lv_start_tr.png')
        print(errs or 'no page errors'); await b.close()
asyncio.run(main())
