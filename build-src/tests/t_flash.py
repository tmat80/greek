import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':390,'height':844},has_touch=True,is_mobile=True); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        await pg.goto('file:///home/claude/app-ac-test.html'); await pg.evaluate("localStorage.clear()"); await pg.reload(); await pg.wait_for_timeout(300)
        await pg.evaluate("ST.name='Anna Thomas';ST.chs=[2,3,4,5];ST.fcQuick=true;save('gk-settings',ST)")
        sub=lambda: pg.inner_text('.fctop .sub')
        await pg.evaluate("flashcards({kind:'all'})"); await pg.wait_for_timeout(200); print('start:',await sub())
        for i in range(7): await pg.click('#yes'); await pg.wait_for_timeout(60)
        await pg.click('#fc'); await pg.wait_for_timeout(60); await pg.click('#nx')   # one "still learning"
        await pg.evaluate("home()"); await pg.wait_for_timeout(100)
        await pg.evaluate("flashcards({kind:'all'})"); await pg.wait_for_timeout(200); print('after quitting at card 9:',await sub(),'| first card:',await pg.inner_text('.fc-gk'))
        # finish the round
        for i in range(40):
            if not await pg.locator('#yes').count(): break
            if await pg.locator('#yes').is_visible(): await pg.click('#yes')
            else: await pg.click('#nx')
            await pg.wait_for_timeout(40)
        print('end of round:',(await pg.inner_text('.qcard')).replace('\n',' | ')[:160]); await pg.screenshot(path='fl_end.png')
        print('buttons:',await pg.eval_on_selector_all('.btn',"e=>e.map(x=>x.innerText)"))
        await pg.click('#nextr'); await pg.wait_for_timeout(200); print('next round:',await sub())
        # race through the whole deck, knowing everything except the cards marked earlier
        for k in range(400):
            if await pg.locator('#nextr').count(): await pg.click('#nextr'); await pg.wait_for_timeout(80); continue
            if not await pg.locator('#yes').count(): break
            if await pg.locator('#yes').is_visible(): await pg.click('#yes')
            else: await pg.click('#nx')
            await pg.wait_for_timeout(30)
            if await pg.locator('.qcard h3').count() and 'whole deck' in (await pg.inner_text('.qcard')): break
        print('deck end:',(await pg.inner_text('.qcard')).replace('\n',' | ')[:200])
        print('btn:',await pg.eval_on_selector_all('.btn',"e=>e.map(x=>x.innerText)"))
        if await pg.locator('#nextr').count(): await pg.click('#nextr'); await pg.wait_for_timeout(200)
        print('pass 2:',await sub() if await pg.locator('.fctop').count() else (await pg.inner_text('.qcard'))[:120])
        # chapter 4 nouns note
        await pg.evaluate("home();ST.chs=[4];save('gk-settings',ST);start('flash',{})"); await pg.wait_for_timeout(300)
        print('ch4 noun choice:',await pg.evaluate("GAMES.flash.choices().find(c=>c.opt.kind==='noun').sub"))
        await pg.evaluate("flashcards({kind:'noun'})"); await pg.wait_for_timeout(200); print('ch4 nouns:',await sub()); await pg.screenshot(path='fl_ch4.png')
        print('ok')
        print('ERRS',errs); await b.close()
asyncio.run(main())
