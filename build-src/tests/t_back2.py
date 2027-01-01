import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':390,'height':844}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        await pg.goto('about:blank'); await pg.goto('file:///home/claude/app-aa-test.html'); await pg.wait_for_timeout(500)
        await pg.evaluate("ST.name='Anna Thomas';save('gk-settings',ST);start('vocab',{})"); await pg.wait_for_timeout(200)
        await pg.evaluate("history.back()"); await pg.wait_for_timeout(300)        # game → front
        await pg.evaluate("history.back()"); await pg.wait_for_timeout(300)        # front → note
        print('note shown, still in app:','app-aa' in pg.url)
        await pg.evaluate("history.back()"); await pg.wait_for_timeout(600)        # quickly again → leaves
        print('second quick Back → now at:',pg.url)
        print('ERRS',errs); await b.close()
asyncio.run(main())
