import asyncio,json
from playwright.async_api import async_playwright
link=json.load(open('/tmp/t3link.json'))['link'].replace('app-p-test','app-ac-test').replace('app-q-test','app-ac-test').replace('app-r-test','app-ac-test').replace('app-s-test','app-ac-test')
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':390,'height':844}); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        await pg.goto('file:///home/claude/app-ac-test.html'); await pg.evaluate("localStorage.clear()"); await pg.goto(link); await pg.wait_for_timeout(500)
        await pg.evaluate("ST.name='Anna Thomas';save('gk-settings',ST)")
        where=lambda: pg.evaluate("document.querySelector('[data-vid=homework]')&&!document.querySelector('.tabbar:not([hidden])')?'homework screen':(document.querySelector('.tabbar')?'home ('+ST.tab+')':'?')")
        print('start:',await pg.evaluate("ON_HW"), await where())
        await pg.click('[data-vid="homework"]'); await pg.wait_for_timeout(500); print('video open:',await pg.locator('#vidov').count())
        await pg.click('#vidov .vx'); await pg.wait_for_timeout(400); print('after ✕:',await pg.evaluate("ON_HW"),'| homework card shown:',await pg.locator('[data-vid="homework"]').count()>0)
        await pg.click('[data-vid="homework"]'); await pg.wait_for_timeout(500); await pg.go_back(); await pg.wait_for_timeout(400)
        print('after phone Back:',await pg.evaluate("ON_HW"),'| homework card shown:',await pg.locator('[data-vid="homework"]').count()>0)
        await pg.screenshot(path='vb.png')
        # from Me → Videos, closing still returns to Me
        await pg.evaluate("ST.tab='me';home()"); await pg.wait_for_timeout(200)
        await pg.locator('[data-vid]').first.click(); await pg.wait_for_timeout(400); await pg.click('#vidov .vx'); await pg.wait_for_timeout(300)
        print('from Me, after ✕: tab =',await pg.evaluate("ST.tab"),'| on homework:',await pg.evaluate("ON_HW"))
        print('ERRS',errs); await b.close()
asyncio.run(main())
