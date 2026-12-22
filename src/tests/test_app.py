import asyncio, sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--autoplay-policy=no-user-gesture-required'])
        pg = await b.new_page(viewport={'width': 1440, 'height': 860})
        errs = []
        pg.on('console', lambda m: errs.append(m.type + ': ' + m.text) if m.type in ('error', 'warning') else None)
        pg.on('pageerror', lambda e: errs.append('PAGEERROR: ' + str(e)))
        await pg.goto('http://localhost:8765/index.html')
        await pg.wait_for_timeout(800)
        await pg.screenshot(path='/home/claude/workout/t0.png')
        await pg.click('#goBtn'); await pg.wait_for_timeout(2500)
        await pg.screenshot(path='/home/claude/workout/t1.png')
        await pg.click('#play')  # pause
        jumps = [(7, 'sunA'), (5, 'cardio'), (4, 'circuit'), (16, 'legs'), (8, 'legs2'), (12, 'arms'), (10, 'core'), (9, 'cool')]
        for n, name in jumps:
            for _ in range(n): await pg.click('#nextBtn')
            await pg.click('#play'); await pg.wait_for_timeout(3200); await pg.click('#play')
            await pg.screenshot(path=f'/home/claude/workout/t_{name}.png')
        await pg.click('#theme'); await pg.wait_for_timeout(300)
        await pg.screenshot(path='/home/claude/workout/t_dark.png')
        await pg.set_viewport_size({'width': 390, 'height': 844}); await pg.wait_for_timeout(400)
        await pg.screenshot(path='/home/claude/workout/t_mobile.png', full_page=True)
        print('\n'.join(errs[:20]) or 'no errors')
        await b.close()
asyncio.run(main())
