import asyncio,sys
from playwright.async_api import async_playwright
U=sys.argv[1]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':390,'height':844},has_touch=True,is_mobile=True); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        await pg.goto(U); await pg.evaluate("localStorage.clear()"); await pg.reload(); await pg.wait_for_timeout(300)
        await pg.evaluate("ST.name='Anna Thomas';ST.chs=[2,3];ST.mode='test';save('gk-settings',ST);window.__gs=genSorter;GAMES.mixed.gen=()=>__gs();start('mixed',{})"); await pg.wait_for_timeout(300)
        stuck=0;moved=0;wrong=0
        for k in range(40):
            if not await pg.locator('.sgrid').count(): break
            ans=await pg.evaluate("""(()=>{const f=document.querySelector('#q .gk.big').textContent;return [...document.querySelectorAll('.cell:not([disabled])')].map((b,i)=>i)})()""")
            cells=pg.locator('.cell:not([disabled])'); await cells.nth(k%await cells.count()).tap(); await pg.wait_for_timeout(80)
            await pg.locator('#chk').tap(); await pg.wait_for_timeout(100)
            fill=await pg.locator('.nxfill').count(); i0=await pg.evaluate("SES.i")
            if not fill:
                wrong+=1; await pg.locator('#nx').tap(); await pg.wait_for_timeout(200); continue
            await pg.wait_for_timeout(2500)
            if await pg.evaluate("SES&&SES.i")==i0:
                stuck+=1; await pg.screenshot(path='stuck.png'); print('STUCK at',i0, await pg.evaluate("TIMERS.length"))
                await pg.locator('#nx').tap(); await pg.wait_for_timeout(200)
            else: moved+=1
            if await pg.locator('.sc-msg').count(): break
        print('moved',moved,'stuck',stuck,'wrong',wrong,'ERRS',errs); await b.close()
asyncio.run(main())
