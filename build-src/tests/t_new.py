import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':390,'height':844}); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        await pg.goto('http://localhost:8765/'); await pg.evaluate("localStorage.clear()"); await pg.reload(); await pg.wait_for_timeout(400)
        J="""(()=>{ST.tab='games';home();return [...document.querySelectorAll('.tileb')].filter(b=>b.querySelector('.newb')).map(b=>b.querySelector('b').textContent)})()"""
        await pg.evaluate("ST.name='Anna';ST.chs=[2,3,4,5];save('gk-settings',ST)")
        print('Ch 2-5:',await pg.evaluate(J))
        await pg.evaluate("ST.chs=[2,3,4,5,6,7,8];save('gk-settings',ST)"); print('then Ch 2-8:',await pg.evaluate(J))
        await pg.evaluate("start('article',{});home()"); print('after playing Which Article?:',await pg.evaluate(J))
        await pg.evaluate("ST.chs=[2,3,4,5,6,7,8,9,10];save('gk-settings',ST)"); print('then Ch 2-10:',await pg.evaluate(J))
        await pg.evaluate("ST.tab='games';home();window.scrollTo(0,99999)"); await pg.wait_for_timeout(200); await pg.screenshot(path='try_games.png')
        await pg.evaluate("tryList()"); await pg.wait_for_timeout(200); await pg.screenshot(path='try_list.png')
        await pg.evaluate("tryGame('relative')"); await pg.wait_for_timeout(900); await pg.screenshot(path='try_game.png')
        await pg.evaluate("document.querySelectorAll('.modal').forEach(m=>m.remove());ST.tab='me';home();window.scrollTo(0,99999)"); await pg.wait_for_timeout(200); await pg.screenshot(path='try_me.png')
        # a brand-new student on All
        await pg.evaluate("localStorage.clear()"); await pg.reload(); await pg.wait_for_timeout(300)
        await pg.evaluate("ST.name='Bo';ST.chs='all';save('gk-settings',ST)"); print('new student on All:',await pg.evaluate(J))
        print('errors',errs); await b.close()
asyncio.run(main())
