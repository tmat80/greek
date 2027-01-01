import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); tc=await b.new_context(viewport={'width':1366,'height':860}); T=await tc.new_page(); errs=[]; T.on('pageerror',lambda e:errs.append(str(e)[:200]))
        await T.goto('file:///home/claude/app-ac-test.html'); LS=open('/tmp/t3ls.json').read()
        await T.evaluate(f"(()=>{{localStorage.clear();const o={LS};for(const k in o)localStorage.setItem(k,o[k])}})()"); await T.reload(); await T.wait_for_timeout(500)
        await T.click('[data-a="thelp"]'); await T.wait_for_timeout(200); await T.screenshot(path='th_pop.png')
        await T.click('details.t3hq >> nth=1'); await T.wait_for_timeout(150); await T.locator('.t3help').screenshot(path='th_pop2.png')
        await T.click('.t3help [data-a="tvid"][data-s="1"]'); await T.wait_for_timeout(2500)
        fr=T.frame_locator('.t3vbox iframe'); print('video loaded, scenes:',await fr.locator('#bar button').count(),'| caption:',(await fr.locator('#capbar').inner_text())[:80])
        await T.screenshot(path='th_vid.png')
        await T.evaluate("history.back()"); await T.wait_for_timeout(400); print('Back closes video:',await T.locator('.t3vbox').count()==0)
        await T.click('[data-a="thelp"]'); await T.click('.t3help details >> nth=3'); await T.click('.t3help details[open] [data-a="tvid"]'); await T.wait_for_timeout(2000)
        print('jump to scene:',await fr.locator('#count').inner_text())
        await T.click('.t3vbox [data-a="tvidx"]'); await T.wait_for_timeout(200); print('✕ closes:',await T.locator('.t3vbox').count()==0,'| still teacher:',await T.evaluate("document.body.classList.contains('tview')"))
        print('ERRS',errs); await b.close()
asyncio.run(main())
