import asyncio,json
from playwright.async_api import async_playwright
link=json.load(open('/tmp/t3link.json'))['link'].replace('app-m-test','app-n-test').replace('app-l-test','app-n-test')
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=2); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        await pg.goto('file:///home/claude/app-ac-test.html'); await pg.evaluate("localStorage.clear()"); await pg.goto(link); await pg.wait_for_timeout(400)
        await pg.screenshot(path='h_hw.png')
        await pg.click('.helpbtn'); await pg.wait_for_timeout(200); await pg.screenshot(path='h_help.png')
        await pg.click('.modal [data-vid="homework"]'); await pg.wait_for_timeout(1500)
        print('video open:',await pg.locator('#vidov iframe').count(), await pg.evaluate("document.querySelector('#vidov iframe').title"))
        await pg.click('#vidov .vx'); await pg.wait_for_timeout(300)
        await pg.evaluate("homeworkScreen()"); await pg.wait_for_timeout(200)
        print('watch button style after seen:',await pg.evaluate("document.querySelector('[data-vid=homework]').className"))
        await pg.evaluate("ST.tab='me';home()"); print('video tiles:',await pg.evaluate("[...document.querySelectorAll('[data-vid] b')].map(b=>b.textContent)"))
        await pg.evaluate("ST.tab='practise';home()"); await pg.click('.helpbtn'); await pg.wait_for_timeout(200); await pg.screenshot(path='h_home.png',full_page=True)
        print('ERRS',errs); await b.close()
asyncio.run(main())
