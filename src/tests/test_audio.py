import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--autoplay-policy=no-user-gesture-required'])
        pg = await b.new_page()
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto('http://localhost:8765/index.html'); await pg.wait_for_timeout(500)
        await pg.click('#goBtn'); await pg.wait_for_timeout(4000)
        print('note1', await pg.inner_text('#note'), '| cap:', await pg.inner_text('#cap'))
        await pg.select_option('#voice', 'emma'); await pg.wait_for_timeout(4000)
        print('note2', await pg.inner_text('#note'))
        await pg.click('#lang'); await pg.wait_for_timeout(800)
        print('tr', await pg.inner_text('#name'), '|', await pg.inner_text('#cap'), '| voice:', await pg.eval_on_selector('#voice', 'e=>e.value'))
        print(errs or 'no page errors')
        await b.close()
asyncio.run(main())
