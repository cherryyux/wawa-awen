import asyncio, session
from playwright.async_api import async_playwright
lv = session.build_level(session.PIGEON)
picks = []
seen = set()
for s in lv['segments']:
    if s['name'] in seen and s['name'] not in ('Sun salutation B',): continue
    seen.add(s['name'])
    picks.append((s['name'], s['start'] + min(s['dur'] - 1, max(3, s['dur'] * 0.5))))
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = await b.new_page(viewport={'width': 900, 'height': 700})
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto('http://localhost:8765/index.html'); await pg.evaluate("localStorage.setItem('ffb.level','11')")
        await pg.goto('http://localhost:8765/index.html'); await pg.wait_for_timeout(800)
        await pg.click('#goBtn'); await pg.wait_for_timeout(300); await pg.click('#play'); await pg.wait_for_timeout(100)
        for i, (n, t) in enumerate(picks):
            await pg.evaluate(f'window.__wawa.seek({t})'); await pg.wait_for_timeout(200)
            await pg.locator('#cv').screenshot(path=f'/tmp/pg_{i:02d}.png')
        print(errs or 'no page errors', len(picks)); await b.close()
    open('/tmp/pg_labels.txt', 'w').write('\n'.join(n for n, _ in picks))
asyncio.run(main())
