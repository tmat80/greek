import asyncio,json,re
from playwright.async_api import async_playwright
link=re.sub(r'app-[a-z]-test','app-ac-test',json.load(open('/tmp/t3link.json'))['link'])
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); c=await b.new_context(viewport={'width':390,'height':844}); await c.grant_permissions(['clipboard-read','clipboard-write'])
        pg=await c.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        await pg.goto('file:///home/claude/app-ac-test.html'); await pg.evaluate("localStorage.clear()"); await pg.goto(link); await pg.wait_for_timeout(400)
        await pg.evaluate("ST.name='Anna Thomas';save('gk-settings',ST)")
        onhw=lambda: pg.evaluate("ON_HW")
        # 1. leave a homework part halfway → back on the homework screen
        await pg.evaluate("startHwPart(0)"); await pg.wait_for_timeout(200); await pg.click('#back'); await pg.wait_for_timeout(150)
        await pg.get_by_role('button',name='Leave test').click(); await pg.wait_for_timeout(200); print('1 leave part → homework screen:',await onhw())
        # finish all parts, no sending
        n=await pg.evaluate("ST.hw.p.length")
        for k in range(n):
            await pg.evaluate(f"startHwPart({k})"); await pg.wait_for_timeout(150)
            await pg.evaluate("SES.pts=7;SES.poss=10;const q=fresh(GAMES[SES.game].gen);SES.missQ=[{q,miss:'x',long:''}];HW_MISSQ=SES.missQ;scoreCard()"); await pg.wait_for_timeout(150)
        # 2. practise what you missed → score card has Back to my homework
        await pg.click('#hwmiss'); await pg.wait_for_timeout(150); await pg.click('#sf2'); await pg.wait_for_timeout(200)
        await pg.evaluate("SES.pts=1;SES.poss=1;scoreCard()"); await pg.wait_for_timeout(200)
        print('2 practice score card has "Back to my homework":',await pg.locator('#hwback').count())
        await pg.click('#hwback'); await pg.wait_for_timeout(200); print('   → homework screen:',await onhw())
        # 3. front card ✕ while unsent → warning, then Me → My homework
        await pg.evaluate("home()"); await pg.wait_for_timeout(200)
        await pg.click('#hwhide'); await pg.wait_for_timeout(200); print('3 ✕ → warning:',(await pg.inner_text('.sheet.dlg')).split('\n')[2][:110])
        await pg.click('#sf2'); await pg.wait_for_timeout(200); print('   card hidden:',await pg.locator('#hwhide').count()==0)
        await pg.evaluate("ST.tab='me';home()"); await pg.wait_for_timeout(200)
        print('   Me line:',(await pg.inner_text('#myHwBtn')).replace('\n',' | '))
        await pg.screenshot(path='me_hw.png')
        await pg.click('#myHwBtn'); await pg.wait_for_timeout(200); print('   → homework screen:',await onhw())
        # 4. front card Try again → warning; Send again marks sent
        await pg.evaluate("ST.tab='practise';home()"); await pg.wait_for_timeout(200)
        await pg.click('#hwagain'); await pg.wait_for_timeout(150); print('4 front Try again → warning:',await pg.locator('.sheet.dlg').count()); await pg.locator('.modal').evaluate("m=>m.remove()")
        await pg.click('#hwresend'); await pg.wait_for_timeout(300); print('   Send again marks sent:',await pg.evaluate("ST.hwP.last.sent"))
        await pg.evaluate("ST.tab='me';home()"); await pg.wait_for_timeout(150); print('   Me line now:',(await pg.inner_text('#myHwBtn')).replace('\n',' | '))
        print('ERRS',errs); await b.close()
asyncio.run(main())
