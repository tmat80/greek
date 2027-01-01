import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=2); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        await pg.goto('file:///home/claude/app-ac-test.html'); await pg.evaluate("localStorage.clear()"); await pg.reload(); await pg.wait_for_timeout(300)
        await pg.evaluate("ST.name='T';ST.chs=[2,3];ST.mode='learn';save('gk-settings',ST);start('vocab',{})"); await pg.wait_for_timeout(300)
        async def wrong():
            return await pg.evaluate("""(()=>{const cs=[...document.querySelectorAll('#q .choice')];const q=SES&&SES.i;
              const bad=cs.find(c=>!c.dataset.ok&&c.dataset.v!=='1')||cs[1];return q})()""")
        # answer wrong: find a choice that is wrong by clicking each until wrong (use data on buttons unknown) — click first, check fb
        i0=await pg.evaluate("SES.i")
        for k in range(6):
            await pg.click('#q .choice >> nth=%d'%(k%4)); await pg.wait_for_timeout(200)
            bad=await pg.evaluate("!!document.querySelector('#q .fb.bad.show, #q .fb.show.bad')")
            if bad: break
            await pg.wait_for_timeout(1600)
        print('wrong shown, label:',await pg.inner_text('#nx'))
        i1=await pg.evaluate("SES.i"); await pg.wait_for_timeout(7000); print('still on same question after 7s:',await pg.evaluate("SES.i")==i1)
        await pg.screenshot(path='pace_wrong.png')
        await pg.wait_for_timeout(3000); await pg.click('#nx'); await pg.wait_for_timeout(200)
        print('pace after slow read:',await pg.evaluate("ST.pace"))
        # correct answer pause with pace 1.6
        await pg.evaluate("ST.pace={m:1.6}")
        for k in range(4):
            await pg.click('#q .choice >> nth=%d'%k); await pg.wait_for_timeout(150)
            if not await pg.evaluate("!!document.querySelector('#q .fb.bad.show')"): break
            await pg.click('#nx'); await pg.wait_for_timeout(300)
        d=await pg.evaluate("(document.querySelector('.nxfill')||{style:{}}).style.animationDuration"); print('correct pause with relaxed pace:',d)
        # test mode wrong still auto-advances
        await pg.evaluate("home();ST.mode='test';start('vocab',{})"); await pg.wait_for_timeout(300)
        for k in range(4):
            await pg.click('#q .choice >> nth=%d'%k); await pg.wait_for_timeout(150)
            if await pg.evaluate("!!document.querySelector('#q .fb.bad.show')"): break
            await pg.wait_for_timeout(1200)
        print('test wrong label:',await pg.inner_text('#nx'),'auto fill:',await pg.locator('.nxfill').count())
        await pg.evaluate("home();ST.tab='me';home()"); await pg.evaluate("document.querySelector('[data-set=paceMode]').scrollIntoView({block:'center'})"); await pg.screenshot(path='pace_me.png')
        await pg.click('[data-set="paceMode"] [data-v="relaxed"]'); print('paceF relaxed:',await pg.evaluate("paceF()"))
        print('ERRS',errs); await b.close()
asyncio.run(main())
