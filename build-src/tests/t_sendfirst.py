import asyncio,json
from playwright.async_api import async_playwright
link=json.load(open('/tmp/t3link.json'))['link']
import re; link=re.sub(r'app-[a-z]-test','app-ac-test',link)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); c=await b.new_context(viewport={'width':390,'height':844}); await c.grant_permissions(['clipboard-read','clipboard-write'])
        pg=await c.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        await pg.goto('file:///home/claude/app-ac-test.html'); await pg.evaluate("localStorage.clear()"); await pg.goto(link); await pg.wait_for_timeout(400)
        await pg.evaluate("ST.name='Anna Thomas';save('gk-settings',ST)")
        async def finish():
            n=await pg.evaluate("ST.hw.p.length")
            for k in range(n):
                await pg.evaluate(f"startHwPart({k})"); await pg.wait_for_timeout(150)
                await pg.evaluate("SES.pts=7;SES.poss=10;scoreCard()"); await pg.wait_for_timeout(150)
        await finish()
        print('final card:',await pg.locator('#hwsend').count())
        await pg.click('#again'); await pg.wait_for_timeout(200)
        print('retake → warning:',(await pg.inner_text('.sheet.dlg')).replace('\n',' | ')[:230]); await pg.screenshot(path='sf_warn.png')
        await pg.click('#sf1'); await pg.wait_for_timeout(300); print('after Send it now: second button =',await pg.inner_text('#sf2'),'| sent flag',await pg.evaluate("ST.hwP.last.sent"))
        await pg.click('#sf2'); await pg.wait_for_timeout(200); print('retook: done =',await pg.evaluate("ST.hwP.done"))
        await finish()
        await pg.click('#hwlearn'); await pg.wait_for_timeout(200); print('practise → warning:',(await pg.inner_text('.sheet.dlg')).split('\n')[2][:120])
        await pg.click('#sf2'); await pg.wait_for_timeout(200); print('practising:',await pg.evaluate("SES&&SES.mode"),'| result kept:',await pg.evaluate("!!ST.hwP.last"))
        await pg.evaluate("home()"); await pg.wait_for_timeout(100)
        # a new homework link arrives while the result is unsent
        print('new link → replaced?',await pg.evaluate("const h=JSON.parse(JSON.stringify(ST.hw));h.id='x2';h.t='Next homework';hwArrive(h);ST.hw.t"))
        await pg.evaluate("home()"); await pg.wait_for_timeout(200)
        await pg.click('#hwnext'); await pg.wait_for_timeout(200); print('banner → warning:',(await pg.inner_text('.sheet.dlg')).split('\n')[2][:120])
        await pg.click('#hwsend') if False else None
        await pg.click('#sf2'); await pg.wait_for_timeout(200); print('now on:',await pg.evaluate("ST.hw.t"))
        # sent result → no warning
        await finish(); await pg.click('#hwsend'); await pg.wait_for_timeout(300); await pg.click('#again'); await pg.wait_for_timeout(200)
        print('after sending, retake warns?',await pg.locator('.sheet.dlg').count())
        print('ERRS',errs); await b.close()
asyncio.run(main())
