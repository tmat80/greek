import asyncio,json,re
from playwright.async_api import async_playwright
link=re.sub(r'app-[a-z]+-test','app-ac-test',json.load(open('/tmp/t3link.json'))['link'])
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); c=await b.new_context(viewport={'width':360,'height':640},device_scale_factor=2,has_touch=True,is_mobile=True)
        pg=await c.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        await pg.goto('file:///home/claude/app-ac-test.html'); await pg.evaluate("localStorage.clear()"); await pg.goto(link); await pg.wait_for_timeout(400)
        await pg.evaluate("ST.name='Anna Thomas';save('gk-settings',ST)"); shots=[]
        async def snap(n): 
            f=f'/tmp/sm_{n}.png'; await pg.screenshot(path=f); shots.append(f)
            ov=await pg.evaluate("document.documentElement.scrollWidth>innerWidth+1"); 
            if ov: print('SIDEWAYS SCROLL on',n, await pg.evaluate("document.documentElement.scrollWidth"))
        await snap('hw')
        n=await pg.evaluate("ST.hw.p.length")
        for k in range(n):
            await pg.evaluate(f"startHwPart({k})"); await pg.wait_for_timeout(150)
            if k==0: await snap('q')
            await pg.evaluate("SES.pts=7;SES.poss=10;scoreCard()"); await pg.wait_for_timeout(150)
        await snap('final'); await pg.click('#again'); await pg.wait_for_timeout(200); await snap('sendfirst'); await pg.locator('.modal').evaluate('m=>m.remove()')
        await pg.evaluate("ERRS.push({t:Date.now(),w:'make question',m:'x',s:'',g:'mixed',ch:'2,3'});ST.tab='me';home()"); await pg.wait_for_timeout(200); await snap('me')
        await pg.evaluate("document.querySelector('[data-set=paceMode]').scrollIntoView({block:'center'})"); await snap('me2')
        await pg.evaluate("ST.tab='practise';ST.chs=[2,3];home();ST.mode='learn';start('vocab',{})"); await pg.wait_for_timeout(200)
        for k in range(4):
            await pg.locator('#q .choice').nth(k).tap(); await pg.wait_for_timeout(150)
            if await pg.locator('#q .fb.bad.show, #q .fb.show.bad').count(): break
            await pg.wait_for_timeout(2500)
        await snap('learnwrong')
        await pg.evaluate("home();flashcards({kind:'all'})"); await pg.wait_for_timeout(200); await snap('flash')
        await pg.evaluate("home()"); await pg.wait_for_timeout(150); await snap('front')
        print('ERRS',errs); print(shots); await b.close()
asyncio.run(main())
