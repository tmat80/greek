import asyncio,json,re
from playwright.async_api import async_playwright
link=re.sub(r'app-[a-z]-test','app-aa-test',json.load(open('/tmp/t3link.json'))['link'])
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); c=await b.new_context(viewport={'width':390,'height':844}); await c.grant_permissions(['clipboard-read','clipboard-write'])
        pg=await c.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        await pg.goto('about:blank'); await pg.goto('file:///home/claude/app-aa-test.html'); await pg.evaluate("localStorage.clear()"); await pg.reload(); await pg.wait_for_timeout(400)
        await pg.evaluate("ST.name='Anna Thomas';ST.chs=[2,3];save('gk-settings',ST);home()"); await pg.wait_for_timeout(200)
        async def back(t=350):
            await pg.evaluate("history.back()"); await pg.wait_for_timeout(t)
        where=lambda: pg.evaluate("""(()=>{if(document.getElementById('vidov'))return 'video';if(document.querySelector('.modal'))return 'pop-up';if(SES)return 'game '+SES.game+(document.querySelector('.scorecard')?' (score card)':'');if(ON_HW)return 'homework screen';if(document.querySelector('.fcard'))return 'flashcards';if(document.querySelector('#go,.tileb.opt'))return 'game choices';return 'tab '+ST.tab})()""")
        # game in test mode → Back → confirm → Back again → stays in game
        await pg.evaluate("ST.mode='test';start('vocab',{})"); await pg.wait_for_timeout(200)
        await pg.locator('#q .choice').first.click(); await pg.wait_for_timeout(100)
        await back(); print('test + Back →',await where())
        await back(); print('Back again →',await where())
        await back(); await pg.get_by_role('button',name='Leave test').click(); await pg.wait_for_timeout(200); print('Back, Leave test →',await where())
        # learn game → Back → home
        await pg.evaluate("ST.mode='learn';start('vocab',{})"); await pg.wait_for_timeout(200); await back(); print('learn game + Back →',await where())
        # game choices screen
        await pg.evaluate("launch('paradigm')") if await pg.evaluate("typeof launch==='function'") else None; await pg.wait_for_timeout(200)
        print('  opened:',await where()); await back(); print('  Back →',await where())
        # flashcards
        await pg.evaluate("flashcards({kind:'noun'})"); await pg.wait_for_timeout(200); await back(); print('flashcards + Back →',await where())
        # help pop-up
        await pg.evaluate("home()"); await pg.wait_for_timeout(100); await pg.locator('.helpbtn').first.click(); await pg.wait_for_timeout(200)
        print('help opened:',await where()); await back(); print('  Back →',await where())
        # Me tab
        await pg.evaluate("ST.tab='me';home()"); await pg.wait_for_timeout(150); await back(); print('Me tab + Back →',await where())
        # homework screen + video
        await pg.goto(link); await pg.wait_for_timeout(400); print('homework link:',await where())
        await pg.click('[data-vid="homework"]'); await pg.wait_for_timeout(400); await back(); print('video + Back →',await where())
        await pg.click('[data-vid="homework"]'); await pg.wait_for_timeout(400); await pg.click('#vidov .vx'); await pg.wait_for_timeout(300); print('video ✕ →',await where())
        await back(); print('homework + Back →',await where())
        # front page: first Back = note, second = leave
        await back(); print('front + Back → note:',await pg.locator('.toast').last.inner_text(),'| still in app:',pg.url.endswith('.html') or 'app-aa' in pg.url)
        await pg.wait_for_timeout(2300); await back(); print('after 2 s, Back → note again, still in app:','app-aa' in pg.url)
        await back(200); print('Back twice quickly → left the app:', 'app-aa' not in pg.url, pg.url[:30])
        print('ERRS',errs); await b.close()
asyncio.run(main())
