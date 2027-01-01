import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':390,'height':844},has_touch=True,is_mobile=True); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        await pg.goto('file:///home/claude/app-ac-test.html'); await pg.evaluate("localStorage.clear()"); await pg.reload(); await pg.wait_for_timeout(300)
        await pg.evaluate("ST.name='Anna Thomas';ST.chs=[2,3];ST.mode='test';save('gk-settings',ST);window.__g=GAMES.mixed.gen;window.__n=0;GAMES.mixed.gen=()=>{if((++__n)%2)throw new Error('test break');return __g()};start('mixed',{})"); await pg.wait_for_timeout(300)
        seen=[]
        for k in range(6):
            seen.append(await pg.evaluate("SES&&SES.i")); await pg.evaluate("next()"); await pg.wait_for_timeout(150)
        print('questions reached:',seen,'| logged problems:',await pg.evaluate("ERRS.length"))
        await pg.evaluate("GAMES.mixed.gen=__g;home();ST.tab='me';home()"); await pg.wait_for_timeout(200)
        await pg.evaluate("document.getElementById('errmsg').scrollIntoView({block:'center'})"); await pg.screenshot(path='errbox.png')
        print(await pg.evaluate("problemReport()").__await__() if False else (await pg.evaluate("problemReport()"))[:300])
        print('ERRS',errs); await b.close()
asyncio.run(main())
