import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':390,'height':844}); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        await pg.goto('file:///home/claude/app-ac-test.html'); await pg.evaluate("localStorage.clear()"); await pg.reload(); await pg.wait_for_timeout(300)
        await pg.evaluate("ST.name='T';ST.chs=[2];ST.mode='learn';save('gk-settings',ST);start('verbs',{})"); await pg.wait_for_timeout(300)
        n0=await pg.evaluate("HIST.filter(e=>e.g).length")
        await pg.evaluate("document.getElementById('hint').click()"); await pg.wait_for_timeout(150); await pg.evaluate("document.querySelectorAll('.modal').forEach(m=>m.remove())")
        await pg.evaluate("slip(null,'person','test')"); n1=await pg.evaluate("HIST.filter(e=>e.g).length")
        await pg.evaluate("next()"); await pg.wait_for_timeout(300); await pg.evaluate("slip(null,'person','test')"); n2=await pg.evaluate("HIST.filter(e=>e.g).length")
        print('slips: before',n0,'after hint',n1,'next question',n2); print('ERRS',errs); await b.close()
asyncio.run(main())
