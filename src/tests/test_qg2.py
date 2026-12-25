import asyncio, json, sys
from playwright.async_api import async_playwright
import session
lv = session.build_level(2)
SEGS = {s['name']: s for s in lv['segments']}
PLAN = [('Standing breath', 3), ('Rolling the feet', 26), ('Rolling the feet', 27), ('Twist and tap', 4.3), ('Twist and tap', 5.5),
        ('Open and hug', 1.0), ('Open and hug', 2.2), ('Shake the arms', 0.6), ('Shake the arms', 1.2), ('Shake the arms', 1.8),
        ('Shoulder rolls', 3.1), ('Shoulder rolls', 40.3), ('Elbow circles', 0.6), ('Elbow circles', 1.8), ('Elbow circles', 27.2),
        ('Wrist circles', 3.2), ('Reach and sway', 2), ('Reach and sway', 7), ('Reach and sway', 12.5), ('Squat', 10), ('Squat', 33),
        ('Squat', 42), ('Crown of the head', 6), ('Root of the nose', 6), ('Below the lip', 6), ('Upper chest', 6), ('Upper chest', 6.45),
        ('Inner arms', 3), ('Inner arms', 4.5), ('Inner arms', 30), ('Outer arms', 5), ('Legs, front and inside', 4), ('Legs, front and inside', 8),
        ('Legs, back and outside', 3.5), ('Legs, back and outside', 8), ('Squat and rise', 20)]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = await b.new_page(viewport={'width': 900, 'height': 700})
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto('http://localhost:8765/index.html'); await pg.wait_for_timeout(800)
        await pg.screenshot(path='qg2_start.png')
        await pg.click('#goBtn'); await pg.wait_for_timeout(300); await pg.click('#play'); await pg.wait_for_timeout(100)
        for i, (name, off) in enumerate(PLAN):
            t = SEGS[name]['start'] + off
            await pg.evaluate(f'window.__wawa.seek({t})'); await pg.wait_for_timeout(250)
            await pg.locator('#cv').screenshot(path=f'/tmp/qg2_{i:02d}.png')
        print(errs or 'no page errors'); await b.close()
asyncio.run(main())
