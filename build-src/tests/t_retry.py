import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=2); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        await pg.goto('file:///home/claude/app-ac-test.html'); await pg.evaluate("localStorage.clear()"); await pg.reload(); await pg.wait_for_timeout(300)
        await pg.evaluate("ST.name='T';ST.chs=[2,3];ST.mode='test';save('gk-settings',ST);start('rain',{kind:'cases'})"); await pg.wait_for_timeout(800)
        # let drops land (lives 3) — wait until score card
        for i in range(60):
            if await pg.locator('#retry').count(): break
            await pg.wait_for_timeout(1000)
        print('retry btn:',await pg.inner_text('#retry'))
        await pg.screenshot(path='rain_card.png')
        await pg.click('#retry'); await pg.wait_for_timeout(300)
        print('retry q:',(await pg.inner_text('#q'))[:120].replace('\n',' | '))
        await pg.screenshot(path='rain_retry.png')
        await pg.click('#q .choice >> nth=0'); await pg.wait_for_timeout(400)
        print('after answer fb:',(await pg.evaluate("(document.querySelector('#q .fb')||{}).textContent||''"))[:100])
        # sprint retry
        await pg.evaluate("home();ST.mode='learn';start('vocab',{sprint:60})"); await pg.wait_for_timeout(300)
        for i in range(3):
            await pg.evaluate("const b=[...document.querySelectorAll('#q .choice')].find(x=>!x.disabled);b&&b.click()"); await pg.wait_for_timeout(1800)
        await pg.evaluate("SES.sprintEnd?SES.sprintEnd():null"); 
        await pg.evaluate("scoreCard()"); await pg.wait_for_timeout(200)
        print('sprint retry:',await pg.locator('#retry').count(), 'missQ',await pg.evaluate("SES&&SES.missQ?SES.missQ.length:'none'"))
        print('ERRS',errs); await b.close()
asyncio.run(main())
