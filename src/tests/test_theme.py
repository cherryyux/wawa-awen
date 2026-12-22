import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = await b.new_page(viewport={'width': 1280, 'height': 800})
        errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto('http://localhost:8765/index.html'); await pg.wait_for_timeout(600)
        # simulate host forcing data-theme
        await pg.evaluate("document.documentElement.dataset.theme='dark'")
        px = lambda: pg.evaluate("(()=>{const c=document.getElementById('cv');const x=c.getContext('2d').getImageData(5,200,1,1).data;return [x[0],x[1],x[2], getComputedStyle(document.querySelector('.panel')).backgroundColor]})()")
        print('start', await px())
        await pg.click('#theme'); await pg.wait_for_timeout(400); print('after click', await px())
        await pg.evaluate("document.documentElement.dataset.theme='dark'"); await pg.wait_for_timeout(300); print('host forces dark', await px())
        await pg.click('#theme'); await pg.wait_for_timeout(400); print('click again', await px())
        await pg.click('.sw[data-v="#c8ff2e"]'); await pg.wait_for_timeout(300)
        await pg.click('#goBtn'); await pg.wait_for_timeout(1500); await pg.click('#play')
        for _ in range(12): await pg.click('#nextBtn')
        await pg.click('#play'); await pg.wait_for_timeout(2500)
        await pg.screenshot(path='t_acid.png')
        print(errs or 'no page errors')
        await b.close()
asyncio.run(main())
