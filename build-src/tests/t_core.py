import asyncio
from playwright.async_api import async_playwright
APP='file:///home/claude/app-ac-test.html'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=2); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        await pg.goto(APP); await pg.evaluate("localStorage.clear()"); await pg.reload(); await pg.wait_for_timeout(300)
        await pg.evaluate("ST.name='T';ST.chs='all';ST.tab='games';save('gk-settings',ST);home()"); await pg.wait_for_timeout(200)
        t=lambda: pg.evaluate("[...document.querySelectorAll('.tileb b')].map(b=>b.textContent+(b.parentElement.parentElement.querySelector('.hubn')?' ('+b.parentElement.parentElement.querySelector('.hubn').textContent+')':''))")
        print('core:',await t()); await pg.screenshot(path='core_games.png',full_page=True)
        await pg.click('#moreG'); await pg.wait_for_timeout(150); print('more open:',(await t())[-9:]); await pg.screenshot(path='core_more.png',full_page=True)
        await pg.evaluate("hubScreen('read')"); print('read hub:',await pg.evaluate("[...document.querySelectorAll('.tileb b')].map(b=>b.textContent)"))
        await pg.evaluate("ST.tab='me';home()"); await pg.click('[data-set="games"] [data-v="all"]'); await pg.wait_for_timeout(150)
        await pg.evaluate("document.querySelector('[data-set=games]').scrollIntoView({block:'center'})"); await pg.screenshot(path='core_me.png')
        await pg.evaluate("ST.tab='games';home()"); print('all:',await t())
        await pg.evaluate("hubScreen('read')"); print('read hub all:',await pg.evaluate("[...document.querySelectorAll('.tileb b')].map(b=>b.textContent)"))
        await pg.evaluate("ST.games='core';ST.chs=[2,3];ST.tab='games';home()"); print('ch2-3 core:',await t())
        print('ERRS',errs); await b.close()
asyncio.run(main())
