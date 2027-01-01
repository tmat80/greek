import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':390,'height':844},has_touch=True,is_mobile=True); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        await pg.goto('file:///home/claude/app-p-test.html'); await pg.evaluate("localStorage.clear()"); await pg.reload(); await pg.wait_for_timeout(300)
        games=await pg.evaluate("ST.name='Anna Thomas';ST.chs=[2,3,4,5,6];ST.mode='test';ST.games='all';save('gk-settings',ST);Object.keys(GAMES)")
        for g in games:
            for trial in range(3):
                try:
                    await pg.evaluate(f"home();start('{g}',{{}})"); await pg.wait_for_timeout(300)
                except Exception as e: print(g,'start err',e); break
                if not await pg.locator('#q').count(): print(g,'no #q (own screen)'); break
                ch=pg.locator('#q .choice:not([disabled])')
                if await ch.count()==0: print(g,'no plain choices'); break
                i0=await pg.evaluate("SES.i")
                await ch.nth(trial%await ch.count()).tap(); await pg.wait_for_timeout(150)
                fin=await pg.locator('#nx').count(); fill=await pg.locator('.nxfill').count()
                if not fin: continue   # multi-step question, not finished by one tap
                await pg.wait_for_timeout(5200)
                i1=await pg.evaluate("SES&&SES.i")
                print(f"{g:10s} try{trial} fill={fill} moved={'yes' if i1!=i0 else 'NO'} label={await pg.inner_text('#nx') if await pg.locator('#nx').count() else '-'}")
        print('ERRS',errs); await b.close()
asyncio.run(main())
